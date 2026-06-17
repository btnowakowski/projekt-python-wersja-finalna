"""Fabryka aplikacji Flask (Application Factory pattern)."""

from flask import Flask

from .config import Config
from .extensions import db, login_manager, migrate
from .repositories.user_repository import UserRepository
from .views.main import main_bp
from .views.auth import auth_bp
from .api.report_api import api_bp
from .errors import register_error_handlers
from .filters import register_filters
from .cli import register_cli


def create_app(config_class=Config) -> Flask:
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Rozszerzenia
    db.init_app(app)
    login_manager.init_app(app)
    # Importujemy modele tu, by Alembic je wykrył
    from . import models  # noqa: F401
    migrate.init_app(app, db)

    @login_manager.user_loader
    def load_user(user_id):
        return UserRepository.get_by_id(user_id)

    # Blueprinty
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(api_bp)

    # Error handlery, filtry Jinja, polecenia CLI
    register_error_handlers(app)
    register_filters(app)
    register_cli(app)

    # Inicjalizacja bazy (gdy nie używamy migracji)
    with app.app_context():
        db.create_all()

    return app
