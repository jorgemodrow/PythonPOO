from time import sleep

class Livro:
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.total_paginas = paginas
        self.pagina_atual = 1
        print(f"Você acabou de abrir o livro '{self.titulo}' que tem {self.total_paginas} páginas no total.")
        print(f"Você agora está na página {self.pagina_atual}")

    def avancar_paginas(self, avancar=1):
        ultima_pagina = self.pagina_atual + avancar

        if ultima_pagina > self.total_paginas:
            avancar = self.total_paginas - self.pagina_atual
            ultima_pagina = self.total_paginas

        if self.pagina_atual == ultima_pagina:
            print(f"Você já terminou o livro {self.titulo}!")
        else:
            while self.pagina_atual != ultima_pagina:
                self.pagina_atual += 1
                print(f"Pág{self.pagina_atual} ▸ ", end="")

                
            print(f"Você avançou {avancar} páginas e agora está na página {self.pagina_atual}")
            
            if self.pagina_atual == self.total_paginas:
                print(f"Parabéns! Você terminou o livro {self.titulo}!")
    

l1 = Livro("1984", 10)
l1.avancar_paginas(2)
l1.avancar_paginas(8)