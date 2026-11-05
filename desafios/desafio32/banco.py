from hashlib import sha256

class ContaBancaria:
    """
    Cria uma conta bancária com ID, nome do titular e saldo.
    """
    def __init__(self, id, nome, saldo:float = 0, senha:str=None):
        self._id = id
        self._titular = nome
        self.__saldo = saldo
        if senha is None:
            senha = self.pede_senha()
        self.__hash = sha256(senha.encode('utf-8')).hexdigest()
        print(f"Conta {self._id} criada com sucesso. Saldo atual de R$ {self.__saldo:,.2f}.")

    @property
    def nome(self):
        return self._titular

    @nome.setter
    def nome(self, valor):
        if self.validar_senha(self.pede_senha()):
            if len(valor) < 3:
                print('ERRO! O nome deve ter no mínimo 3 caracteres.')
            elif not isinstance(valor, str):
                print('ERRO! O nome deve ser uma string.')
            else:
                self._titular = valor
        else:
            print('ERRO! Senha inválida.')


    def __str__(self):
        return f"Estado atual da conta: {self.__dict__}"

    def sacar(self, valor):
        print(f"=== SAQUE NA CONTA {self._id} NO VALOR DE R$ {valor:,.2f} ===")
        chave = self.pede_senha()
        if self.validar_senha(chave):
            valor = abs(valor)
            if (valor > self.__saldo):
                print(f"Saque de R$ {valor:,.2f} NEGADO: SALDO INSUFICIENTE. Saldo atual de: R$ {self.__saldo:,.2f}")
            else:
                self.__saldo -= valor
                print(f"Saque de R$ {valor:,.2f} autorizado na conta {self._id}.")
        else:
            print(f"Saque de R$ {valor:,.2f} NEGADO: SENHA INVÁLIDA. Saldo atual de: R$ {self.__saldo:,.2f}")

    def depositar(self, valor):
        self.__saldo += valor
        print(f"Depósito de R$ {valor:,.2f} autorizado na conta {self._id}.")

    def validar_senha(self, chave):
        if sha256(chave.encode('utf-8')).hexdigest() == self.__hash:
            return True
        else:
            return False

    def pede_senha(self):
        from pwinput import pwinput
        senha = str(pwinput('Digite a senha: '))
        return senha

