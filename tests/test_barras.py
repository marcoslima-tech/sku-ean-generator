import unittest
from xml.etree import ElementTree

from codegenerator.barras import gerar_codigo_barras_svg


class TestCodigoBarras(unittest.TestCase):
    def test_gera_svg_com_barras_e_os_treze_digitos(self):
        codigo = "0123456789012"
        svg = ElementTree.fromstring(gerar_codigo_barras_svg(codigo))

        self.assertEqual(svg.tag, "{http://www.w3.org/2000/svg}svg")
        retangulos = svg.findall(".//{*}rect")
        self.assertTrue(any("fill:white" in r.get("style", "") for r in retangulos))
        self.assertTrue(any("fill:black" in r.get("style", "") for r in retangulos))
        self.assertEqual(svg.findtext(".//{*}text"), codigo)

    def test_rejeita_codigo_com_digito_verificador_incorreto(self):
        with self.assertRaisesRegex(ValueError, "verificador válido"):
            gerar_codigo_barras_svg("0123456789013")
