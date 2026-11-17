from abc import ABC, abstractmethod
import locale

class Pagamento(ABC):
    def __init__(self):
        self._valor = None

    @property
    def fvalor(self):
        #return f"R$ {self._valor:,.2f}"
        locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
        return locale.currency(self._valor, grouping=True, symbol=True, international=False)

    @property
    def valor(self):
        return self._valor

    @valor.setter
    def valor(self, valor):
        if valor > 0:
            self._valor = valor
        else:
            raise ValueError("O pagamento só pode ser efetuado para valores positivos.")

    @abstractmethod
    def pagar(self):
        pass


class Boleto(Pagamento):
    def pagar(self, valor: float):
        try:
            self.valor = valor
            return f"Pagamento CONFIRMADO de {self.fvalor} via Boleto"
        except Exception as e:
            return f"Falha no pagamento de {self.fvalor} via Boleto!"


class PIX(Pagamento):
    def pagar(self, valor: float):
        try:
            self.valor = valor
            return f"Pagamento CONFIRMADO de {self.fvalor} via PIX"
        except Exception as e:
            return f"Falha no pagamento de {self.fvalor} via PIX!"


class CartaoCredito(Pagamento):
    def pagar(self, valor: float):
        try:
            self.valor = valor
            return f"Pagamento CONFIRMADO de {self.fvalor} via Cartão de Crédito"
        except Exception as e:
            return f"Falha no pagamento de {self.fvalor} via Cartão de Crédito!"


def finalizar_compra(forma_pgto:Pagamento, valor:float):
    print(forma_pgto.pagar(valor))
