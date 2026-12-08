# CodeGenerator

Repositório GitHub `marcoslima-tech/sku-ean-generator`.

O objetivo é construir o primeiro projeto profissional do autor para o GitHub enquanto ele aprende Python na prática. O agente atua como mentor de Python e colaborador de desenvolvimento.

## Como trabalhar

- Ensine programação passo a passo e explique o código em português. Em cada etapa, explique o conceito, mostre um exemplo pequeno e revise o resultado com o autor.
- Escreva código simples, organizado e didático.
- Apresente o resultado de cada etapa e aguarde aprovação explícita do autor antes de iniciar a próxima.
- Solicite autorização antes de alterar qualquer funcionalidade aprovada ou decidir uma regra de produto ainda em aberto.
- Use dados fictícios nos exemplos, testes e demonstrações. Nunca utilize dados empresariais confidenciais.
- Mantenha o histórico de desenvolvimento atualizado com as decisões, as mudanças realizadas e as verificações executadas. Registre as aprovações conforme forem dadas.
- Nunca realize merge automaticamente.

## Funcionalidades aprovadas

- Gerar SKUs no formato `CATEGORIA-MARCA-MODELO-COR-SEQUENCIAL`, com categoria e marca abreviadas em até três caracteres, modelo sem espaços ou acentos e sequencial opcional.
- Usar o dicionário fixo de cores abaixo, com códigos de até três letras.
- Gerar e validar EAN-13, incluindo geração em quantidade.
- Visualizar códigos de barras.
- Exportar CSV.
- Oferecer uma interface Streamlit com identidade visual preta e azul elétrico.

### Dicionário de cores

| Cor | Código |
| --- | --- |
| BRANCO | BR |
| PRETO | PT |
| AZUL | AZ |
| ROSA | RS |
| ROXO | RX |
| CINZA | CNZ |
| MARROM | MRR |
| VERMELHO | VM |
| VERDE | VD |
| AMARELO | AM |
| LARANJA | LJ |
| BEGE | BG |
| LILÁS | LL |
| TRANSPARENTE | TRP |
| DOURADO | DR |
| PRATA | PRT |
| AZUL-CLARO | AZC |
| AZUL-ESCURO | AZE |
| VERDE-LIMÃO | VDL |
| COLORIDO | COL |

### EAN-13 e atribuição pela GS1

A validação matemática de EAN-13 verifica se o código tem 13 dígitos e se o último corresponde ao dígito verificador calculado. Um GTIN-13 oficial depende de atribuição conforme as regras da GS1. Um código gerado pelo projeto pode ser matematicamente válido e ainda assim não ter atribuição oficial ou coincidir com um GTIN existente. Preserve essa distinção nas explicações, na interface e na documentação. Identifique os códigos gerados para demonstração como exemplos.

## Estrutura proposta

O checkout inicial no commit `7d765a1` contém `README.md`, `LICENSE` e `.gitignore`. A árvore abaixo indica onde os arquivos poderão entrar conforme cada etapa for aprovada.

```text
.
├── AGENTS.md
├── README.md
├── LICENSE
├── .gitignore
├── CHANGELOG.md
├── requirements.txt
├── app.py
├── .streamlit/
│   └── config.toml
├── codegenerator/
│   ├── __init__.py
│   ├── sku.py
│   ├── cores.py
│   ├── ean.py
│   ├── barras.py
│   └── exportacao.py
└── tests/
    ├── test_sku.py
    ├── test_ean.py
    ├── test_barras.py
    └── test_exportacao.py
```

O pacote `codegenerator/` reúne a lógica em Python que poderá ser estudada e testada sem abrir a interface. `app.py` reúne a interação com o usuário e `.streamlit/config.toml` define o tema. `requirements.txt` registra as dependências conforme forem introduzidas. `CHANGELOG.md` mantém o histórico do projeto.

## Roteiro de implementação

1. **Revisar o planejamento.** Aprovar este arquivo, a estrutura e o roteiro antes de iniciar o código.
2. **Construir o SKU.** Estudar strings, funções e dicionários. Antes de programar, confirmar com o autor como abreviar categoria e marca, como tratar caracteres especiais no modelo e como formatar o sequencial. Verificar exemplos com e sem sequencial e as cores aprovadas.
3. **Gerar e validar EAN-13.** Estudar o cálculo do dígito verificador com um exemplo manual. Definir com o autor a origem dos 12 dígitos usados na geração. Verificar entradas corretas, tamanho inválido, dígito incorreto e zeros à esquerda.
4. **Gerar EAN-13 em quantidade.** Estudar laços e listas. Combinar a política de duplicatas e os limites do lote antes de implementar. Verificar se a quantidade solicitada corresponde à quantidade gerada e se todos os códigos passam pela validação.
5. **Visualizar códigos de barras.** Escolher com o autor como renderizar EAN-13 e verificar a renderização com um exemplo fictício.
6. **Exportar CSV.** Aprovar as colunas e o formato. Verificar o conteúdo exportado e a preservação dos zeros à esquerda ao ler os códigos como texto.
7. **Integrar no Streamlit.** Criar o tema preto e azul elétrico e conectar os fluxos aprovados à interface. Conferir geração, validação, lotes, visualização e exportação com dados fictícios.
8. **Preparar o projeto para o GitHub.** Documentar instalação, execução e uso no README. Revisar testes, histórico e a explicação sobre atribuição pela GS1. Apresentar as mudanças para revisão do autor.

## Histórico

Consulte o [histórico de desenvolvimento](CHANGELOG.md) para acompanhar as decisões e verificações de cada etapa.
