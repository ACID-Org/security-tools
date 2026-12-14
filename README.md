<p align="center">
  <img src="assets/banner.webp" alt="ACID security-tools: ferramentas de segurança em C e Python" width="100%">
</p>

<p align="center">
  <a href="https://github.com/ACID-Org/security-tools/actions/workflows/ci.yml"><img src="https://github.com/ACID-Org/security-tools/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licen%C3%A7a-MIT-c62a32" alt="Licença MIT"></a>
  <img src="https://img.shields.io/badge/C-gcc-f0e3db?labelColor=050405" alt="C">
  <img src="https://img.shields.io/badge/Python-3.8%2B-f0e3db?labelColor=050405" alt="Python 3.8+">
</p>

# ACID Security Tools

Coleção de ferramentas de segurança desenvolvidas na **[ACID](https://github.com/ACID-Org)** (Assembleia de Cibersegurança e Inteligência Digital), iniciativa open source brasileira de estudo, pesquisa e desenvolvimento em cibersegurança.

O objetivo é entender na prática como conceitos de redes e segurança são implementados.

## Ferramentas

| Ferramenta | Linguagem | Status | Descrição |
|---|---|---|---|
| [Port Scanner](c/port_scanner/) | C | Ativo | Scanner de portas TCP com validação de entrada, baseado em netcat |
| [Port Scanner](python/port_scanner/) | Python | Ativo | Scanner de portas TCP com `socket` e varredura concorrente, sem dependências externas |

## Início rápido

```bash
git clone https://github.com/ACID-Org/security-tools.git
cd security-tools

# Versão em Python
python3 python/port_scanner/port_scanner.py 127.0.0.1 -p 22,80,443

# Versão em C (requer gcc, make e netcat)
cd c/port_scanner && make build && ./src/port_scanner
```

## Estrutura

```text
security-tools/
├── c/
│   └── port_scanner/
│       ├── src/port_scanner.c
│       ├── tests/test_port_scanner.sh
│       ├── Makefile
│       └── README.md
└── python/
    └── port_scanner/
        ├── port_scanner.py
        ├── tests/test_port_scanner.py
        └── README.md
```

## Uso ético

Estas ferramentas têm fins educacionais e de pesquisa. Use apenas em sistemas seus ou com autorização por escrito. A ACID não se responsabiliza pelo uso indevido.

## Como contribuir

Contribuições são bem-vindas. Antes de abrir um pull request, leia o [guia de contribuição da ACID](https://github.com/ACID-Org/acid/blob/main/CONTRIBUTING.md).

Para reportar uma vulnerabilidade, siga o [SECURITY.md](SECURITY.md).

## Licença

[MIT](LICENSE)
