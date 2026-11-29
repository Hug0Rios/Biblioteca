from abc import ABC, abstractmethod
class Usuario(ABC):
    """Classe abstrata: base para Cliente e Bibliotecario"""
    def __init__(self, codigo, nome, tipo, login, senha):
        self.__codigo = codigo
        self.__nome = nome
        self.__tipo = tipo
        self.__login = login
        self.__senha = senha

    def setCodigo(self, codigo):
        self.__codigo = codigo

    def getCodigo(self):
        return self.__codigo

    def setNome(self, nome):
        self.__nome = nome

    def getNome(self):
        return self.__nome

    def setTipo(self, tipo):
        self.__tipo = tipo

    def getTipo(self):
        return self.__tipo

    def setLogin(self, login):
        self.__login = login

    def getLogin(self):
        return self.__login

    def setSenha(self, senha):
        self.__senha = senha

    def getSenha(self):
        return self.__senha

    # Metodo abstrato: cada tipo de usuario monta o seu proprio menu (polimorfismo)
    @abstractmethod
    def exibirMenu(self, biblioteca):
        pass



