from abc import ABC, abstractmethod
from math import pi

class FormaGeometrica(ABC):
    def __init__(self, qtd_lados):
        self.qtd_lados = qtd_lados

    @abstractmethod
    def perimetro(self):
        pass

    @abstractmethod
    def area(self):
        pass

class Quadrado(FormaGeometrica):
    def __init__(self, lado):
        super().__init__(4)
        self.qtd_lados = 4
        self.lado = lado

    def perimetro(self) -> float:
        return self.lado * self.qtd_lados

    def area(self) -> float:
        return self.lado ** 2

class Circulo(FormaGeometrica):
    def __init__(self, raio):
        super().__init__(0)
        self.raio = raio

    def perimetro(self) -> float:
        return 2 * pi * self.raio

    def area(self) -> float:
        return pi * (self.raio ** 2)






