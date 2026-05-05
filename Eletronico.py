from Produto import Produto

class Eletronico(Produto):
    def __init__(self, nome, preco, Voltagem):
        super().__init__(nome, preco)
        self.voltagem = Voltagem

    def exibir_detalhes(self):
        print(f"Eletrônico: {self.nome} ({self.voltagem}V) | Preço: R$ {self.get_preco}")