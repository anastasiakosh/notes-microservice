import os

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///local.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    FLASK_RUN_PORT = int(os.getenv("FLASK_RUN_PORT", 5000))

    PROMETHEUS_METRICS_EXPORTER_PATH = "/metrics"
