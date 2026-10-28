from rich import print, inspect
from classes import Aluno, Professor, Funcionario

def main():
    a1 = Aluno("Jorge", 18, "ADS", "N02")
    p1 = Professor("Carlos", 42, "Banco de Dados", "Titular")
    f1 = Funcionario("Mariana", 35, "Analista Administrativo", "Secretaria Acadêmica")

    a1.fazer_aniversario()
    a1.fazer_matricula()
    p1.dar_aula()
    f1.bater_ponto()

    a1.estudar()
    p1.estudar()
    f1.estudar()

    #inspect(a1, methods=True)
    #inspect(p1, methods=True)
    #inspect(f1, methods=True)

if __name__ == "__main__": # se o nome do arquivo for "__main__"
    main()