import csv
import unittest
from io import StringIO

from codegenerator.ean import gerar_ean13, gerar_ean13_lote
from codegenerator.exportacao import exportar_ean13_csv, exportar_skus_csv
from codegenerator.sku import gerar_sku


class TestExportacaoCSV(unittest.TestCase):
    def test_exporta_sku_em_coluna_propria(self):
        sku = gerar_sku("Tênis", "Vento", "Série X-2", "AZUL-CLARO", 7)
        dados = exportar_skus_csv([sku])
        linhas = list(csv.reader(StringIO(dados.decode("utf-8"))))
        self.assertEqual(linhas, [["sku"], ["TEN-VEN-SERIEX2-AZC-007"]])

    def test_exporta_ean13_individual_com_zero_a_esquerda(self):
        codigo = gerar_ean13("012345678901")
        dados = exportar_ean13_csv([codigo])
        linhas = list(csv.reader(StringIO(dados.decode("utf-8"))))
        self.assertEqual(linhas, [["ean13"], ["0123456789012"]])

    def test_exporta_lote_com_um_codigo_por_linha_na_ordem_original(self):
        codigos = gerar_ean13_lote("012345678901", 3)
        dados = exportar_ean13_csv(codigos)
        linhas = list(csv.reader(StringIO(dados.decode("utf-8"))))
        self.assertEqual(
            linhas,
            [["ean13"], ["0123456789012"], ["0123456789029"], ["0123456789036"]],
        )
