from arquivo import *

def main():
    a1 = PDF("comprovante_pix", 1_200_000)
    a2 = DOC("modelo_redacao", 900_000)
    print("Arquivos: ")
    print(a1.nome_completo)
    print(a2.nome_completo)
    print("Vamos abrir:")
    abrir_arquivo(a1)
    abrir_arquivo(a2)

if __name__ == "__main__":
    main()