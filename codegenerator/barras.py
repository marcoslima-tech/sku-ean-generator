"""Renderização de códigos de barras EAN-13."""

from io import BytesIO

from barcode import EAN13
from barcode.writer import SVGWriter

from codegenerator.ean import validar_ean13


def gerar_codigo_barras_svg(codigo: str) -> bytes:
    """Gera a imagem SVG de um EAN-13 matematicamente válido."""
    if not validar_ean13(codigo):
        raise ValueError("Informe um EAN-13 com 13 dígitos e verificador válido.")

    # A biblioteca recebe a base e calcula o mesmo dígito verificador.
    barras = EAN13(codigo[:12], writer=SVGWriter())
    with BytesIO() as imagem:
        barras.write(imagem)
        return imagem.getvalue()
