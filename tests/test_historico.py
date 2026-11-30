import unittest
from sistema.historico import Historico

class TestHistorico(unittest.TestCase):
    def test_registrar_operacao(self):
        h = Historico()
        h.registrar("Vitor", "Pagou conta de luz")
        self.assertEqual(len(h.registros), 1)
        self.assertEqual(h.registros[0]['autor'], "Vitor")