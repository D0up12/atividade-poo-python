# Criando a classe
class Produto:
    
    # Método construtor
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    # Método para exibir informações
    def mostrar_informacoes(self):
        print("Produto:", self.nome)
        print("Preço: R$", self.preco)
        print("Quantidade:", self.quantidade)
        print("----------------------")

    # Método para calcular valor total em estoque
    def valor_total(self):
        total = self.preco * self.quantidade
        print("Valor total em estoque:", total)


# Criando três objetos
produto1 = Produto("Notebook", 3500, 5)
produto2 = Produto("Mouse", 80, 20)
produto3 = Produto("Teclado", 150, 10)

# Exibindo informações dos objetos
produto1.mostrar_informacoes()
produto1.valor_total()

produto2.mostrar_informacoes()
produto2.valor_total()

produto3.mostrar_informacoes()
produto3.valor_total()