from flask import Flask
from .config import Config
from .db import db
from .routes import notes_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    # регистрируем blueprint
    app.register_blueprint(notes_bp)

    return app

