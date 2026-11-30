import unittest
from sistema.rateio import dividir_despesa

class TestRateio(unittest.TestCase):
    def test_dividir_120_entre_4(self):
        self.assertEqual(dividir_despesa(120.0, 4), 30.0)

    def test_dividir_por_zero_da_erro(self):
        with self.assertRaises(ValueError):
            dividir_despesa(100.0, 0)