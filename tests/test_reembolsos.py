import unittest
from sistema.reembolsos import SolicitarReembolso

class TestReembolsos(unittest.TestCase):
    def test_registrar_solicitacao(self):
        r = SolicitarReembolso("Comprar papel", 25.0)
        self.assertEqual(r.status, "pendente")

    def test_aprovar_reembolso(self):
        r = SolicitarReembolso("Comprar papel", 25.0)
        r.aprovar()
        self.assertEqual(r.status, "aprovado")