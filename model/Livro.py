class Livro:
    """Representa um livro do acervo."""
    def __init__(self, codigo, titulo, autor):
        self.__codigo = codigo
        self.__titulo = titulo
        self.__autor = autor

    def setCodigo(self, codigo):
        self.__codigo = codigo

    def getCodigo(self):
        return self.__codigo

    def setTitulo(self, titulo):
        self.__titulo = titulo

    def getTitulo(self):
        return self.__titulo

    def setAutor(self, autor):
        self.__autor = autor

    def getAutor(self):
        return self.__autor

    def visualizarLivro(self):
        return f"[{self.__codigo}] {self.__titulo} — {self.__autor}"
