#!/usr/bin/env python3
"""Port Scanner em Python, da ACID security-tools.

Verifica quais portas TCP de um host aceitam conexão.
Use apenas em sistemas seus ou com autorização por escrito.

Exemplo:
    python3 port_scanner.py 127.0.0.1 -p 22,80,8000-8010
"""

import argparse
import socket
import string
import sys
from concurrent.futures import ThreadPoolExecutor

VERSAO = "1.0"

# Mesma regra da versão em C: letras, números, ponto, hífen e dois-pontos.
CARACTERES_VALIDOS = set(string.ascii_letters + string.digits + ".-:")


def host_valido(host):
    """Retorna True se o host só tem caracteres permitidos e não começa com hífen."""
    if host == "" or host.startswith("-"):
        return False
    for caractere in host:
        if caractere not in CARACTERES_VALIDOS:
            return False
    return True


def ler_portas(texto):
    """Converte um texto como "22,80,8000-8010" em uma lista ordenada de portas.

    Levanta ValueError se alguma porta for inválida.
    """
    portas = set()  # set evita portas repetidas

    for parte in texto.split(","):
        parte = parte.strip()

        if "-" in parte:  # intervalo, por exemplo 20-25
            inicio, fim = parte.split("-", 1)
            inicio, fim = int(inicio), int(fim)
            if inicio > fim:
                raise ValueError(f"intervalo invertido: {parte}")
            numeros = range(inicio, fim + 1)
        else:  # porta única
            numeros = [int(parte)]

        for porta in numeros:
            if porta < 1 or porta > 65535:
                raise ValueError(f"porta fora do intervalo 1-65535: {porta}")
            portas.add(porta)

    return sorted(portas)


def verificar_porta(host, porta, timeout=1.0):
    """Tenta abrir uma conexão TCP. Retorna True se a porta estiver aberta."""
    try:
        with socket.create_connection((host, porta), timeout=timeout):
            return True
    except OSError:  # recusada, sem resposta (timeout) ou host inacessível
        return False


def varrer(host, portas, timeout=1.0, threads=50):
    """Verifica várias portas ao mesmo tempo e retorna {porta: aberta}."""
    # O ThreadPoolExecutor executa verificar_porta em várias threads em paralelo.
    with ThreadPoolExecutor(max_workers=threads) as executor:
        resultados = executor.map(lambda porta: verificar_porta(host, porta, timeout), portas)
        return dict(zip(portas, resultados))


def nome_do_servico(porta):
    """Nome comum do serviço da porta (por exemplo, 22 -> ssh), se o sistema souber."""
    try:
        return socket.getservbyport(porta, "tcp")
    except OSError:
        return "desconhecido"


def imprimir_relatorio(host, resultados):
    """Mostra uma tabela com as portas abertas e um resumo."""
    abertas = [porta for porta, aberta in resultados.items() if aberta]

    print(f"\nRelatório de {host}")
    print(f"{'PORTA':<12}{'ESTADO':<10}SERVIÇO")
    for porta in abertas:
        print(f"{str(porta) + '/tcp':<12}{'aberta':<10}{nome_do_servico(porta)}")

    print(f"\n{len(abertas)} aberta(s) de {len(resultados)} porta(s) verificada(s).")


def main():
    parser = argparse.ArgumentParser(description="Scanner de portas TCP da ACID.")
    parser.add_argument("host", help="IP ou nome do host, por exemplo 127.0.0.1")
    parser.add_argument("-p", "--portas", required=True,
                        help="portas separadas por vírgula ou intervalos, por exemplo 22,80,8000-8010")
    parser.add_argument("-t", "--timeout", type=float, default=1.0,
                        help="segundos de espera por porta (padrão: 1.0)")
    parser.add_argument("--threads", type=int, default=50,
                        help="quantas portas verificar ao mesmo tempo (padrão: 50)")
    args = parser.parse_args()

    print(f"Port Scanner - ACID - versão {VERSAO}")

    if not host_valido(args.host):
        print("Host inválido.")
        return 1

    try:
        portas = ler_portas(args.portas)
    except ValueError as erro:
        print(f"Portas inválidas: {erro}")
        return 1

    if args.timeout <= 0 or args.threads < 1:
        print("O timeout precisa ser maior que zero e threads pelo menos 1.")
        return 1

    try:
        socket.getaddrinfo(args.host, None)  # confere se o host existe antes de varrer
    except socket.gaierror:
        print(f"Não foi possível encontrar o host {args.host}.")
        return 1

    print(f"Verificando {len(portas)} porta(s) em {args.host}...")
    resultados = varrer(args.host, portas, args.timeout, args.threads)
    imprimir_relatorio(args.host, resultados)
    return 0


if __name__ == "__main__":
    sys.exit(main())
