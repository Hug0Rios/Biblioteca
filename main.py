from model.Biblioteca import Biblioteca


def principal():
    biblioteca = Biblioteca()
    biblioteca.carregarUsuarios()
    biblioteca.carregarLivros()
    biblioteca.carregarEmprestimos()

    print("=== ArmaZen | ARMAFEHU Corporation ===")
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