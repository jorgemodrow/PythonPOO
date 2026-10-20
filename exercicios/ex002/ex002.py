# Declaração de classe

class Gafanhoto:
    """
    Essa classe cria um Gafanhoto, que é uma pessoa que tem nome e idade.

    Para criar uma nova pessoa, use
    variavel = Gafanhoto(nome, idade)
    """
    def __init__(self, nome = "Desconhecido", idade = 0): # Método Construtor
        # Atributos de Instância
        self.nome = nome
        self.idade = idade

    # Métodos de instância
    def aniversario(self):
        self.idade += 1

    def __str__(self): # Dunder method para retornar uma string representando o objeto
        return f"{self.nome} é um Gafanhoto(a) e tem {self.idade} anos de idade."

    def __getstate__(self): # Dunder method para retornar o estado do objeto
        return f"Estado: Nome: {self.nome} ; Idade: {self.idade}"
    
# Declaração de objetos
g1 = Gafanhoto("Jorge", 17)
g1.aniversario()
print(g1) # Por padrão, o método __str__ é chamado
print(g1.__getstate__()) # Method
#print(g1.__dict__) # Dunder attribute
#print(g1.__doc__) # Dunder Attribute
#print(g1.__class__) # Dunder Attribute
