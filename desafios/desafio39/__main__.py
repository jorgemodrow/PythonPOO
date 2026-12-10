from validador import *

def main():
    validar_dado(Usuario(), "guanabara1")
    validar_dado(Email(), "jorgemodrow@gmail.com")
    validar_dado(Senha(), "Sen12@??")


if __name__ == "__main__":
    main()