class ContaBancaria:
    """
    Cria uma conta bancária com ID, nome do titular e saldo.
    """
    def __init__(self, id, nome, saldo = 0):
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

print("=== CRIAR CONTA BANCÁRIA ===")
idconta = int(input("ID da conta: "))
titularconta = input("Nome do Titular: ")
saldoconta = float(input("Saldo Inicial: "))

conta1 = ContaBancaria(idconta, titularconta, saldoconta)

while True:
    print("""Opções:
    
    [1] Mostrar Estado da Conta
    [2] Mostrar saldo disponível
    [3] Depositar
    [4] Sacar
    [5] Encerrar programa
    """)

    opcao = int(input("Digite sua opção: "))

    if opcao == 1:
        print(conta1.__getstate__())
    elif opcao == 2:
        print(conta1)
    elif opcao == 3:
        valor = float(input("Quantia (R$): "))
        conta1.depositar(valor)
    elif opcao == 4:
        valor = float(input("Quantia (R$): "))
        conta1.sacar(valor)
    elif opcao == 5:
        break
    else:
        print("Opção inválida!")

print("Encerrando o programa...")