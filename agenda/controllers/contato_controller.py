from flask import Blueprint, redirect, render_template, request, url_for

from agenda.models.contato import Contato, limpar_dados, validar_dados

bp = Blueprint("contatos", __name__)


def ler_formulario():
    """Lê os campos enviados pelo formulário e já limpa os dados."""
    return limpar_dados(
        request.form.get("nome", ""),
        request.form.get("telefone", ""),
        request.form.get("email", ""),
    )


# ---------- Tela 1: lista de contatos ----------


@bp.route("/")
def lista():
    busca = request.args.get("q", "").strip()
    ordem = "desc" if request.args.get("ordem") == "desc" else "asc"

    contatos = Contato.listar(busca, ordem)
    proxima_ordem = "asc" if ordem == "desc" else "desc"

    return render_template(
        "contatos/lista.html",
        contatos=contatos,
        busca=busca,
        ordem=ordem,
        proxima_ordem=proxima_ordem,
    )


# ---------- Tela 2: novo contato ----------


@bp.route("/contatos/novo", methods=["GET", "POST"])
def novo():
    valores = {"nome": "", "telefone": "", "email": ""}
    erros = {}

    if request.method == "POST":
        valores = ler_formulario()
        erros = validar_dados(valores)

        if not erros:
            Contato.criar(valores)
            return redirect(url_for("contatos.lista"))

    return render_template("contatos/formulario.html", editando=False, valores=valores, erros=erros)


# ---------- Tela 3: editar contato ----------


@bp.route("/contatos/<int:contato_id>/editar", methods=["GET", "POST"])
def editar(contato_id):
    contato = Contato.buscar_por_id(contato_id)
    valores = {"nome": contato.nome, "telefone": contato.telefone, "email": contato.email}
    erros = {}

    if request.method == "POST":
        valores = ler_formulario()
        erros = validar_dados(valores)

        if not erros:
            contato.atualizar(valores)
            return redirect(url_for("contatos.lista"))

    return render_template(
        "contatos/formulario.html", editando=True, contato=contato, valores=valores, erros=erros
    )


# ---------- Tela 4: excluir contato ----------


@bp.route("/contatos/<int:contato_id>/excluir", methods=["GET", "POST"])
def excluir(contato_id):
    contato = Contato.buscar_por_id(contato_id)

    if request.method == "POST":
        contato.excluir()
        return redirect(url_for("contatos.lista"))

    return render_template("contatos/excluir.html", contato=contato)
