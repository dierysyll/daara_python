import os

# Clé secrète nécessaire pour les formulaires (protection CSRF)
SECRET_KEY = os.getenv("SECRET_KEY", "change-moi-en-production")


class BaseConfig:
    SECRET_KEY = SECRET_KEY
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class DevelopmentConfig(BaseConfig):
    DEBUG = True
    # Remplace "postgres:motdepasse" par ton propre utilisateur/mot de passe PostgreSQL
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DEV_DATABASE_URL",
        "postgresql+psycopg2://postgres:passer@localhost:5432/daara",
    )


class ProductionConfig(BaseConfig):
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "")


# Dictionnaire utilisé par create_app() pour choisir la configuration
config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
}
