from rich import print
from rich.panel import Panel
from rich.rule import Rule
from rich.text import Text
from rich.console import Group

class Produto:
    """
    Cria um produto com nome e preço
    """
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def etiqueta(self):
        conteudo = f"{self.nome.center(36, ' ')}"
        conteudo += f"{'-'*36}"
        precof = f"R$ {self.preco:,.2f}"
        conteudo += f"{precof.center(36, '.')}"

        return Panel(conteudo, title="Produto", width=40)

p1 = Produto("iPhone 17 Pro Max", 25000.85)
p2 = Produto("Macbook Air M5", 8899.90)
p3 = Produto("Papéis A4", 29.99)

print(p1.etiqueta())
print(p2.etiqueta())
print(p3.etiqueta())