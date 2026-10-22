from rich import print
from rich.panel import Panel

caixa = Panel("Esse aqui é um painel", title="Mensagem", style="bold red", width=15)

print(caixa)