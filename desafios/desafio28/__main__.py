from termostato import Termostato

def main():
    t = Termostato()
    t.temperatura = 18.2
    print(t.ftemperatura)

if __name__ == '__main__':
    main()