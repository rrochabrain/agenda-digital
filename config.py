import os

url_banco = os.environ.get("DATABASE_URL")

# na vercel usa o postgres, no pc usa sqlite
if url_banco:
    url_banco = url_banco.replace("postgres://", "postgresql+psycopg://", 1)
    url_banco = url_banco.replace("postgresql://", "postgresql+psycopg://", 1)
elif os.environ.get("VERCEL"):
    url_banco = "sqlite:////tmp/agenda.db"
else:
    url_banco = "sqlite:///agenda.db"


class Config:
    SQLALCHEMY_DATABASE_URI = url_banco
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}
