import re

from sqlalchemy import func, or_

from agenda.extensions import db

# Contatos que aparecem no Figma (usados só na primeira execução)
CONTATOS_EXEMPLO = [
    ("Ana Martins", "(11) 98765-4321", "ana.martins@exemplo.com"),
    ("Bruno Almeida", "(21) 99876-5432", "bruno.almeida@exemplo.com"),
    ("Camila Rocha", "(31) 98765-1234", "camila.rocha@exemplo.com"),
    ("Diego Santos", "(41) 99654-3210", "diego.santos@exemplo.com"),
    ("Fernanda Lima", "(11) 99432-1098", "fernanda.lima@exemplo.com"),
    ("Gabriel Costa", "(51) 98901-2345", "gabriel.costa@exemplo.com"),
    ("Julia Oliveira", "(61) 99765-4321", "julia.oliveira@exemplo.com"),
    ("Lucas Pereira", "(81) 98876-5432", "lucas.pereira@exemplo.com"),
]


class Contato(db.Model):
    __tablename__ = "contatos"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    telefone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(120), nullable=False)

    # ---------- Consultas ----------

    @staticmethod
    def listar(busca="", ordem="asc"):
        """Lista os contatos, com busca (nome, telefone ou e-mail) e ordem por nome."""
        consulta = db.select(Contato)

        if busca:
            texto = f"%{busca}%"
            consulta = consulta.where(
                or_(
                    Contato.nome.ilike(texto),
                    Contato.telefone.ilike(texto),
                    Contato.email.ilike(texto),
                )
            )

        if ordem == "desc":
            consulta = consulta.order_by(func.lower(Contato.nome).desc())
        else:
            consulta = consulta.order_by(func.lower(Contato.nome).asc())

        return db.session.execute(consulta).scalars().all()

    @staticmethod
    def buscar_por_id(contato_id):
        """Devolve o contato ou erro 404 se não existir."""
        return db.get_or_404(Contato, contato_id)

    # ---------- Alterações ----------

    @staticmethod
    def criar(dados):
        contato = Contato(nome=dados["nome"], telefone=dados["telefone"], email=dados["email"])
        db.session.add(contato)
        db.session.commit()
        return contato

    def atualizar(self, dados):
        self.nome = dados["nome"]
        self.telefone = dados["telefone"]
        self.email = dados["email"]
        db.session.commit()

    def excluir(self):
        db.session.delete(self)
        db.session.commit()

    @staticmethod
    def criar_exemplos_se_vazio():
        """Na primeira vez, cadastra os 8 contatos do Figma."""
        total = db.session.execute(db.select(func.count(Contato.id))).scalar()
        if total == 0:
            for nome, telefone, email in CONTATOS_EXEMPLO:
                db.session.add(Contato(nome=nome, telefone=telefone, email=email))
            db.session.commit()


# ---------- Validação dos dados do formulário ----------


def so_numeros(texto):
    return "".join(letra for letra in texto if letra.isdigit())


def formatar_telefone(telefone):
    """Deixa o telefone no formato (11) 98765-4321. Se for inválido, devolve como veio."""
    numeros = so_numeros(telefone)

    if len(numeros) == 11:
        return f"({numeros[:2]}) {numeros[2:7]}-{numeros[7:]}"
    if len(numeros) == 10:
        return f"({numeros[:2]}) {numeros[2:6]}-{numeros[6:]}"
    return telefone.strip()


def limpar_dados(nome, telefone, email):
    """Tira espaços sobrando e padroniza telefone e e-mail."""
    return {
        "nome": " ".join(nome.split()),
        "telefone": formatar_telefone(telefone),
        "email": email.strip().lower(),
    }


def validar_dados(dados):
    """Devolve um dicionário com as mensagens de erro (vazio se estiver tudo certo)."""
    erros = {}

    if not dados["nome"]:
        erros["nome"] = "Informe o nome completo."

    if len(so_numeros(dados["telefone"])) not in (10, 11):
        erros["telefone"] = "Informe um telefone válido, com DDD."

    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", dados["email"]):
        erros["email"] = "Informe um e-mail válido."

    return erros
