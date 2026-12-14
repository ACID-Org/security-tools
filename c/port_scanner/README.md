# Port Scanner (C)

Scanner de portas TCP simples, escrito em C.

## O que faz

O programa pede um host e uma lista de portas, valida as entradas e monta um comando `nc -zv <host> <portas>`, que é executado pelo netcat. O resultado mostra quais portas aceitaram conexão.

Validações:

- o host aceita apenas letras, números, ponto, hífen e dois-pontos, e não pode ser vazio nem começar com hífen;
- as portas precisam estar entre 1 e 65535;
- até 100 portas por execução, respeitando o tamanho máximo do comando.

O projeto foi criado para estudar programação em C, redes e o funcionamento de uma varredura de portas.

## Requisitos

- `gcc`
- `make`
- `netcat` (`nc`) com suporte à opção `-z`

## Como compilar

```bash
make build
```

O binário é gerado em `src/port_scanner`.

Para rodar os testes (não usam rede externa):

```bash
make test
```

Para remover os binários:

```bash
make clean
```

## Como usar

```bash
./src/port_scanner
```

Digite o host, depois as portas, uma por vez. Digite `0` para encerrar a lista e iniciar a varredura.

## Exemplo de saída

```text
Port Scanner - By thpaes.cybersec
Scan version: 1.2
Type the host: 127.0.0.1
Now enter the ports do you wanna scan (Type 0 to finish)
port number 1: 22
port number 2: 8080
port number 3: 0

Scanning Host 127.0.0.1...
Executing command: nc -zv 127.0.0.1 22 8080

nc: connect to 127.0.0.1 port 22 (tcp) failed: Connection refused
Connection to 127.0.0.1 8080 port [tcp/http-alt] succeeded!
```

## Uso ético

Use apenas em sistemas seus ou com autorização por escrito. Varrer sistemas de terceiros sem permissão pode ser crime.
