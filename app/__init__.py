from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics
from .db import db
from .config import Config
from .routes import bp

def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    with app.app_context():
        db.create_all()

    PrometheusMetrics(app, path="/metrics")

    @app.get("/healthz")
    def healthz():
        return {"status": "ok"}, 200

    # регистрируем blueprint
    app.register_blueprint(bp)

    return app

