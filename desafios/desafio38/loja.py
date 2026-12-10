class Carrinho:
    def __init__(self):
        self.produtos = []
    
    
    @property
    def total(self):
        return sum(produto.preco for produto in self.produtos)

    def __add__(self, produto):
        if isinstance(produto, Produto):
            self.produtos.append(produto)
        elif isinstance(produto, Carrinho):
            self.produtos.extend(produto.produtos)
        else:
            raise TypeError("Você tentou adicionar algo inválido ao carrinho")

        return self

    def __str__(self):
        texto = "-"*20 + "\n"

        for produto in self.produtos:
            texto += f"{produto.nome} ({formata_dinheiro(produto.preco)})\n"

        texto += "-"*20 + "\n"
        texto += f"Total: {formata_dinheiro(self.total)}"

        return texto


class Produto:
    def __init__(self, nome, preco:float):
        self.nome = nome
        self.preco = preco


def formata_dinheiro(valor:float):
    import locale
    locale.setlocale(locale.LC_ALL, "pt_BR.UTF-8")
    return locale.currency(valor, grouping=True)
