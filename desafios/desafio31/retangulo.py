class Retangulo:
    def __init__(self, base=1, altura=1):
        self._base = None
        self._altura = None

        self.base = base
        self.altura = altura

    @property
    def base(self):
        return self._base

    @base.setter
    def base(self, valor):
        if not isinstance(valor, float) and not isinstance(valor, int):
            raise TypeError("O valor da base deve ser um número")
        elif valor < 0:
            raise ValueError("O valor não pode ser menor do que zero.")
        else:
            self._base = valor

    @property
    def altura(self):
        return self._altura

    @altura.setter
    def altura(self, valor):
        if not isinstance(valor, float) and not isinstance(valor, int):
            raise TypeError("O valor da base deve ser um número")
        elif valor < 0:
            raise ValueError("O valor não pode ser menor do que zero.")
        else:
            self._altura = valor


    @property
    def medidas(self):
        return f"Base = {self.base} | Altura = {self.altura} | Área = {self.area}"

    @medidas.setter
    def medidas(self, valores:tuple):
        if not isinstance(valores, tuple):
            raise TypeError("As medidas devem ser informadas dentro de uma tupla")
        elif len(valores) != 2:
            raise SyntaxError("Informe uma tupla com apenas dois valores numéricos")

        if isinstance(valores[0], float) or isinstance(valores[0], int):
            self.base = valores[0]
        else:
            raise TypeError("A base deve ser um número")

        if isinstance(valores[1], float) or isinstance(valores[1], int):
            self.altura = valores[1]
        else:
            raise TypeError("A altura deve ser um número")


    @property
    def area(self):
        return self._base * self._altura

    @area.setter
    def area(self, valor):
        raise PermissionError("Área não pode ser configurada desse jeito.")