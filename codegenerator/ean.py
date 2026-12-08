"""Geração e validação matemática de EAN-13."""


def _tem_digitos(texto: str, quantidade: int) -> bool:
    """Confere o tamanho e aceita somente os caracteres de 0 a 9."""
    return len(texto) == quantidade and texto.isascii() and texto.isdecimal()


def gerar_ean13(base: str) -> str:
    """Acrescenta o dígito verificador a uma base de 12 dígitos."""
    if not _tem_digitos(base, 12):
        raise ValueError("Informe uma base com exatamente 12 dígitos de 0 a 9.")

    soma = 0
    for posicao, digito in enumerate(base, start=1):
        peso = 1 if posicao % 2 == 1 else 3
        soma += int(digito) * peso

    verificador = (-soma) % 10
    return base + str(verificador)


def validar_ean13(codigo: str) -> bool:
    """Confere formato e dígito verificador, sem consultar a GS1."""
    if not _tem_digitos(codigo, 13):
        return False

    base = codigo[:12]
    return gerar_ean13(base) == codigo


def gerar_ean13_lote(base: str, quantidade: int) -> list[str]:
    """Gera até 1.000 códigos a partir de bases consecutivas de 12 dígitos."""
    if not _tem_digitos(base, 12):
        raise ValueError("Informe uma base com exatamente 12 dígitos de 0 a 9.")
    if type(quantidade) is not int or not 1 <= quantidade <= 1000:
        raise ValueError("Informe uma quantidade inteira de 1 a 1.000.")

    inicio = int(base)
    ultima_base = inicio + quantidade - 1
    if ultima_base >= 10**12:
        raise ValueError("A última base do lote ultrapassa 12 dígitos.")

    codigos = []
    for numero in range(inicio, ultima_base + 1):
        base_atual = f"{numero:012d}"
        codigos.append(gerar_ean13(base_atual))

    return codigos
