import unittest
from sistema.multas import aplicar_multa

class TestMultas(unittest.TestCase):
    def test_aplicar_multa_atraso(self):
        self.assertEqual(aplicar_multa(atrasou=True, valor_base=10.0), 10.0)

    def test_sem_multa_no_prazo(self):
        self.assertEqual(aplicar_multa(atrasou=False, valor_base=10.0), 0.0)