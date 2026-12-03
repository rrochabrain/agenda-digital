from flask import Flask
from flask_sqlalchemy import SQLAlchemy

from config import Config

db = SQLAlchemy()


def create_app():
    app = Flask(__name__, template_folder="views", static_folder="../public/static", static_url_path="/static")
    app.config.from_object(Config)

    db.init_app(app)

    # importa aqui dentro pra nao dar import circular
    from agenda.controllers.contato_controller import bp
    app.register_blueprint(bp)

    # cria as tabelas se ainda nao existirem
    with app.app_context():
        db.create_all()

    return app
