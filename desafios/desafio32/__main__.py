from rich import inspect
from banco import ContaBancaria

def main():
    cc = ContaBancaria(21201, "Jorge", 50)
    cc.sacar(40)
    print(cc)
    inspect(cc, private=True, methods=True)

if __name__ == "__main__":
    main()