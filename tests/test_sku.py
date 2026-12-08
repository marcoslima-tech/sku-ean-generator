import unittest

from codegenerator.cores import CORES
from codegenerator.sku import gerar_sku


class TestGerarSKU(unittest.TestCase):
    def test_normaliza_e_formata_os_segmentos(self):
        sku = gerar_sku("Tênis", "Vento", "Série X-2", " azul-claro ", 7)
        self.assertEqual(sku, "TEN-VEN-SERIEX2-AZC-007")

    def test_omite_sequencial_e_preserva_abreviacoes_curtas(self):
        self.assertEqual(gerar_sku("TV", "Ó", "X2", "preto"), "TV-O-X2-PT")

    def test_preserva_sequencial_com_mais_de_tres_digitos(self):
        self.assertEqual(gerar_sku("TV", "Ar", "X2", "BRANCO", 1000), "TV-AR-X2-BR-1000")

    def test_aceita_as_cores_do_dicionario(self):
        for cor, codigo in CORES.items():
            with self.subTest(cor=cor):
                self.assertEqual(gerar_sku("TV", "Ar", "X2", cor), f"TV-AR-X2-{codigo}")

    def test_rejeita_cor_desconhecida(self):
        with self.assertRaisesRegex(ValueError, "dicionário de cores"):
            gerar_sku("TV", "Ar", "X2", "CIANO")

    def test_rejeita_sequencial_invalido(self):
        for sequencial in (0, -1, 1.5, "7", True):
            with self.subTest(sequencial=sequencial):
                with self.assertRaisesRegex(ValueError, "inteiro positivo"):
                    gerar_sku("TV", "Ar", "X2", "BRANCO", sequencial)

    def test_rejeita_segmentos_que_ficam_vazios_apos_normalizacao(self):
        for categoria, marca, modelo in (("123", "Ar", "X2"), ("TV", " ", "X2"), ("TV", "Ar", "-")):
            with self.subTest(categoria=categoria, marca=marca, modelo=modelo):
                with self.assertRaisesRegex(ValueError, "caracteres válidos"):
                    gerar_sku(categoria, marca, modelo, "BRANCO")
