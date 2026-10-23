from rich import print

class Funcionario:
    """
    Cria um funcionário, de determinada empresa, com nome, setor e cargo
    """

    # Atributos de Classe
    empresa = "Curso em Vídeo"

    def __init__(self, nome, setor, cargo):
        # Atributos de Instância
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentacao(self):
        return f"Olá, sou [blue]{self.nome}[/] e sou [blue]{self.cargo}[/] do setor de [blue]{self.setor}[/] da empresa {self.__class__.empresa}"

c1 = Funcionario("Jorge", "TI", "Programador")
print(c1.apresentacao())