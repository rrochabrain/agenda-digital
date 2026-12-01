from flask import Flask

from agenda.extensions import db
from config import Config


def create_app(config=Config):
    # Os templates ficam em agenda/views e o CSS/JS em public/static
    app = Flask(
        __name__,
        template_folder="views",
        static_folder="../public/static",
        static_url_path="/static",
    )
    app.config.from_object(config)

    db.init_app(app)

    # Importa depois do db para evitar import circular
    from agenda.controllers.contato_controller import bp as contatos_bp
    from agenda.models.contato import Contato

    app.register_blueprint(contatos_bp)

    # Cria a tabela e coloca os contatos de exemplo na primeira vez
    with app.app_context():
        db.create_all()
        Contato.criar_exemplos_se_vazio()

    return app
