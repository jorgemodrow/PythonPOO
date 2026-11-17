from pagamentos import *

def main():
    finalizar_compra(Boleto(), 8749.31)
    finalizar_compra(PIX(), 1500)
    finalizar_compra(CartaoCredito(), 93.20)

if __name__ == "__main__":
    main()