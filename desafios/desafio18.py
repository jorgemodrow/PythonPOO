class Churrasco:
    """
    Mostra o quanto de carne deve ser comprado para um churrasco e os valores, dado o número de pessoas presentes.
    """

    consumo_padrao = 0.4 # cada pessoa come em média 400g de carne
    preco_kg = 82.40 # cada kg de carne custa R$ 82.40

    def __init__(self, titulo, quant):
        self.titulo = titulo
        self.quant = quant

    def __str__(self):
        return f"Esse é {self.titulo} com {self.quant} pessoas participando."

    def calcular_qtd_carne(self) -> float: # sempre retornará um valor float
        return self.quant * Churrasco.consumo_padrao

    def calcular_custo_total(self) -> float:
        return self.calcular_qtd_carne() * self.__class__.preco_kg

    def calcular_custo_individual(self) -> float:
        return self.calcular_custo_total() / self.quant
    
    def analisar(self):
        print(f"Analisando {self.titulo} com {self.quant} convidados")
        print("Cada participante comerá 0.4Kg e cada Kg custa R$ 82.40")
        
        print(f"Recomendo comprar {self.calcular_qtd_carne():.1f}Kg de carne")
        print(f"O custo total será de R$ {self.calcular_custo_total():,.2f}")
        print(f"Cada pessoa pagará R$ {self.calcular_custo_individual():,.2f} para participar")

c1 = Churrasco("Niver do Jorge", 10)
c1.analisar()

c2 = Churrasco("Ano Novo", 80)
c2.analisar()