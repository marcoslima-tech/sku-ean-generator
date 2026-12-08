# Histórico de desenvolvimento

## Planejamento

- Diretrizes de mentoria, funcionalidades, estrutura e roteiro aprovados pelo autor.

## Gerador de SKU

- Regras de abreviação, normalização e sequencial aprovadas pelo autor antes da implementação.
- Implementada a geração de SKU com o dicionário aprovado de 20 cores e sequencial opcional.
- Validados sete testes com a biblioteca padrão do Python, incluindo entradas inválidas.
- Etapa de SKU aprovada pelo autor em 7 de dezembro de 2026.

## EAN-13 individual

- O autor aprovou o uso de uma base de 12 dígitos informada pelo usuário.
- Implementados o gerador e o validador matemático, com a base e o código tratados como texto para preservar zeros à esquerda.
- Os seis testes de EAN-13 e os sete testes de SKU passaram.
- Etapa de EAN-13 individual aprovada pelo autor.

## EAN-13 em lote

- O autor aprovou lotes de 1 a 1.000 códigos com bases consecutivas e sem duplicatas no mesmo lote.
- Implementada a geração em lote com preservação dos zeros à esquerda e rejeição de lotes cuja última base ultrapassa 12 dígitos.
- Os 19 testes passaram, incluindo seis para geração em lote.
- Etapa de EAN-13 em lote aprovada pelo autor.

## Visualização de códigos de barras

- O autor aprovou o uso de `python-barcode` para renderizar códigos EAN-13 em SVG.
- Implementada a geração em memória com validação matemática antes da renderização.
- Os 21 testes passaram. Os testes de SVG verificaram as cores, os 13 dígitos e a rejeição de um código com dígito verificador incorreto.
- Etapa de visualização de códigos de barras aprovada pelo autor.

## Exportação CSV

- O autor aprovou a exportação em arquivos separados, com uma coluna por arquivo e codificação UTF-8.
- Implementada a exportação de SKUs, EAN-13 individual e lotes, com uma linha por código.
- Os 24 testes passaram. Os três testes de CSV conferiram os cabeçalhos, a ordem das linhas e a preservação dos zeros à esquerda.
- Etapa de exportação CSV aprovada pelo autor.

## Interface Streamlit

- Integrados a geração de SKU, o EAN-13 individual e em lote, a validação matemática, a visualização de barras e os downloads CSV.
- Aplicado o tema preto e azul elétrico.
- Os 24 testes unitários passaram. O AppTest do Streamlit verificou o envio dos formulários, a seleção do código de barras no lote, os botões de download e as mensagens de validação.
- Etapa de interface Streamlit aprovada pelo autor.

## Preparação para o GitHub

- Documentados instalação, execução, exemplos, testes, licença e distinção entre validade matemática de EAN-13 e atribuição oficial de GTIN.
- Em um ambiente virtual novo com Python 3.12, as dependências foram instaladas, os 24 testes passaram e o Streamlit iniciou com as três abas esperadas.

## Revisão da interface

- A pedido do autor, a geração individual passou a criar um EAN-13 de demonstração em um clique, com base aleatória, visualização e CSV.
- A geração em lote ganhou uma aba própria. A interface foi reorganizada com foco na geração individual.
- Os 24 testes passaram. O AppTest verificou o fluxo de um clique, o resultado persistente, o lote e a validação.
- Revisão da interface aprovada pelo autor.
