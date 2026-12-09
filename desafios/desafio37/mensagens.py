from rich import print
from rich.panel import Panel

class Mensagem:
    def __init__(self, texto):
        self.texto = texto
        self.titulo = "💬 AVISO 💬"
        self.cores = "white on black"

    def mostrar(self):
        painel = Panel(self.texto, title=self.titulo, width=40, style=self.cores)
        print(painel)


class Alerta(Mensagem):
    def __init__(self, texto):
        super().__init__(texto)
        self.titulo = "⚠️ ALERTA ⚠️"
        self.cores = "black on yellow"


class Erro(Mensagem):
    def __init__(self, texto):
        super().__init__(texto)
        self.titulo = "🚫 ERRO 🚫"
        self.cores = "black on red"