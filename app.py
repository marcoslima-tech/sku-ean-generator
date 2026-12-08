"""Interface do CodeGenerator em Streamlit."""

from random import randrange

import streamlit as st

from codegenerator.barras import gerar_codigo_barras_svg
from codegenerator.cores import CORES
from codegenerator.ean import gerar_ean13, gerar_ean13_lote, validar_ean13
from codegenerator.exportacao import exportar_ean13_csv, exportar_skus_csv
from codegenerator.sku import gerar_sku


def mostrar_barras(codigo: str) -> None:
    svg = gerar_codigo_barras_svg(codigo).decode("utf-8")
    st.image(svg[svg.index("<svg"):], caption=f"Código de barras de {codigo}")


def painel_sku() -> None:
    with st.form("form_sku"):
        categoria = st.text_input("Categoria")
        marca = st.text_input("Marca")
        modelo = st.text_input("Modelo")
        cor = st.selectbox("Cor", list(CORES), index=None)
        sequencial = st.text_input("Sequencial (opcional)", placeholder="Ex.: 7")
        enviado = st.form_submit_button("Gerar SKU", type="primary")

    if enviado:
        st.session_state.pop("resultado_sku", None)
        try:
            if cor is None:
                raise ValueError("Escolha uma cor.")
            texto = sequencial.strip()
            if texto and not (texto.isascii() and texto.isdecimal()):
                raise ValueError("O sequencial deve ser um inteiro positivo.")
            numero = int(texto) if texto else None
            st.session_state.resultado_sku = gerar_sku(categoria, marca, modelo, cor, numero)
        except ValueError as erro:
            st.error(str(erro))

    if sku := st.session_state.get("resultado_sku"):
        st.code(sku, language=None)
        st.download_button("Baixar SKU em CSV", exportar_skus_csv([sku]), "skus.csv", "text/csv")


def painel_ean_individual() -> None:
    if st.button("Gerar EAN", type="primary"):
        base = f"{randrange(10**12):012d}"
        st.session_state.ean_individual = gerar_ean13(base)

    if codigo := st.session_state.get("ean_individual"):
        with st.container(border=True):
            st.subheader("Seu EAN-13")
            st.code(codigo, language=None)
            mostrar_barras(codigo)
            st.download_button(
                "Baixar CSV", exportar_ean13_csv([codigo]), "ean13.csv", "text/csv",
                key="baixar_ean_individual",
            )


def painel_lote() -> None:
    with st.form("form_lote"):
        base = st.text_input("Base de 12 dígitos", placeholder="012345678901")
        quantidade = st.number_input("Quantidade", min_value=1, max_value=1000, value=1)
        enviado = st.form_submit_button("Gerar lote", type="primary")

    if enviado:
        st.session_state.pop("resultado_ean", None)
        try:
            st.session_state.resultado_ean = gerar_ean13_lote(base, quantidade)
        except ValueError as erro:
            st.error(str(erro))

    if codigos := st.session_state.get("resultado_ean"):
        if len(codigos) == 1:
            st.code(codigos[0], language=None)
            mostrar_barras(codigos[0])
        else:
            st.dataframe({"EAN-13": codigos}, hide_index=True)
            codigo = st.selectbox("Código para visualizar", codigos)
            mostrar_barras(codigo)
        st.download_button("Baixar EAN-13 em CSV", exportar_ean13_csv(codigos), "ean13.csv", "text/csv")


def painel_validacao() -> None:
    with st.form("form_validacao"):
        codigo = st.text_input("Código de 13 dígitos", placeholder="0123456789012")
        enviado = st.form_submit_button("Validar EAN-13", type="primary")

    if enviado:
        if validar_ean13(codigo):
            st.success("EAN-13 matematicamente válido.")
            mostrar_barras(codigo)
        else:
            st.error("Informe 13 dígitos com um dígito verificador válido.")


st.set_page_config(page_title="CodeGenerator", page_icon="🔷")
st.html("""
    <style>
        .st-key-cabecalho {
            padding: 1rem 1.5rem;
            margin-bottom: .75rem;
            border: 1px solid #233e62;
            border-radius: 1rem;
            background: linear-gradient(120deg, #102549, #101722 75%);
        }
        .st-key-cabecalho h1 { padding: 0; letter-spacing: -.035em; }
    </style>
""")
with st.container(key="cabecalho"):
    st.title("CodeGenerator", anchor=False)
    st.caption("Geradores de SKU e EAN-13")

gerar, lote, validar, sku = st.tabs(["Gerar EAN", "Gerar lote", "Validar EAN", "SKU"])
with gerar:
    st.caption("EAN-13 para testes. A geração não atribui um GTIN oficial pela GS1.")
    painel_ean_individual()
with lote:
    st.caption("Gere até 1.000 EAN-13 de teste a partir de bases consecutivas.")
    painel_lote()
with validar:
    st.caption("Esta validação verifica o formato e o dígito verificador. A atribuição oficial de GTIN exige verificação na GS1.")
    painel_validacao()
with sku:
    painel_sku()
