from agenda import db


class Contato(db.Model):
    __tablename__ = "contatos"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    telefone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(120), nullable=False)


def pegar_numeros(texto):
    numeros = ""
    for c in texto:
        if c.isdigit():
            numeros = numeros + c
    return numeros


# deixa no formato (11) 98765-4321
def formatar_telefone(telefone):
    numeros = pegar_numeros(telefone)

    if len(numeros) == 11:
        return "(" + numeros[0:2] + ") " + numeros[2:7] + "-" + numeros[7:]
    elif len(numeros) == 10:
        return "(" + numeros[0:2] + ") " + numeros[2:6] + "-" + numeros[6:]
    else:
        return telefone.strip()


def email_valido(email):
    if email.count("@") != 1:
        return False
    if " " in email:
        return False

    usuario = email.split("@")[0]
    dominio = email.split("@")[1]

    if usuario == "" or "." not in dominio:
        return False
    if dominio.startswith(".") or dominio.endswith("."):
        return False
    return True


def validar(nome, telefone, email):
    erros = {}

    if nome == "":
        erros["nome"] = "Informe o nome completo."

    if len(pegar_numeros(telefone)) != 10 and len(pegar_numeros(telefone)) != 11:
        erros["telefone"] = "Informe um telefone válido, com DDD."

    if not email_valido(email):
        erros["email"] = "Informe um e-mail válido."

    return erros
