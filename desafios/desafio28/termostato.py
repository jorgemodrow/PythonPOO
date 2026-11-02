class Termostato:
    def __init__(self):
        self.__temperatura = 24

    @property
    def temperatura(self):
        return self.__temperatura

    @temperatura.setter
    def temperatura(self, temp):
        if temp < 16:
            self.__temperatura = 16
        elif temp > 30:
            self.__temperatura = 30
        elif temp % 0.5 == 0:
            self.__temperatura = temp
        else:
            raise ValueError(f"Temperatura de {temp} é inválida!")

    @property
    def ftemperatura(self):
        return f"{self.__temperatura} °C"