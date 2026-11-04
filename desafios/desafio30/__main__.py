from credencial import Credencial

def main():
    c = Credencial()
    c.senha = 'cursoemvideo'
    print(c.senha)
    c.validar("CursoEmVídeo")

if __name__ == "__main__":
    main()