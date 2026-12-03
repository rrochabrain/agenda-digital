# Agenda Digital - nexo

Trabalho da A3. Agenda de contatos feita em Flask com SQLAlchemy, usando o padrão MVC.

## Funcionalidades

- Listar contatos
- Buscar contato por nome, telefone ou e-mail
- Ordenar de A-Z ou Z-A
- Cadastrar contato
- Editar contato
- Excluir contato

## Pastas

- `agenda/models` - model do contato
- `agenda/controllers` - rotas
- `agenda/views` - telas em HTML
- `public/static` - CSS e JS

## Como rodar

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
flask --app index run --debug
```

Depois abrir http://127.0.0.1:5000

O banco é SQLite e é criado sozinho. Na Vercel dá pra usar Postgres colocando a variável `DATABASE_URL`.
