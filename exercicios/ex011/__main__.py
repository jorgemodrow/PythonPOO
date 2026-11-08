from classes import *

def main():
    c1 = Carteira(100)
    c2 = Carteira(100)

    c1 -= c2
    print(c1)

if __name__ == "__main__":
    main()