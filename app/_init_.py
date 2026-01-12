from flask import Flask
from config import db, migrate, Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    from app.routes import api
    api.init_app(app)

    return app
