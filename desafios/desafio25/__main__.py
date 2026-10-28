from pygments import style

from transportes import *
from rich import print
from rich.table import Table

def main():
    dist = 80

    tabela = Table(title="Tabela de Fretes", title_style="italic")
    tabela.add_column("Distância")
    tabela.add_column("Tipo")
    tabela.add_column("Frete")

    viagem = [Moto(dist), Caminhao(dist), Drone(dist)]

    for i in range(0,3):
        tabela.add_row(f"{dist}Km", f"{type(viagem[i]).__name__}", f"{viagem[i].calcular_frete()}")

    print(tabela)

    # entrega = Moto(dist)
    # print(f"Entrega de {type(entrega).__name__} em {dist}km = {entrega.calcular_frete()}")


if __name__ == "__main__":
    main()