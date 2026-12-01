import pytest

from agenda import create_app
from agenda.extensions import db
from agenda.models.contato import Contato


class ConfigTeste:
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"


@pytest.fixture
def app():
    app = create_app(ConfigTeste)
    yield app


@pytest.fixture
def client(app):
    return app.test_client()


def pegar_id(app, nome):
    with app.app_context():
        return db.session.execute(db.select(Contato).filter_by(nome=nome)).scalar_one().id


def dados_validos(**mudancas):
    dados = {"nome": "Maria Souza", "telefone": "(71) 98888-7777", "email": "maria@exemplo.com"}
    dados.update(mudancas)
    return dados


# ---------- Tela 1: lista ----------


def test_lista_mostra_os_8_contatos_do_figma(client):
    html = client.get("/").get_data(as_text=True)

    assert "8 contatos" in html
    assert "Nome (A–Z)" in html
    assert "Dados de exemplo" in html
    for nome in ["Ana Martins", "Bruno Almeida", "Camila Rocha", "Diego Santos",
                 "Fernanda Lima", "Gabriel Costa", "Julia Oliveira", "Lucas Pereira"]:
        assert nome in html


def test_lista_vem_em_ordem_alfabetica(client):
    html = client.get("/").get_data(as_text=True)
    assert html.index("Ana Martins") < html.index("Bruno Almeida") < html.index("Lucas Pereira")


def test_botao_ordem_inverte_a_lista(client):
    html = client.get("/?ordem=desc").get_data(as_text=True)

    assert "Nome (Z–A)" in html
    assert html.index("Lucas Pereira") < html.index("Ana Martins")


def test_botao_novo_aponta_para_a_tela_de_cadastro(client):
    html = client.get("/").get_data(as_text=True)
    assert 'href="/contatos/novo"' in html


def test_busca_por_nome(client):
    html = client.get("/?q=bruno").get_data(as_text=True)

    assert "1 contato<" in html
    assert "Bruno Almeida" in html
    assert "Ana Martins" not in html


def test_busca_por_telefone_e_email(client):
    assert "Camila Rocha" in client.get("/?q=98765-1234").get_data(as_text=True)
    assert "Diego Santos" in client.get("/?q=diego.santos@").get_data(as_text=True)


def test_busca_sem_resultado(client):
    html = client.get("/?q=zzzz").get_data(as_text=True)

    assert "0 contatos" in html
    assert "Nenhum contato encontrado." in html


def test_cada_contato_leva_para_a_tela_de_edicao(client, app):
    html = client.get("/").get_data(as_text=True)
    ana = pegar_id(app, "Ana Martins")
    assert f'href="/contatos/{ana}/editar"' in html


# ---------- Tela 2: novo contato ----------


def test_tela_novo_contato(client):
    html = client.get("/contatos/novo").get_data(as_text=True)

    assert "Novo contato" in html
    assert "Adicione alguém à sua rede de contatos." in html
    assert "Cadastrar contato" in html
    assert "Cancelar" in html
    assert "Inclua o DDD." in html


def test_cadastrar_contato_valido(client, app):
    resposta = client.post("/contatos/novo", data=dados_validos())

    assert resposta.status_code == 302
    assert resposta.headers["Location"] == "/"
    html = client.get("/").get_data(as_text=True)
    assert "9 contatos" in html
    assert "Maria Souza" in html


def test_cadastro_formata_telefone_e_email(client, app):
    client.post("/contatos/novo", data=dados_validos(telefone="71988887777", email="  MARIA@Exemplo.com "))

    with app.app_context():
        contato = db.session.execute(db.select(Contato).filter_by(nome="Maria Souza")).scalar_one()
        assert contato.telefone == "(71) 98888-7777"
        assert contato.email == "maria@exemplo.com"


def test_cadastro_com_campos_vazios_mostra_erros(client, app):
    resposta = client.post("/contatos/novo", data={"nome": "", "telefone": "", "email": ""})
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "Informe o nome completo." in html
    assert "Informe um telefone válido, com DDD." in html
    assert "Informe um e-mail válido." in html
    with app.app_context():
        assert db.session.execute(db.select(db.func.count(Contato.id))).scalar() == 8


def test_cadastro_com_telefone_e_email_invalidos(client):
    html = client.post("/contatos/novo", data=dados_validos(telefone="123", email="sem-arroba")).get_data(as_text=True)

    assert "Informe um telefone válido, com DDD." in html
    assert "Informe um e-mail válido." in html
    # o que a pessoa digitou continua nos campos
    assert 'value="Maria Souza"' in html


# ---------- Tela 3: editar contato ----------


def test_tela_editar_vem_preenchida(client, app):
    ana = pegar_id(app, "Ana Martins")
    html = client.get(f"/contatos/{ana}/editar").get_data(as_text=True)

    assert "Editar contato" in html
    assert "Atualize as informações deste contato." in html
    assert 'value="Ana Martins"' in html
    assert 'value="(11) 98765-4321"' in html
    assert 'value="ana.martins@exemplo.com"' in html
    assert "Salvar alterações" in html
    assert f'href="/contatos/{ana}/excluir"' in html


def test_salvar_alteracoes(client, app):
    ana = pegar_id(app, "Ana Martins")
    resposta = client.post(f"/contatos/{ana}/editar", data=dados_validos(nome="Ana Paula Martins"))

    assert resposta.status_code == 302
    html = client.get("/").get_data(as_text=True)
    assert "Ana Paula Martins" in html
    assert "8 contatos" in html


def test_editar_com_dado_invalido_nao_salva(client, app):
    ana = pegar_id(app, "Ana Martins")
    html = client.post(f"/contatos/{ana}/editar", data=dados_validos(nome="  ")).get_data(as_text=True)

    assert "Informe o nome completo." in html
    with app.app_context():
        assert db.session.get(Contato, ana).nome == "Ana Martins"


def test_editar_contato_inexistente_da_404(client):
    assert client.get("/contatos/999/editar").status_code == 404


# ---------- Tela 4: excluir contato ----------


def test_tela_excluir(client, app):
    ana = pegar_id(app, "Ana Martins")
    html = client.get(f"/contatos/{ana}/excluir").get_data(as_text=True)

    assert "Excluir Ana Martins?" in html
    assert "Este contato será removido da sua agenda." in html
    assert "Essa ação não poderá ser desfeita." in html
    assert "Fechar" in html
    assert "Cancelar" in html
    assert "(11) 98765-4321" in html
    assert "ana.martins@exemplo.com" in html
    # Fechar e Cancelar voltam para a edição
    assert html.count(f'href="/contatos/{ana}/editar"') == 2


def test_confirmar_exclusao(client, app):
    ana = pegar_id(app, "Ana Martins")
    resposta = client.post(f"/contatos/{ana}/excluir")

    assert resposta.status_code == 302
    html = client.get("/").get_data(as_text=True)
    assert "7 contatos" in html
    assert "Ana Martins" not in html


def test_excluir_nao_acontece_so_de_abrir_a_tela(client, app):
    ana = pegar_id(app, "Ana Martins")
    client.get(f"/contatos/{ana}/excluir")

    assert "8 contatos" in client.get("/").get_data(as_text=True)


def test_excluir_contato_inexistente_da_404(client):
    assert client.post("/contatos/999/excluir").status_code == 404
