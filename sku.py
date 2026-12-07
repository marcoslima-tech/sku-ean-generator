import re
from cores import normalizar_texto, abreviar_cor


def gerar_sku(categoria, marca, modelo, cor=None, sequencial=None):
    """Gera um SKU com categoria, marca, modelo e campos opcionais."""
    partes = []
    for nome, valor in (("categoria", categoria), ("marca", marca), ("modelo", modelo)):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"Campo obrigatório: {nome}")
        texto = normalizar_texto(valor)
        if not re.fullmatch(r"[A-Z0-9]+(?:-[A-Z0-9]+)*", texto):
            raise ValueError(f"Caracteres inválidos: {nome}")
        if nome != "modelo":
            if not re.match(r"[A-Z]{3}", texto):
                raise ValueError(f"Informe três letras iniciais em {nome}")
            texto = texto[:3]
        partes.append(texto)

    codigo_cor = abreviar_cor(cor)
    if codigo_cor:
        partes.append(codigo_cor)
    if sequencial is not None:
        numero = str(sequencial).strip()
        if numero:
            if not re.fullmatch(r"[0-9]+", numero):
                raise ValueError("Sequencial deve conter apenas dígitos")
            partes.append(numero)
    return "-".join(partes)


if __name__ == "__main__":
    casos = [
        (("cadeira", "prestmix", "Danielle", "Preto", "001"), "CAD-PRE-DANIELLE-PT-001"),
        (("poltrona", "prestmix", "diamante", "Branco"), "POL-PRE-DIAMANTE-BR"),
        (("  organização ", " Útil ", " caixa   grande ", "verde limão"), "ORG-UTI-CAIXA-GRANDE-VDL"),
        (("mesa", "prestmix", "Stella"), "MES-PRE-STELLA"),
        (("mesa", "prestmix", "Stella", None, "009"), "MES-PRE-STELLA-009"),
        (("mesa", "prestmix", "Stella", " ", " "), "MES-PRE-STELLA"),
        (("mesa", "prestmix", "X-20", None, 7), "MES-PRE-X-20-7"),
    ]
    for argumentos, esperado in casos:
        assert gerar_sku(*argumentos) == esperado
        print("OK:", esperado)
    invalidos = [("", "prestmix", "X"), ("mesa", "", "X"), ("mesa", "prestmix", ""), ("ab", "prestmix", "X"), ("mesa", "prestmix", "X/2"), ("mesa", "prestmix", "X", "Turquesa"), ("mesa", "prestmix", "X", None, "A1"), ("mesa", "prestmix", "X", None, -1)]
    for argumentos in invalidos:
        try:
            gerar_sku(*argumentos)
        except ValueError:
            print("OK: entrada inválida rejeitada", argumentos)
        else:
            raise AssertionError(f"Entrada inválida aceita: {argumentos}")
    print(f"{len(casos) + len(invalidos)} testes de SKU passaram!")
