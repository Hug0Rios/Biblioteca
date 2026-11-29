from model.Biblioteca import Biblioteca


def principal():
    biblioteca = Biblioteca()
    biblioteca.carregarUsuarios()
    biblioteca.carregarLivros()#perguntar em qual é mais pesado em um sistema real carregar todso os livros ou transformar em objeto linha por linha e oque eu nao quier descartar

    print("=== NomeDoSistema | NomeDaEmpresa ===")
    login = input("Informe o login do usuário: ")
    senha = input("Informe a senha do usuário: ")

    usuario = biblioteca.autenticar(login, senha)
    if usuario is None:
        print("Acesso negado! Login ou senha inválidos.")
    else:
        print("Bem-vindo(a), " + usuario.getNome() + "!")
        usuario.exibirMenu(biblioteca)   # polimorfismo: cada tipo mostra o seu menu


if __name__ == '__main__':
    principal()