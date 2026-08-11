
from flask import Flask

from app.extensions import db
from app.extensions import migrate
from app.extensions import login_manager


def create_app():

    app = Flask(__name__)

    app.config.from_object("config.Config")

    # Extensões
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # Importa os modelos
    from app.models import (
        Usuario,
        Cliente,
        Personagem,
        Evento,
        Financeiro
    )

    @login_manager.user_loader
    def load_user(user_id):
        return Usuario.query.get(int(user_id))

    login_manager.login_view = "auth.login"

    # Rotas
    from app.routes.auth import auth_bp
    from app.routes.dashboard import dashboard_bp
    from app.routes.clientes import clientes_bp
    from app.routes.personagens import personagens_bp
    from app.routes.eventos import eventos_bp
    from app.routes.financeiro import financeiro_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(clientes_bp)
    app.register_blueprint(personagens_bp)
    app.register_blueprint(eventos_bp)
    app.register_blueprint(financeiro_bp)

    return app

