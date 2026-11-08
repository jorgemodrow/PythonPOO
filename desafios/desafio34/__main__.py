from bonus_salarial import *

def main():
    funcionarios = [
        Desenvolvedor("Pedro", 18000),
        Designer("José", 25000),
        Gerente("Mariana",45000)
    ]

    for f in funcionarios:
        try:
            f.salario = 25000
        except Exception as e:
            print(f"ERRO: {e}")
        
        print(f)

if __name__ == "__main__":
    main()
