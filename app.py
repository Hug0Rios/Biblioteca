import io
import os
from contextlib import redirect_stdout
from datetime import datetime
from functools import wraps

from flask import Flask, render_template, request, redirect, url_for, session, flash

from model.Biblioteca import Biblioteca

# Os arquivos .txt são abertos com caminho relativo: garante que o app
# funcione mesmo se for iniciado de outra pasta.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__)
app.secret_key = "armazen-troque-esta-chave"

# Mesma carga de dados que o main.py faz no terminal
biblioteca = Biblioteca()
biblioteca.carregarUsuarios()
biblioteca.carregarLivros()
biblioteca.carregarEmprestimos()


def usuario_logado():
    codigo = session.get("codigo")
    if codigo is None:
        return None
    for usuario in biblioteca.getUsuarios():
        if usuario.getCodigo() == codigo:
            return usuario
    return None


def login_obrigatorio(funcao):
    @wraps(funcao)
    def envolta(*args, **kwargs):
        if usuario_logado() is None:
            return redirect(url_for("login"))
        return funcao(*args, **kwargs)
    return envolta


@app.context_processor
def injetar_usuario():
    # hoje vai pros templates calcularem quantos dias faltam
    return {"usuario": usuario_logado(), "hoje": datetime.now()}


@app.route("/", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = biblioteca.autenticar(request.form.get("login", ""),
                                        request.form.get("senha", ""))
        if usuario is None:
            flash("Acesso negado! Login ou senha inválidos.", "erro")
        else:
            session["codigo"] = usuario.getCodigo()
            return redirect(url_for("livros"))
    return render_template("login.html")


@app.route("/sair")
def sair():
    session.clear()
    return redirect(url_for("login"))


@app.route("/livros")
@login_obrigatorio
def livros():
    # guarda em qual emprestimo cada livro esta (usado na estante)
    emprestimo_do_livro = {}
    for emprestimo in biblioteca.getEmprestimos():
        for livro in emprestimo.getLivros():
            emprestimo_do_livro[livro.getCodigo()] = emprestimo
    livros_az = sorted(biblioteca.getLivros(), key=lambda livro: livro.getTitulo().lower())
    return render_template("livros.html", livros=livros_az,
                           emprestimo_do_livro=emprestimo_do_livro)


@app.route("/emprestimos")
@login_obrigatorio
def emprestimos():
    usuario = usuario_logado()
    if usuario.getTipo() == "Cliente":
        lista = [e for e in biblioteca.getEmprestimos()
                 if e.getCliente().getCodigo() == usuario.getCodigo()]
        titulo = "Meus empréstimos"
    else:
        lista = biblioteca.getEmprestimos()
        titulo = "Empréstimos de todos os clientes"
    return render_template("emprestimos.html", emprestimos=lista, titulo=titulo)


@app.route("/emprestimos/<codigo>/renovar", methods=["POST"])
@login_obrigatorio
def renovar(codigo):
    usuario = usuario_logado()
    if usuario.getTipo() != "Cliente":
        flash("Apenas clientes podem renovar empréstimos.", "erro")
        return redirect(url_for("emprestimos"))

    # As regras de renovação ficam na classe Emprestimo, que responde com print().
    # Aqui capturamos essa mensagem e mostramos na tela como aviso.
    saida = io.StringIO()
    with redirect_stdout(saida):
        biblioteca.renovarEmprestimo(usuario, codigo)
    mensagem = saida.getvalue().strip()
    sucesso = mensagem.startswith("Empréstimo renovado")
    flash(mensagem, "ok" if sucesso else "erro")
    return redirect(url_for("emprestimos"))


@app.route("/sobre")
@login_obrigatorio
def sobre():
    equipe = [
        ("Arthur Vieira Rebelo", "Desenvolvedor"),
        ("Mateus Coelho Miranda", "Analista de Sistemas"),
        ("Felipe Alves de Paula", "Testador"),
        ("Hugo de Carvalho Rios", "Desenvolvedor"),
    ]
    return render_template("sobre.html", equipe=equipe)


if __name__ == "__main__":
    app.run(debug=True)
