import unittest
from sistema.regras import ConfiguracaoMulta

class TestRegras(unittest.TestCase):
    def test_alterar_valor_multa(self):
        config = ConfiguracaoMulta()
        config.atualizar_valor(15.0)
        self.assertEqual(config.valor_multa, 15.0)