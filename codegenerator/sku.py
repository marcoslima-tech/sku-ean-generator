"""Geração de SKUs a partir dos dados de um produto."""

import re
import unicodedata

from codegenerator.cores import CORES


def _normalizar(texto: str) -> str:
    """Converte para maiúsculas e remove as marcas de acentuação."""
    decomposto = unicodedata.normalize("NFD", texto.upper())
    return "".join(
        caractere for caractere in decomposto
        if not unicodedata.combining(caractere)
    )


def gerar_sku(
    categoria: str,
    marca: str,
    modelo: str,
    cor: str,
    sequencial: int | None = None,
) -> str:
    """Monta o SKU. Use None para omitir o sequencial."""
    categoria = re.sub(r"[^A-Z]", "", _normalizar(categoria))[:3]
    marca = re.sub(r"[^A-Z]", "", _normalizar(marca))[:3]
    modelo = re.sub(r"[^A-Z0-9]", "", _normalizar(modelo))

    if not all((categoria, marca, modelo)):
        raise ValueError("Preencha categoria, marca e modelo com caracteres válidos.")

    codigo_cor = CORES.get(cor.strip().upper())
    if codigo_cor is None:
        raise ValueError("Escolha uma cor do dicionário de cores.")

    segmentos = [categoria, marca, modelo, codigo_cor]
    if sequencial is not None:
        if type(sequencial) is not int or sequencial <= 0:
            raise ValueError("O sequencial deve ser um inteiro positivo.")
        segmentos.append(f"{sequencial:03d}")

    return "-".join(segmentos)
