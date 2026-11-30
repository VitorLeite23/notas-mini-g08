class Tarefa:
    def __init__(self, descricao, prazo):
        self.descricao = descricao
        self.prazo = prazo
        self.status = "pendente"

    def concluir(self):
        self.status = "concluida"

    def esta_atrasada(self, data_atual):
        return self.status == "pendente" and data_atual > self.prazo