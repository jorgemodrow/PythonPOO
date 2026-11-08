class Diario:
    def __init__(self, senhamestra='CeV!@'):
        self.__senha = senhamestra
        self.__segredos = []

    def escrever(self, msg):
        self.__segredos.append(msg)

    def ler(self, senha=None):
        if senha == self.__senha:
            print('Diário LIBERADO!')
            for segredo in self.__segredos:
                print(f'- {segredo}')
        else:
            raise PermissionError("Senha inválida! Você não pode ler o diário!")

    @property
    def senha(self):
        raise PermissionError("Ninguém tem permissão de ler a senha")

    @senha.setter
    def senha(self, senhanova):
        senhaantiga = input("Digite a senha antiga para poder trocar: ")

        if senhaantiga == self.__senha:
            self.__senha = senhanova
            print("Senha trocada com sucesso!")
        else:
            raise PermissionError("Para trocar a senha você deve digitar a senha antiga corretamente e a senha nova.")
