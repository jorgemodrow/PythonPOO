class Gamer:
    def __init__(self, nome, nick):
        self.nome = nome
        self.nickname = nick
        self.favoritos = []

    def add_favoritos(self, jogo):
        self.favoritos.append(jogo)
        self.favoritos = sorted(self.favoritos, key=str.lower)

    def ficha(self):
        print(f"Jogador <{self.nickname}>")
        print(f"Nome real: {self.nome}")
        print("Jogos favoritos:")

        if len(self.favoritos) == 0:
            print("O jogador ainda não adicionou jogos favoritos")
        else:
            for i in range (0, len(self.favoritos)):
                print(self.favoritos[i])

j1 = Gamer("Jorge Modrow", "cimaffini")
j1.add_favoritos("Minecraft")
j1.add_favoritos("CS2")
j1.add_favoritos("Rocket League")
j1.ficha()
