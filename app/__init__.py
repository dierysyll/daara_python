from flask import Flask
from config import config
from app.extension import db, migrate, csrf


def create_app(config_name="development"):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Connexion des extensions à l'application
    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    # Import des modèles pour que Flask-Migrate les connaisse
    from app.models import maitre  # noqa: F401
    # L'import du modèle classe sera ajouté avec l'entité Classe
    # Les imports talibe et progression seront ajoutés avec ces entités

    # Enregistrement des Blueprints (contrôleurs)
    from app.views.main import bp_main
    from app.views.maitre import bp_maitres

    app.register_blueprint(bp_main)
    app.register_blueprint(bp_maitres)

    # Le blueprint Classe sera enregistré ici
    # from app.views.classe import bp_classes
    # app.register_blueprint(bp_classes)

    # Les blueprints Talibé et Progression seront enregistrés ici
    # from app.views.talibe import bp_talibes
    # from app.views.progression import bp_progressions
    # app.register_blueprint(bp_talibes)
    # app.register_blueprint(bp_progressions)

    return app
