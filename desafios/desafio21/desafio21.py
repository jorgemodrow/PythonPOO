from rich import print

class Caneta:
    def __init__(self, cor = "azul"):
        match cor.lower().strip():
            case "verde":
                self.cor = "green"
            case "vermelha" | "vermelho":
                self.cor = "red"
            case "azul":
                self.cor = "blue"

        self.destampado = False

    def destampar(self):
        self.destampado = True

    def tampar(self):
        self.destampado = False

    def escrever(self, texto):
        if self.destampado == False:
            print("A caneta está tampada!")
        else:
            print(f"[{self.cor}]{texto}[/]", end="")

    def quebrar_linha(self, qtd=1):
        print("\n" * qtd, end='')

c1 = Caneta("verde")
c2 = Caneta("vermelho")
c3 = Caneta("azul")

c1.destampar()
c2.destampar()
c3.destampar()

c3.quebrar_linha()
c3.escrever("Olá, Mundo! :earth_americas:")
c3.quebrar_linha(2)
c1.escrever("Jorge ")
c2.escrever("Gabriel ")
c3.escrever("Modrow")
c1.quebrar_linha(2)