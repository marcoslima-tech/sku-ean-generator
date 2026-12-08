# CodeGenerator

Aplicação em Python e Streamlit para gerar SKUs internos de produtos, gerar e validar EAN-13, visualizar códigos de barras e exportar resultados em CSV. O projeto foi desenvolvido como exercício prático de programação com exemplos fictícios.

## Instalação e execução

Clone o repositório e execute os comandos na pasta do projeto. O ambiente foi validado com Python 3.12.

```bash
git clone https://github.com/marcoslima-tech/sku-ean-generator.git
cd sku-ean-generator
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

No Windows PowerShell, use `py -3.12 -m venv .venv` para criar o ambiente e `.venv\Scripts\Activate.ps1` para ativá-lo. Depois, execute os mesmos comandos de instalação e inicialização com `python`.

O Streamlit mostra no terminal o endereço para abrir no navegador.

## Como usar

- **SKU** — Informe categoria, marca, modelo e uma das 20 cores disponíveis. Categoria e marca usam até três letras. O modelo fica em maiúsculas, sem espaços, acentos ou pontuação. O sequencial é opcional e tem no mínimo três dígitos. Com `Tênis`, `Vento`, `Série X-2`, `AZUL-CLARO` e `7`, o resultado é `TEN-VEN-SERIEX2-AZC-007`.
- **Gerar EAN** — Clique para criar um EAN-13 de demonstração. O app escolhe uma base aleatória, calcula o dígito verificador e exibe o código de barras. Códigos aleatórios podem se repetir.
- **Gerar lote** — Informe os 12 dígitos iniciais e uma quantidade de 1 a 1.000. A base de exemplo `012345678901` gera `0123456789012`. Um lote usa bases consecutivas e permite selecionar um código para visualizar as barras.
- **Validar EAN-13** — Informe os 13 dígitos completos. A aplicação confere o formato e recalcula o dígito verificador. Um código válido pode ser visualizado em SVG.
- **Exportar CSV** — Baixe `skus.csv` ou `ean13.csv` no fluxo de geração correspondente. Cada arquivo tem um cabeçalho e uma linha por código. Ao importar EAN-13 em uma planilha, defina a coluna como texto para preservar zeros à esquerda.

## Validade matemática e GS1

Um EAN-13 pode ser matematicamente válido quando o último dígito corresponde ao cálculo sobre os 12 primeiros. A atribuição oficial de um GTIN-13 a um produto segue as regras da GS1 e precisa de verificação separada. Use os códigos gerados aqui como exemplos de desenvolvimento e teste. [GS1](https://www.gs1.org/standards/id-keys/gtin)

## Estrutura e testes

- `app.py` conecta os formulários Streamlit às funções Python.
- `codegenerator/` contém a lógica de SKU, EAN-13, barras e CSV.
- `tests/` contém os testes com `unittest`.
- `.streamlit/config.toml` define o tema preto e azul elétrico.

Com o ambiente virtual ativo, execute na raiz do projeto:

```bash
python -m unittest discover -s tests
```

Consulte o [histórico de desenvolvimento](CHANGELOG.md) e as [diretrizes do projeto](AGENTS.md).

## Licença

[MIT](LICENSE).
