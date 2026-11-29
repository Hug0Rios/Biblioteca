from model.Cliente import Cliente
from model.Bibliotecario import Bibliotecario
from model.Livro import Livro

class Biblioteca:
    def __init__(self):
        self.__usuarios = []
        self.__livros = []

    def getUsuarios(self):
        return self.__usuarios

    def addUsuario(self, usuario):
        self.__usuarios.append(usuario)

    def getLivros(self):
        return self.__livros

    def addLivro(self, livro):
        self.__livros.append(livro)

    # Le o usuarios.txt e cria Cliente ou Bibliotecario conforme o campo tipo
    def carregarUsuarios(self):
        try:
            with open("usuarios.txt", "r") as arquivo:
                for linha in arquivo:
                    if linha.strip() != "":  # so processa linha que nao esta em branco
                        try:
                            codigo, nome, tipo, login, senha = linha.strip().split(";")
                            # so chega aqui se o split deu certo
                            if tipo == "Cliente":
                                self.addUsuario(Cliente(codigo, nome, tipo, login, senha))
                            elif tipo == "Bibliotecario":
                                self.addUsuario(Bibliotecario(codigo, nome, tipo, login, senha))
                        except ValueError:  # linha com campos faltando ou sobrando
                            print("Linha mal formada ignorada: " + linha.strip())
        except FileNotFoundError:
            print("Arquivo usuarios.txt não encontrado!")

    # Procura o usuario com esse login E essa senha; devolve o objeto ou None
    def autenticar(self, login, senha):
        for usuario in self.__usuarios:
            if usuario.getLogin() == login and usuario.getSenha() == senha:
                return usuario
        return None

    # Le o livros.txt (codigo;titulo;autor) e cria um objeto Livro por linha
    def carregarLivros(self):
        try:
            with open("livros.txt", "r", encoding="utf-8") as arquivo:
                for linha in arquivo:
                    if linha.strip() != "":
                        try:
                            codigo, titulo, autor = linha.strip().split(";")
                            self.addLivro(Livro(codigo, titulo, autor))
                        except ValueError:
                            print("Linha mal formada ignorada: " + linha.strip())
        except FileNotFoundError:
            print("Arquivo livros.txt não encontrado!")

    # Opcao "Visualizar Livros": mostra o acervo
    def listarLivros(self):
        print()
        print("=== Acervo da biblioteca ===")
        for livro in self.__livros:
            print(livro)

    # Tela Sobre: dados da empresa ficticia e do grupo (igual para os dois menus)
    def exibirSobre(self):
        print()
        print("=== Sobre ===")
        print("Empresa: NomeDaEmpresa")
        print("Programa: NomeDoSistema")
        print("História: escreva aqui a breve história da empresa.")
        print("Equipe:")
        print("  - Arthur Vieira Rebelo - Desenvolvedor")
        print("  - Integrante 2 - Analista de Sistemas")
        print("  - Integrante 3 - Testador")