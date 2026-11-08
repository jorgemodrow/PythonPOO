from abc import ABC, abstractmethod

class Funcionario(ABC):
    def __init__(self, nome='Desconhecido', salario=0):
        self.nome = nome
        self.__salario = salario

    @property
    def salario(self):
        return self.__salario

    @salario.setter
    def salario(self, novo_salario):
        if novo_salario > self.__salario:
            self.__salario = novo_salario
        else:
            raise ValueError('O novo salário deve ser maior do que o atual!')

    @abstractmethod
    def calcular_bonus(self) -> float:
        pass

    def __str__(self):
        return f"{self.nome} ganha R$ {self.salario:,.2f} e por ser {self.__class__.__name__} o bônus será de R$ {self.calcular_bonus():,.2f}"


class Gerente(Funcionario):
    def calcular_bonus(self):
        return self.salario * 0.15

class Designer(Funcionario):
    def calcular_bonus(self):
        return self.salario * 0.08

class Desenvolvedor(Funcionario):
    def calcular_bonus(self):
        return self.salario * 0.10