from diario import Diario

def main():
    d = Diario("Gafanhoto")

    d.escrever("Bom dia!")
    d.escrever("Boa tarde!")
    d.escrever("Boa noite!")

    d.ler("Gafanhoto")

    d.senha = "jorge"
    d.ler("jorge")

if __name__ == '__main__':
    main()