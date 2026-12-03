from flask import Blueprint, redirect, render_template, request

from agenda import db
from agenda.models.contato import Contato, formatar_telefone, validar

bp = Blueprint("contatos", __name__)


@bp.route("/")
def lista():
    busca = request.args.get("q", "").strip()
    ordem = request.args.get("ordem", "asc")

    contatos = Contato.query

    # busca pelo nome, telefone ou email
    if busca != "":
        contatos = contatos.filter(
            Contato.nome.ilike("%" + busca + "%")
            | Contato.telefone.ilike("%" + busca + "%")
            | Contato.email.ilike("%" + busca + "%")
        )

    if ordem == "desc":
        contatos = contatos.order_by(db.func.lower(Contato.nome).desc()).all()
        proxima_ordem = "asc"
    else:
        ordem = "asc"
        contatos = contatos.order_by(db.func.lower(Contato.nome)).all()
        proxima_ordem = "desc"

    return render_template("contatos/lista.html", contatos=contatos, busca=busca, ordem=ordem, proxima_ordem=proxima_ordem)


@bp.route("/contatos/novo", methods=["GET", "POST"])
def novo():
    if request.method == "GET":
        valores = {"nome": "", "telefone": "", "email": ""}
        return render_template("contatos/formulario.html", editando=False, valores=valores, erros={})

    # tira os espacos a mais do nome
    nome = " ".join(request.form["nome"].split())
    telefone = formatar_telefone(request.form["telefone"])
    email = request.form["email"].strip().lower()

    erros = validar(nome, telefone, email)

    if len(erros) > 0:
        valores = {"nome": nome, "telefone": telefone, "email": email}
        return render_template("contatos/formulario.html", editando=False, valores=valores, erros=erros)

    contato = Contato(nome=nome, telefone=telefone, email=email)
    db.session.add(contato)
    db.session.commit()

    return redirect("/")


@bp.route("/contatos/<int:id>/editar", methods=["GET", "POST"])
def editar(id):
    contato = Contato.query.get_or_404(id)

    if request.method == "GET":
        valores = {"nome": contato.nome, "telefone": contato.telefone, "email": contato.email}
        return render_template("contatos/formulario.html", editando=True, contato=contato, valores=valores, erros={})

    nome = " ".join(request.form["nome"].split())
    telefone = formatar_telefone(request.form["telefone"])
    email = request.form["email"].strip().lower()

    erros = validar(nome, telefone, email)

    if len(erros) > 0:
        valores = {"nome": nome, "telefone": telefone, "email": email}
        return render_template("contatos/formulario.html", editando=True, contato=contato, valores=valores, erros=erros)

    contato.nome = nome
    contato.telefone = telefone
    contato.email = email
    db.session.commit()

    return redirect("/")


@bp.route("/contatos/<int:id>/excluir", methods=["GET", "POST"])
def excluir(id):
    contato = Contato.query.get_or_404(id)

    if request.method == "POST":
        db.session.delete(contato)
        db.session.commit()
        return redirect("/")

    return render_template("contatos/excluir.html", contato=contato)
