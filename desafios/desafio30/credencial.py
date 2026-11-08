from hashlib import sha256

class Credencial:
    def __init__(self):
        self.__hash = None

    @property
    def senha(self):
        return self.__hash

    @senha.setter
    def senha(self, valor):
        if len(valor) > 0:
            self.__hash = sha256(valor.encode('utf-8')).hexdigest()
        else:
            raise ValueError("Senha inválida")

    def validar(self, valor):
        valordigitado = sha256(valor.encode('utf-8')).hexdigest()
        if valordigitado == self.__hash:
            print("Senha confere!")
            return True
        else:
            print("Senha não bate!")
            return False