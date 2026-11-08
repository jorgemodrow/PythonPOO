class Carteira:
    def __init__(self, saldo:int|float = 0):
        self.__saldo = saldo

    @property
    def saldo(self):
        return self.__saldo

    @saldo.setter
    def saldo(self, valor):
        raise PermissionError("Você não tem autorização para trocar o saldo desse jeito.")

    def __eq__(self, outro) -> bool:
        if self.__saldo == outro.__saldo:
            return True
        else:
            return False

    def __iadd__(self, outro:int|float):
        self.__saldo = self.__saldo + outro.__saldo
        return self.__saldo

    def __isub__(self, outro:int|float):
        self.__saldo = self.__saldo - outro.__saldo
        return self.__saldo