from exportador import *

def main():
    u = [
        Usuario("José", "jose@gmail.com"),
        Usuario("João", "joao@outlook.com")
    ]

    a = [
        Aluno("Jorge", "Análise e Desenvolvimento de Sistemas", "3º período"),
        Aluno("Arthur", "Economia", "3º período")
    ]

    exportar_dados(JSON(), u)
    exportar_dados(XML(), a)
    

if __name__ == "__main__":
    main()