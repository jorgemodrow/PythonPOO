from rich import print
from rich.panel import Panel

class ControleRemoto:

    canal_min:int = 1
    canal_max:int = 5
    volume_min:int = 0
    volume_max:int = 5

    def __init__(self, canal=1, volume=2):
        self.ligado:bool = False
        self.canal:int = canal
        self.volume:int = volume

    def liga_desliga(self):
        self.ligado = not self.ligado

    def aumentar_canal(self):
        if self.ligado:
            if self.canal == ControleRemoto.canal_max:
                self.canal = ControleRemoto.canal_min
            else:
                self.canal += 1   

    def diminuir_canal(self):
        if self.ligado:
            if self.canal == ControleRemoto.canal_min:
                self.canal = ControleRemoto.canal_max
            else:
                self.canal -= 1

    def aumentar_volume(self):
        if (self.ligado) and (self.volume != ControleRemoto.volume_max):
            self.volume += 1

    def diminuir_volume(self):
        if (self.ligado) and (self.volume != ControleRemoto.volume_min):
            self.volume -= 1

    def mostrar_tv(self):
        if not self.ligado:
            print(f"\n" * 10)
            print(Panel("[red]A TV está desligada[/]", title="[ TV ]", width=32))
        else:
            canalf = "CANAL  = "
            for i in range (ControleRemoto.canal_min, ControleRemoto.canal_max+1):
                if i == self.canal:
                    canalf += f"[white on #B8860B] {i} [/]"
                else:
                    canalf += f" {i} "
    
            volumef = f"\nVOLUME = "
        
            for i in range(self.volume):
                volumef += "[white on cyan]  [/]"

            for i in range(self.volume, self.volume_max):
                volumef += "[white on white]  [/]"
        
            conteudo = canalf + volumef
        
            print(f"\n" * 10)    
            print(Panel(conteudo, title="[ TV ]", width=32))

tv = ControleRemoto()

while True:
    tv.mostrar_tv()
    print(f"< CH{tv.canal} >   - VOL{tv.volume} +   ", end="")
    comando = input()
    if comando == "@":
        tv.liga_desliga()
    elif comando == "<":
        tv.diminuir_canal()
    elif comando == ">":
        tv.aumentar_canal()
    elif comando == "-":
        tv.diminuir_volume()
    elif comando == "+":
        tv.aumentar_volume()
    elif comando == "0":
        break