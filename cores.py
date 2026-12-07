import re
import unicodedata

# Chaves normalizadas e abreviações aprovadas.
CORES = {
    "BRANCO": "BR", "PRETO": "PT", "AZUL": "AZ",
    "ROSA": "RS", "ROXO": "RX", "CINZA": "CNZ",
    "MARROM": "MRR", "VERMELHO": "VM", "VERDE": "VD",
    "AMARELO": "AM", "LARANJA": "LJ", "BEGE": "BG",
    "LILAS": "LL", "TRANSPARENTE": "TRP", "DOURADO": "DR",
    "PRATA": "PRT", "AZUL-CLARO": "AZC", "AZUL-ESCURO": "AZE",
    "VERDE-LIMAO": "VDL", "COLORIDO": "COL",
}


def normalizar_texto(texto):
    """Remove acentos e padroniza maiúsculas e separadores."""
    texto = unicodedata.normalize("NFD", texto.strip().upper())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return re.sub(r"\s*-\s*|\s+", "-", texto)


def abreviar_cor(cor=None):
    """Retorna a abreviação; rejeita cores não cadastradas."""
    if cor is None or not cor.strip():
        return ""
    chave = normalizar_texto(cor)
    if chave not in CORES:
        raise ValueError(f"Cor não cadastrada: {chave}")
    return CORES[chave]


if __name__ == "__main__":
    esperadas = dict(zip(
        "BRANCO PRETO AZUL ROSA ROXO CINZA MARROM VERMELHO VERDE AMARELO LARANJA BEGE LILÁS TRANSPARENTE DOURADO PRATA AZUL-CLARO AZUL-ESCURO VERDE-LIMÃO COLORIDO".split(),
        "BR PT AZ RS RX CNZ MRR VM VD AM LJ BG LL TRP DR PRT AZC AZE VDL COL".split(),
    ))
    assert len(CORES) == 20
    for cor, codigo in esperadas.items():
        assert abreviar_cor(cor) == codigo
        assert abreviar_cor(cor.lower()) == codigo
    print("OK: 20 cores, maiúsculas e minúsculas")
    assert len(set(CORES.values())) == 20
    assert all(re.fullmatch(r"[A-Z]{1,3}", v) for v in CORES.values())
    print("OK: abreviações únicas de até três letras")
    assert abreviar_cor(" lilás ") == "LL"
    assert abreviar_cor("verde   limão") == "VDL"
    assert abreviar_cor("Azul - claro") == "AZC"
    print("OK: acentos, espaços e nomes compostos")
    for cor in (None, "", "   "):
        assert abreviar_cor(cor) == ""
    print("OK: ausência de cor")
    try:
        abreviar_cor("Turquesa")
    except ValueError:
        print("OK: cor inexistente rejeitada")
    else:
        raise AssertionError("Cor inexistente aceita")
    print("Todos os testes passaram!")
