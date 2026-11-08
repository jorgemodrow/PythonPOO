from rich import inspect
from pessoa import *

def main():
    a1 = Aluno('Jorge', 2010, 'ADS')
    a1.nascimento = 2008
    a1.add_curso('ADS')
    a1.curso = 'TI'
    inspect(a1, private=True, methods=True)

if __name__ == "__main__":
    main()