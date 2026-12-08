import unittest

from codegenerator.ean import gerar_ean13, gerar_ean13_lote, validar_ean13


class TestEAN13(unittest.TestCase):
    def test_gera_codigo_e_preserva_zero_a_esquerda(self):
        self.assertEqual(gerar_ean13("012345678901"), "0123456789012")

    def test_gera_verificador_zero_quando_a_soma_e_multipla_de_dez(self):
        self.assertEqual(gerar_ean13("000000000013"), "0000000000130")

    def test_rejeita_bases_malformadas(self):
        for base in ("123", "0123456789012", "01234567890A", "01234567890 ", "０12345678901"):
            with self.subTest(base=base):
                with self.assertRaisesRegex(ValueError, "12 dígitos"):
                    gerar_ean13(base)

    def test_valida_codigo_completo(self):
        self.assertTrue(validar_ean13("0123456789012"))

    def test_rejeita_digito_verificador_incorreto(self):
        self.assertFalse(validar_ean13("0123456789013"))

    def test_rejeita_codigos_malformados(self):
        for codigo in ("", "012345678901", "01234567890120", "012345678901A", "012345678901２"):
            with self.subTest(codigo=codigo):
                self.assertFalse(validar_ean13(codigo))


class TestEAN13Lote(unittest.TestCase):
    def test_gera_codigos_consecutivos_e_preserva_zeros_a_esquerda(self):
        esperados = ["0123456789012", "0123456789029", "0123456789036"]
        self.assertEqual(gerar_ean13_lote("012345678901", 3), esperados)
        self.assertEqual(gerar_ean13_lote("012345678901", 3), esperados)

    def test_aceita_quantidade_maxima_com_codigos_validos_e_unicos(self):
        codigos = gerar_ean13_lote("000000000001", 1000)
        self.assertEqual(len(codigos), 1000)
        self.assertEqual(len(set(codigos)), 1000)
        self.assertTrue(all(validar_ean13(codigo) for codigo in codigos))

    def test_aceita_a_ultima_base_com_quantidade_minima(self):
        self.assertEqual(gerar_ean13_lote("999999999999", 1), ["9999999999994"])

    def test_rejeita_lote_que_ultrapassa_doze_digitos(self):
        with self.assertRaisesRegex(ValueError, "ultrapassa 12 dígitos"):
            gerar_ean13_lote("999999999999", 2)

    def test_rejeita_base_malformada(self):
        with self.assertRaisesRegex(ValueError, "exatamente 12 dígitos"):
            gerar_ean13_lote("01234567890A", 3)

    def test_rejeita_quantidades_invalidas(self):
        for quantidade in (0, -1, 1001, 1.5, "3", True):
            with self.subTest(quantidade=quantidade):
                with self.assertRaisesRegex(ValueError, "quantidade inteira"):
                    gerar_ean13_lote("012345678901", quantidade)
