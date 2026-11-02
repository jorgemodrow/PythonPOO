class Avaliacao:
    def __init__(self, nome, disciplina, nota=0):
        self.nome = nome
        self.disciplina = disciplina
        self._nota = nota

    def __str__(self):
        return f"Estado atual do objeto: {self.__dict__}"

    # Métodos Acessores

    def get_nota(self): # Método Getter
        return self._nota

    def set_nota(self, valor): # Método Setter
        if 0 <= valor <= 10:
            self._nota = valor
        else:
            print("Nota inválida!")