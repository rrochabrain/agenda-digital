import os


def pegar_url_do_banco():
    """Devolve a URL do banco de dados.

    - Se existir a variável DATABASE_URL (ex.: Postgres na Vercel), usa ela.
    - Senão, usa um arquivo SQLite local (agenda.db).
    """
    url = os.environ.get("DATABASE_URL")

    if url:
        # O SQLAlchemy precisa do nome do driver na URL (psycopg)
        if url.startswith("postgres://"):
            url = url.replace("postgres://", "postgresql+psycopg://", 1)
        elif url.startswith("postgresql://"):
            url = url.replace("postgresql://", "postgresql+psycopg://", 1)
        return url

    # Na Vercel só dá para escrever na pasta /tmp
    if os.environ.get("VERCEL"):
        return "sqlite:////tmp/agenda.db"

    return "sqlite:///agenda.db"


class Config:
    SQLALCHEMY_DATABASE_URI = pegar_url_do_banco()
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}
