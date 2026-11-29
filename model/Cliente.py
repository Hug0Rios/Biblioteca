from model.Usuario import Usuario

class Cliente(Usuario):
    """Cliente: Vê só os próprios empréstimos e pode renová-los"""
    def __init__(self, codigo, nome, tipo, login, senha):
        super().__init__(codigo, nome, tipo, login, senha)


    # Menu do cliente: repete ate o usuario escolher 5 (Sair)
    def exibirMenu(self, biblioteca):
        opcao = 0
        while opcao != 5:
            print()
            print("1 - Visualizar Empréstimos")
            print("2 - Visualizar Livros")
            print("3 - Renovar Empréstimo")
            print("4 - Sobre")
            print("5 - Sair")

            # Se digitar letra, int() da ValueError: vira -1 e cai no "Opcao invalida"
            try:
                opcao = int(input("Escolha uma opção: "))
            except ValueError:
                opcao = -1

            if opcao == 1:
                biblioteca.listarEmprestimosDoCliente(self)
            else:
                if opcao == 2:
                    biblioteca.listarLivros()
                else:
                    if opcao == 3:
                        codigo = input("Informe o código do empréstimo que deseja renovar: ")
                        biblioteca.renovarEmprestimo(self, codigo)
                    else:
                        if opcao == 4:
                            biblioteca.exibirSobre()
                        else:
                            if opcao == 5:
                                print("Saindo do sistema... Até logo, " + self.getNome() + "!")
                            else:
                                print("Opção inválida! Escolha um número de 1 a 5.")

