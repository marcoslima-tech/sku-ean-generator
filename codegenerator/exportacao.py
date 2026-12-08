"""Exportação de SKUs e EAN-13 para CSV."""

import csv
from collections.abc import Iterable
from io import StringIO


def _montar_csv(coluna: str, codigos: Iterable[str]) -> bytes:
    """Escreve um cabeçalho e uma linha por código."""
    with StringIO(newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow([coluna])
        for codigo in codigos:
            escritor.writerow([codigo])
        return arquivo.getvalue().encode("utf-8")


def exportar_skus_csv(skus: Iterable[str]) -> bytes:
    """Gera o conteúdo de skus.csv em UTF-8."""
    return _montar_csv("sku", skus)


def exportar_ean13_csv(codigos: Iterable[str]) -> bytes:
    """Gera o conteúdo de ean13.csv em UTF-8."""
    return _montar_csv("ean13", codigos)
