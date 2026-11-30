class Historico:
    def __init__(self):
        self.registros = []

    def registrar(self, autor, acao):
        self.registros.append({"autor": autor, "acao": acao})