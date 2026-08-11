import os

BASE_DIR = os.path.abspath(
    os.path.dirname(__file__)
)


def _resolve_database_uri():
    db_url = os.environ.get("DATABASE_URL")

    if db_url:
        # Render (e outros) às vezes fornecem postgres:// em vez de postgresql://
        if db_url.startswith("postgres://"):
            db_url = db_url.replace("postgres://", "postgresql://", 1)
        return db_url

    # Fallback local (SQLite) - garante que a pasta instance/ existe
    instance_dir = os.path.join(BASE_DIR, "instance")
    os.makedirs(instance_dir, exist_ok=True)
    return "sqlite:///" + os.path.join(instance_dir, "ledpartner.db")


class Config:

    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "ledpartner-dev-secret-key"
    )

    SQLALCHEMY_DATABASE_URI = _resolve_database_uri()

    SQLALCHEMY_TRACK_MODIFICATIONS = False
