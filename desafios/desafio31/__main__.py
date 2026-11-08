from desafios.desafio31 import retangulo
from retangulo import Retangulo
from rich import print, inspect

def main():
    r = Retangulo(10,20)

    try:
        r.base = 12
        r.altura = -4
    except Exception as e:
        print(f"Ocorreu um erro do tipo {type(e).__name__}: {e}")

    inspect(r, private=True, methods=True)

if __name__ == '__main__':
    main()