from model.Biblioteca import Biblioteca
from model.Usuario import Usuario


class Bibliotecario(Usuario):
    def __init__(self, codigo, nome, tipo, login, senha):
        super().__init__(codigo, nome, tipo, login, senha)

    # Menu do bibliotecario: igual ao do cliente, mas sem a opcao de renovar
    def exibirMenu(self, biblioteca):
        opcao = 0
        while opcao != 4:
            print()
            print("1 - Visualizar Empréstimos")
            print("2 - Visualizar Livros")
            print("3 - Sobre")
            print("4 - Sair")

            try:
                opcao = int(input("Escolha uma opção: "))
            except ValueError:
                opcao = -1

            if opcao == 1:
                print("(em construção) Visualizar Empréstimos de todos os clientes")
            else:
                if opcao == 2:
                    biblioteca.listarLivros()
                else:
                    if opcao == 3:
                        biblioteca.exibirSobre()
                    else:
                        if opcao == 4:
                            print("Saindo do sistema... Até logo, " + self.getNome() + "!")
                        else:
                            print("Opção inválida! Escolha um número de 1 a 4.")