from ex008 import ContaBancaria

def main():
    c1 = ContaBancaria(111, "Jorge", 1600)
    c1.depositar(500)
    c1._titular = "Gabriel" # Não mexa, pois 'Adultos estão consentindo'...
    print(c1)

if __name__ == "__main__":
    main()