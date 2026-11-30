class SolicitarReembolso:
    def __init__(self, descricao, valor):
        self.descricao = descricao
        self.valor = valor
        self.status = "pendente"

    def aprovar(self):
        self.status = "aprovado"