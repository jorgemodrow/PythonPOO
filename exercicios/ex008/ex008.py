class ContaBancaria:
    """
    Cria uma conta bancária com ID, nome do titular e saldo.
    """
    def __init__(self, id, nome, saldo):
        self.id = id # public (+)
        self._titular = nome # protected (#)
        self.__saldo = saldo # private (-)
        print(f"Conta {self.id} criada com sucesso. Saldo atual de R$ {self.__saldo:,.2f}.")

    def __str__(self):
        return f"Estado atual da conta: {self.__dict__}"

    def __getstate__(self):
        return f"Estado: ID: {self.id} ; Titular: {self._titular} ; Saldo: R$ {self.__saldo:,.2f}"

    def depositar(self, valor):
        valor = abs(valor) # se o valor for negativo ele transforma em positivo, se for positivo mantém
        self.__saldo += valor
        print(f"Depósito de R$ {valor:,.2f} autorizado na conta {self.id}.")

    def sacar(self, valor):
        valor = abs(valor)  # se o valor for negativo ele transforma em positivo, se for positivo mantém
        if (valor > self.__saldo):
            print(f"Saque de R$ {valor:,.2f} NEGADO: SALDO INSUFICIENTE. Saldo atual de: R$ {self.__saldo:,.2f}")
        else:
            self.__saldo -= valor
            print(f"Saque de R$ {valor:,.2f} autorizado na conta {self.id}.")