from abc import ABC, abstractmethod

class Transporte(ABC):
    def __init__(self, distancia):
        self.distancia = distancia
        self.frete = 0

    @abstractmethod
    def calcular_frete(self):
        pass

class Moto(Transporte):
    def __init__(self, distancia):
        super().__init__(distancia)
        self.fator = 0.50

    def calcular_frete(self):
        self.frete = self.distancia * self.fator
        return f"R$ {self.frete:.2f}"

class Caminhao(Transporte):
    def __init__(self, distancia):
        super().__init__(distancia)
        self.fator = 1.20

    def calcular_frete(self):
        if self.distancia >= 50:
            self.frete = self.distancia * self.fator
            return f"R$ {self.frete:.2f}"
        else:
            return f"Raio mínimo de 50km"

class Drone(Transporte):
    def __init__(self, distancia):
        super().__init__(distancia)
        self.fator = 9.50

    def calcular_frete(self):
        if self.distancia <= 10:
            self.frete = self.distancia * self.fator
            return f"R$ {self.frete:.2f}"
        else:
            return f"Raio máximo de 10km"