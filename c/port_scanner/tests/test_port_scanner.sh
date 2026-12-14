#!/bin/sh
# Testes do port scanner. Não usam rede externa: o comando nc é substituído
# por um stub que apenas imprime os argumentos recebidos.
set -u

DIR=$(cd "$(dirname "$0")/.." && pwd)
SRC="$DIR/src/port_scanner.c"
BIN="$DIR/tests/port_scanner_asan"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

gcc -Wall -Wextra -g -fsanitize=address "$SRC" -o "$BIN" || exit 1

# Stub do nc para nunca acessar a rede durante os testes.
printf '#!/bin/sh\necho "nc stub: $*"\n' > "$TMP/nc"
chmod +x "$TMP/nc"
PATH="$TMP:$PATH"
export PATH

FALHAS=0

passou() { echo "PASS: $1"; }
falhou() { echo "FAIL: $1"; FALHAS=$((FALHAS + 1)); }

# Teste 1: host com caractere de shell deve ser recusado.
SAIDA=$(printf '127.0.0.1;id\n80\n0\n' | "$BIN" 2>&1)
if echo "$SAIDA" | grep -q "Invalid host." && ! echo "$SAIDA" | grep -q "nc stub"; then
    passou "host '127.0.0.1;id' recusado"
else
    falhou "host '127.0.0.1;id' recusado"
fi

# Teste 2: porta fora do intervalo 1-65535 deve ser recusada.
SAIDA=$(printf '127.0.0.1\n70000\n0\n' | "$BIN" 2>&1)
if echo "$SAIDA" | grep -q "Invalid port, try again." && echo "$SAIDA" | grep -q "No ports to scan"; then
    passou "porta 70000 recusada"
else
    falhou "porta 70000 recusada"
fi

# Teste 3: host de 99 caracteres e 100 portas 65535 não pode estourar o buffer.
HOST=$(printf '%099d' 0 | tr '0' 'a')
SAIDA=$( { echo "$HOST"; i=0; while [ $i -lt 100 ]; do echo 65535; i=$((i + 1)); done; echo 0; } | "$BIN" 2>&1)
if echo "$SAIDA" | grep -q "AddressSanitizer"; then
    falhou "limite do comando (erro do AddressSanitizer)"
elif echo "$SAIDA" | grep -q "Port limit reached for this command."; then
    passou "limite do comando respeitado, sem erro do AddressSanitizer"
else
    falhou "limite do comando (mensagem de limite ausente)"
fi

if [ "$FALHAS" -ne 0 ]; then
    echo "$FALHAS teste(s) falharam."
    exit 1
fi
echo "Todos os testes passaram."
