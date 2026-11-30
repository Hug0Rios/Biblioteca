from model.Cliente import Cliente
from model.Bibliotecario import Bibliotecario
from model.Livro import Livro
from model.Emprestimo import Emprestimo
from datetime import datetime

class Biblioteca:
    def __init__(self):
        self.__usuarios = []
        self.__livros = []
        self.__emprestimos = []

    def getUsuarios(self):
        return self.__usuarios

    def addUsuario(self, usuario):
        self.__usuarios.append(usuario)

    def getLivros(self):
        return self.__livros

    def addLivro(self, livro):
        self.__livros.append(livro)

    # Le o usuarios.txt e cria Cliente ou Bibliotecario conforme o tipo
    def carregarUsuarios(self):
        try:
            with open("usuarios.txt", "r", encoding="UTF-8") as arquivo:
                for linha in arquivo:
                    if linha.strip() != "":  # so processa linha que nao esta em branco
                        try:
                            codigo, nome, tipo, login, senha = linha.strip().split(";")
                            # so chega aqui se o split deu certo
                            if tipo == "Cliente":
                                self.addUsuario(Cliente(codigo, nome, tipo, login, senha))
                            else:
                                if tipo == "Bibliotecario":
                                    self.addUsuario(Bibliotecario(codigo, nome, tipo, login, senha))
                        except ValueError:  # linha com campos faltando ou sobrando
                            print("Linha mal formada ignorada: " + linha.strip())
        except FileNotFoundError:
            print("Arquivo usuarios.txt não encontrado!")

    # Procura o usuario com esse login e essa senha; devolve o objeto ou None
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

    def getEmprestimos(self):
        return self.__emprestimos

    def addEmprestimo(self, emprestimo):
        self.__emprestimos.append(emprestimo)

    # Procura na lista de objetos o CLIENTE com esse codigo (None se nao achar)
    def buscarCliente(self, codigo):
        for usuario in self.__usuarios:
            if usuario.getCodigo() == codigo and usuario.getTipo() == "Cliente":
                return usuario
        return None

    # Procura na lista de objetos o livro com esse codigo (None se nao achar)
    def buscarLivro(self, codigo):
        for livro in self.__livros:
            if livro.getCodigo() == codigo:
                return livro
        return None

    # Le o emprestimos.txt (codEmprestimo;codCliente;codLivro;data;renovacoes).
    # O mesmo codigo de emprestimo aparece em ate 3 linhas (uma por livro):
    # o dicionario junta essas linhas num unico objeto Emprestimo.
    def carregarEmprestimos(self):
        emprestimosPorCodigo = {}
        try:
            with open("emprestimos.txt", "r", encoding="utf-8") as arquivo:
                for linha in arquivo:
                    if linha.strip() != "":
                        try:
                            codEmprestimo, codCliente, codLivro, dataTexto, textoRenovacoes = linha.strip().split(";")
                            renovacoes = int(textoRenovacoes)
                            data = datetime.strptime(dataTexto, "%d/%m/%Y")

                            cliente = self.buscarCliente(codCliente)
                            livro = self.buscarLivro(codLivro)

                            if cliente is None or livro is None:
                                print("Cliente ou livro não encontrado, linha ignorada: " + linha.strip())
                            else:
                                # Primeira vez que aparece esse codigo: cria o emprestimo
                                if codEmprestimo not in emprestimosPorCodigo:
                                    emprestimo = Emprestimo(codEmprestimo, cliente, data)
                                    emprestimo.setRenovacoes(renovacoes)
                                    emprestimo.addLivro(livro)
                                    emprestimosPorCodigo[codEmprestimo] = emprestimo
                                else:
                                    # Codigo repetido: so junta se for o mesmo cliente e a mesma data
                                    emprestimo = emprestimosPorCodigo[codEmprestimo]
                                    if emprestimo.getCliente() == cliente and emprestimo.getDataEmprestimo() == data:
                                        emprestimo.addLivro(livro)
                                    else:
                                        print(
                                            "Empréstimo " + codEmprestimo + " com cliente ou data diferente, linha ignorada: " + linha.strip())
                        except ValueError:
                            print("Linha mal formada ou data inválida, ignorada: " + linha.strip())
        except FileNotFoundError:
            print("Arquivo emprestimos.txt não encontrado!")

        # Passa os emprestimos montados do dicionario para a lista da biblioteca
        for emprestimo in emprestimosPorCodigo.values():
            self.addEmprestimo(emprestimo)

    # Procura na lista de objetos o emprestimo com esse codigo (None se nao achar)
    def buscarEmprestimo(self, codigo):
        for emprestimo in self.__emprestimos:
            if emprestimo.getCodigo() == codigo:
                return emprestimo
        return None

    # Opcao 3 do Cliente: renova um emprestimo DO PROPRIO cliente e grava em arquivo
    def renovarEmprestimo(self, cliente, codigo):
        emprestimo = self.buscarEmprestimo(codigo)
        if emprestimo is None or emprestimo.getCliente().getCodigo() != cliente.getCodigo():
            print("Empréstimo " + codigo + " não encontrado entre os seus empréstimos.")
        else:
            if emprestimo.renovar():
                self.gravarEmprestimos()

    # Regrava o emprestimos.txt inteiro a partir dos OBJETOS Emprestimo.
    # Cada livro vira uma linha: codEmprestimo;codCliente;codLivro;data;renovacoes
    def gravarEmprestimos(self):
        try:
            with open("emprestimos.txt", "w", encoding="utf-8") as arquivo:
                for emprestimo in self.__emprestimos:
                    for livro in emprestimo.getLivros():
                        linha = (emprestimo.getCodigo() + ";"
                                 + emprestimo.getCliente().getCodigo() + ";"
                                 + livro.getCodigo() + ";"
                                 + emprestimo.getDataEmprestimo().strftime("%d/%m/%Y") + ";"
                                 + str(emprestimo.getRenovacoes()))
                        arquivo.write(linha + "\n")
        except OSError as erro:
            print("Erro ao gravar emprestimos.txt: " + str(erro))

    # Opcao 1 do Cliente: so os emprestimos do cliente logado
    def listarEmprestimosDoCliente(self, cliente):
        print()
        print("=== Meus empréstimos ===")
        encontrou = False
        for emprestimo in self.__emprestimos:
            if emprestimo.getCliente().getCodigo() == cliente.getCodigo():
                print(emprestimo)
                print()
                encontrou = True
        if not encontrou:
            print("Você não possui empréstimos.")

    # Opcao 1 do Bibliotecario: emprestimos de todos os clientes
    def listarTodosEmprestimos(self):
        print()
        print("=== Empréstimos de todos os clientes ===")
        if len(self.__emprestimos) == 0:
            print("Nenhum empréstimo cadastrado.")
        for emprestimo in self.__emprestimos:
            print(emprestimo)
            print()



    # Tela Sobre: dados da empresa ficticia e do grupo
    def exibirSobre(self):
        print()
        print("=== Sobre ===")
        print("Empresa: ARMAFEHU Corporation")
        print("Programa: ArmaZen")
        print("História: a ARMAFEHU nasceu na garagem de casa, quando nós quatro, com 19 anos,")
        print("          decidimos acabar com a bagunça nos empréstimos de livros. Com um")
        print("          computador emprestado e muito café, criamos o ArmaZen. O nome da")
        print("          empresa junta as iniciais dos fundadores: ARthur, MAteus, FElipe e HUgo.")
        print("Equipe:")
        print("  - Arthur Vieira Rebelo - Desenvolvedor")
        print("  - Mateus Coelho Miranda - Analista de Sistemas")
        print("  - Felipe Alves de Paula - Testador")
        print("  - Hugo de Carvalho Rios - Desenvolvedor ")