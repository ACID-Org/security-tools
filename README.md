# ACID Security Tools

Coleção de ferramentas de segurança desenvolvidas na **[ACID](https://github.com/ACID-Org)** (Assembleia de Cibersegurança e Inteligência Digital), iniciativa open source brasileira de estudo, pesquisa e desenvolvimento em cibersegurança.

O objetivo é entender na prática como conceitos de redes e segurança são implementados.

## Ferramentas

| Ferramenta | Linguagem | Status | Descrição |
|---|---|---|---|
| [Port Scanner](c/port_scanner/) | C | Ativo | Scanner de portas TCP com validação de entrada, baseado em netcat |
| [Port Scanner](python/port_scanner/) | Python | Em desenvolvimento | Versão com a biblioteca `socket` e varredura concorrente |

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
        └── README.md
```

## Uso ético

Estas ferramentas têm fins educacionais e de pesquisa. Use apenas em sistemas seus ou com autorização por escrito. A ACID não se responsabiliza pelo uso indevido.

## Como contribuir

Contribuições são bem-vindas. Antes de abrir um pull request, leia o [guia de contribuição da ACID](https://github.com/ACID-Org/acid/blob/main/CONTRIBUTING.md).

Para reportar uma vulnerabilidade, siga o [SECURITY.md](SECURITY.md).

## Licença

[MIT](LICENSE)
