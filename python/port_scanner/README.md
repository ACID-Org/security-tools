# Port Scanner (Python)

Scanner de portas TCP escrito em Python, usando só a biblioteca padrão.

## O que faz

- conecta em cada porta com a biblioteca `socket`, sem depender do netcat;
- valida o host (letras, números, ponto, hífen e dois-pontos) e as portas (1 a 65535);
- verifica várias portas ao mesmo tempo com `ThreadPoolExecutor`;
- mostra um relatório com as portas abertas e o nome comum do serviço.

## Requisitos

- Python 3.8 ou mais novo. Nenhuma biblioteca externa.

## Como usar

```bash
python3 port_scanner.py <host> -p <portas>
```

As portas podem ser uma lista, intervalos ou os dois:

```bash
python3 port_scanner.py 127.0.0.1 -p 22,80,443
python3 port_scanner.py 127.0.0.1 -p 8000-8010
```

Opções:

| Opção | Padrão | Descrição |
|---|---|---|
| `-p`, `--portas` | obrigatória | portas separadas por vírgula ou intervalos (`20-25`) |
| `-t`, `--timeout` | `1.0` | segundos de espera por porta |
| `--threads` | `50` | quantas portas verificar ao mesmo tempo |

## Exemplo de saída

```text
Port Scanner - ACID - versão 1.0
Verificando 2 porta(s) em 127.0.0.1...

Relatório de 127.0.0.1
PORTA       ESTADO    SERVIÇO
8080/tcp    aberta    http-alt

1 aberta(s) de 2 porta(s) verificada(s).
```

## Testes

Os testes usam apenas `127.0.0.1`, sem rede externa:

```bash
python3 -m unittest discover -s tests -v
```

## Como o código está organizado

| Função | O que faz |
|---|---|
| `host_valido()` | confere os caracteres do host |
| `ler_portas()` | transforma `"22,80,8000-8010"` em uma lista de portas |
| `verificar_porta()` | tenta uma conexão TCP em uma porta |
| `varrer()` | verifica várias portas em paralelo |
| `imprimir_relatorio()` | mostra o resultado |

## Uso ético

Use apenas em sistemas seus ou com autorização por escrito. Varrer sistemas de terceiros sem permissão pode ser crime.
