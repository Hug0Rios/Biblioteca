from datetime import datetime, timedelta

# Regras fixas
PRAZO_DIAS = 14          # prazo de devolucao e dias somados por renovacao
MAX_RENOVACOES = 2       # cada emprestimo pode ser renovado no maximo 2 vezes
MULTA_POR_DIA = 1.50     # R$ por dia de atraso, por livro
MAX_LIVROS = 3           # um emprestimo tem de 1 a 3 livros


class Emprestimo:
    def __init__(self, codigo, cliente, dataEmprestimo):
        self.__codigo = codigo
        self.__cliente = cliente                # associacao 1: objeto Cliente
        self.__dataEmprestimo = dataEmprestimo  # objeto datetime
        self.__livros = []                      # associacao n: objetos Livro
        self.__renovacoes = 0

    def setCodigo(self, codigo):
        self.__codigo = codigo

    def getCodigo(self):
        return self.__codigo

    def setCliente(self, cliente):
        self.__cliente = cliente

    def getCliente(self):
        return self.__cliente

    def setDataEmprestimo(self, dataEmprestimo):
        self.__dataEmprestimo = dataEmprestimo

    def getDataEmprestimo(self):
        return self.__dataEmprestimo

    def setLivros(self, livros):
        self.__livros = livros

    def getLivros(self):
        return self.__livros

    def setRenovacoes(self, renovacoes):
        self.__renovacoes = renovacoes

    def getRenovacoes(self):
        return self.__renovacoes

    def removeLivro(self, livro):
        self.__livros.remove(livro)

    # Adiciona um livro não passando do limite de 3 por emprestimo.
    def addLivro(self, livro):
        if len(self.__livros) < MAX_LIVROS:
            self.__livros.append(livro)
        else:
            print("Empréstimo " + self.__codigo + " já tem " + str(MAX_LIVROS) + " livros. Livro ignorado.")

    # Data prevista = data do emprestimo + 14 dias + 14 dias por renovacao
    def getDataPrevista(self):
        diasDePrazo = PRAZO_DIAS + self.__renovacoes * PRAZO_DIAS
        return self.__dataEmprestimo + timedelta(days=diasDePrazo)

    # Quantos dias passou da data prevista (0 se ainda continua no prazo)
    def getDiasAtraso(self):
        diferenca = datetime.now() - self.getDataPrevista()
        if diferenca.days > 0:
            return diferenca.days
        return 0

    def estaAtrasado(self):
        return self.getDiasAtraso() > 0

    # Multa = R$ 1,50 x dias de atraso x quantidade de livros
    def calcularMulta(self):
        return self.getDiasAtraso() * MULTA_POR_DIA * len(self.__livros)

    # Devolve True se renovou e False se não foi possivel.
    def renovar(self):
        if self.estaAtrasado():
            print("Não é possível renovar: o empréstimo está atrasado.")
            return False
        else:
            if self.__renovacoes >= MAX_RENOVACOES:
                print("Não é possível renovar: limite de " + str(MAX_RENOVACOES) + " renovações atingido.")
                return False
            else:
                self.__renovacoes = self.__renovacoes + 1
                print("Empréstimo renovado! Nova data de devolução: " + self.getDataPrevista().strftime("%d/%m/%Y"))
                return True

    def __str__(self):
        texto = "Empréstimo " + self.__codigo + " - Cliente: " + self.__cliente.getNome() + "\n"
        texto += "  Livros:\n"
        for livro in self.__livros:
            texto += "    " + str(livro) + "\n"
        texto += "  Data do empréstimo: " + self.__dataEmprestimo.strftime("%d/%m/%Y") + "\n"
        texto += "  Devolução prevista: " + self.getDataPrevista().strftime("%d/%m/%Y") + "\n"
        texto += "  Renovações: " + str(self.__renovacoes) + " de " + str(MAX_RENOVACOES) + "\n"
        if self.estaAtrasado():
            multa = f"{self.calcularMulta():.2f}".replace(".", ",")   # 54.00 -> 54,00
            texto += "  Multa: R$ " + multa + " (" + str(self.getDiasAtraso()) + " dias de atraso)"
        else:
            texto += "  Sem multa (dentro do prazo)"
        return texto