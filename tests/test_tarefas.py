import unittest
from sistema.tarefas import Tarefa

class TestTarefas(unittest.TestCase):
    def test_cadastrar_tarefa(self):
        t = Tarefa("Limpar banheiro", "2026-11-10")
        self.assertEqual(t.descricao, "Limpar banheiro")
        self.assertEqual(t.status, "pendente")

    def test_concluir_tarefa(self):
        t = Tarefa("Lavar louça", "2026-11-10")
        t.concluir()
        self.assertEqual(t.status, "concluida")

    def test_tarefa_atrasada(self):
        t = Tarefa("Tirar lixo", "2026-11-01")
        self.assertTrue(t.esta_atrasada(data_atual="2026-11-29"))