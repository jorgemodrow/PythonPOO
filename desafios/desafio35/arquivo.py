from abc import ABC

class Arquivo(ABC):
    def __init__(self, nome, ext, bytes):
        self.nome = nome
        self.tamanho = bytes
        self.extensao = ext
        self._extensao = ''
        self.ferramenta = ''

    @property
    def extensao(self):
        return self._extensao

    @extensao.setter
    def extensao(self, ext):
        formatos = ['pdf', 'doc', 'docx']
        ext = ext.lower().strip()

        if ext in formatos:
            self._extensao = ext
        else:
            raise AttributeError("O arquivo está em um formato não suportado")

    @property
    def nome_completo(self):
        return f"'{self.nome.strip()}{self._extensao}' ({self.tamanho/1_000_000:,.1f}MB)"

    def abrir(self):
        print(f"Abrindo o arquivo {self.nome_completo} no {self.ferramenta}")

class PDF(Arquivo):
    def __init__(self, nome, bytes):
        super().__init__(nome, 'pdf', bytes)
        self.ferramenta = "Adobe Reader"

class DOC(Arquivo):
    def __init__(self, nome, bytes):
        super().__init__(nome, 'docx', bytes)
        self.ferramenta = "Microsoft Word"

def abrir_arquivo(arquivo):
    arquivo.abrir()