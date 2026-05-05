class CarrinhoCompras:
    def __init__(self):
        self.items = []

    def adicionar_produto(self, produto):
        self.items.append(produto)
        print(f"{produto.nome} adicionado ao carrinho com sucesso!")

    def exibir_resumo(self):
        print("\n —————————— Resumo do carrinho ——————————")
        total = 0

        for item in self.items:
            item.exibir_detalhes()
            total += item.get_preco

        print(f"Total a pagar: R$ {total}")
        print("-"*45)