from Roupa import Roupa
from Eletronico import Eletronico
from carrinho import CarrinhoCompras
from Remocao import Remover

import os
import time

def exibir_menu():
    print("\n" + "="*45)
    print("————————— Meno Da Loja —————————")
    print("="*45)
    print("1 - Adicionar Roupa")
    print("2 - Adicionar Eletrônico")
    print("3 - Ver Resumo do Carrinho")
    print("4 - Remover Produto Do Carrinho")
    print("0 - Sair da Loja")
    print("="*45)

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    carrinho = CarrinhoCompras()

    print("\n Bem-Vindo ao Sistema De Loja Virtual")

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        match (opcao):
            case "1":
                os.system('cls' if os.name == 'nt' else 'clear')
                print("\n———————————— Cadastro De Roupas ————————————")
                nome = input("Nome da Roupa: ")

                try:
                    preco = float(input("Preço Da Roupa: "))
                    tamanho = input("Tamanho da Roupa (P/M/G): ")
                    nova_roupa = Roupa(nome, preco, tamanho)
                    carrinho.adicionar_produto(nova_roupa)
                except ValueError:
                    print("Algo deu errado, tente de novo")

            case "2":
                os.system('cls' if os.name == 'nt' else 'clear')
                print("\n —————————— Cadastrando Eletrônico ——————————")
                nome = input("Nome do eletrônico: ")
                
                try:
                    preco = float(input("Preço do produto: R$ "))
                    voltagem = input("Voltagem (ex 110V/220V):")
                    novo_eletronico = Eletronico(nome, preco, voltagem)
                    carrinho.adicionar_produto(novo_eletronico)
                except ValueError:
                    print("Algo deu errado, tente de novo")

            case "3":
                os.system('cls' if os.name == 'nt' else 'clear')
                carrinho.exibir_resumo()

            case "4":
                remover = input("Digite o nome do produto que gostaria de remover: ")
                Remover()

            case "0":
                os.system('cls' if os.name == 'nt' else 'clear')
                print("Fechando o Programa...")
                time.sleep(4)
                print("Até logooo :3")
                break

            case _:
                print("Opção invalida, tente novamente digitando as opções que estão aparecendo")


if __name__ == "__main__":
    main()