from abc import ABC, abstractmethod
from random import randint, randrange

class Personagem(ABC):
    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida
        self.golpes = []
        self.morto = False

    def atacar(self, alvo, forca = 0):
        if alvo.morto == True:
            print(f"{alvo.nome} já está morto!")
        else:
            golpe = self.golpes[randrange(0, len(self.golpes))]
            print(f"{self.nome}({self.vida}) atacou {alvo.nome}({alvo.vida}) com um {golpe} de força {forca}")

            valor_dano = randint(0, forca)
            alvo.receber_dano(valor_dano)

    def receber_dano(self, dano):
        self.vida -= dano
        print(f"{self.nome} recebeu dano de {dano}!")
        if self.vida < 0:
            self.vida = 0
            self.morto = True
            print(f"{self.nome} morreu!")

    @abstractmethod
    def curar(self):
        pass


class Guerreiro(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Soco", "Golpe de Machado", "Pulo Giratório"]


    def curar(self):
        pontos_cura = randint(1, 100)
        self.vida += pontos_cura
        print(f"{self.nome} enrolou uma atadura nos ferimentos e recuperou {pontos_cura} pontos de vida.")


class Mago(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Bola de Fogo", "Poção de Dano", "Raio de Luz", "Magia Estática"]

    def curar(self):
        pontos_cura = randint(1, 100)
        self.vida += pontos_cura
        print(f"{self.nome} fez uma magia de cura e recuperou {pontos_cura} pontos de vida.")

