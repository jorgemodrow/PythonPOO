from rich import inspect

class ContaBancaria:
    """
    Cria uma conta bancária com ID, nome do titular e saldo.
    """
    def __init__(self, id, nome, saldo):
        self.id = id
        self.titular = nome
        self.saldo = saldo
        print(f"Conta {self.id} criada com sucesso. Saldo atual de R$ {self.saldo:,.2f}.")

    def __str__(self):
        return f"A conta {self.id} de {self.titular} tem R$ {self.saldo:,.2f} de saldo."

    def __getstate__(self):
        return f"Estado: ID: {self.id} ; Titular: {self.titular} ; Saldo: R$ {self.saldo:,.2f}"

    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósito de R$ {valor:,.2f} autorizado na conta {self.id}.")

    def sacar(self, valor):
        if (valor > self.saldo):
            print(f"Saque de R$ {valor:,.2f} NEGADO: SALDO INSUFICIENTE. Saldo atual de: R$ {self.saldo:,.2f}")
        else:
            self.saldo -= valor
            print(f"Saque de R$ {valor:,.2f} autorizado na conta {self.id}.")

conta1 = ContaBancaria(21201, "Jorge", 50)
conta1.sacar(80)
conta1.depositar(800)
conta1.sacar(80)
print(conta1)

inspect(conta1)