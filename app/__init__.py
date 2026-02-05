# app/__init__.py
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

# Inicializamos la extensión de base de datos
db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    # Contexto de la aplicación
    with app.app_context():
        # Importamos los modelos para que SQLAlchemy sepa que existen
        from . import models

        # CREA LAS TABLAS AUTOMÁTICAMENTE SI NO EXISTEN
        db.create_all()

        from . import routes
        app.register_blueprint(routes.bp)

        return app