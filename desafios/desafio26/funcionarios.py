from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel

class Funcionario(ABC):
    def __init__(self, nome, sal_bruto=0):
        self.nome = nome
        self.sal_bruto = sal_bruto
        self.salario = 0
        self.sal_minimo = 1621
        self.desconto_inss = 0.075 #     7.5% de inss

    def analisar_salario(self):
        mult_salarios_minimos = self.salario / self.sal_minimo
        painel = Panel(f"O salário de [blue]{self.nome}[/] ([purple]{type(self).__name__}[/]) é de [green]R$ {self.salario:,.2f}[/] e corresponde a [yellow]{mult_salarios_minimos:.1f} salários mínimos[/].", title="Análise de Salário", width=50)
        print(painel)

    @abstractmethod
    def calcular_salario(self):
        pass


class FuncionarioHorista(Funcionario):
    def __init__(self, nome, valor_hora, qtd_horas):
        super().__init__(nome)
        self.valor_hora = valor_hora
        self.horas_trabalhadas = qtd_horas

    def calcular_salario(self):
        self.salario = ( self.valor_hora * self.horas_trabalhadas ) * ( 1 - self.desconto_inss )


class FuncionarioMensalista(Funcionario):
    def __init__(self, nome, salario_bruto):
        super().__init__(nome, salario_bruto)

    def calcular_salario(self):
        self.salario = self.sal_bruto * ( 1 - self.desconto_inss )

