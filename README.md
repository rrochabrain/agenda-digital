# nexo · Agenda digital

Agenda de contatos feita a partir do design do Figma **agenda-digital001**.
Aplicação web *mobile first* (também funciona em telas maiores) com Flask, SQLAlchemy, HTML e CSS, seguindo o padrão MVC.

## O que dá para fazer

- Ver a lista de contatos, buscar por nome, telefone ou e-mail e inverter a ordem (A–Z / Z–A)
- Cadastrar um novo contato
- Editar um contato
- Excluir um contato (com tela de confirmação)

## Estrutura (MVC)

```
agenda/
  models/contato.py                  # Model: tabela, consultas e validação
  controllers/contato_controller.py  # Controller: rotas e regras de cada tela
  views/                             # View: templates HTML (Jinja)
public/static/                       # CSS e JavaScript
config.py                            # configuração do banco
index.py                             # ponto de entrada da aplicação
tests/                               # testes automatizados
```

## Como rodar

```bash
python -m venv .venv
.venv\Scripts\activate        # no Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
flask --app index run --debug
```

Abra http://127.0.0.1:5000. Na primeira execução o banco (SQLite) é criado com os 8 contatos do Figma.

## Testes

```bash
pip install pytest
pytest
```

## Banco de dados

- Local: SQLite (`instance/agenda.db`), criado automaticamente.
- Em produção: defina a variável de ambiente `DATABASE_URL` com a URL de um banco Postgres.

## Deploy

O projeto está pronto para a Vercel (detecta o Flask pelo `index.py`).
