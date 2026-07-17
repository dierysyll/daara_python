from app.extension import db
from app.models.base import BaseModel


class Talibe(BaseModel):
    __tablename__ = "talibes"

    matricule = db.Column(db.String(50), primary_key=True)
    prenom = db.Column(db.String(100), nullable=False)
    nom = db.Column(db.String(100), nullable=False)
    date_naissance = db.Column(db.Date)
    nom_tuteur = db.Column(db.String(200))
    telephone_tuteur = db.Column(db.String(20))
    classe_code = db.Column(
        db.String(50), db.ForeignKey("classes.code"), nullable=False
    )

    # Supprimer un talibé supprime automatiquement ses progressions (cascade)
    progressions = db.relationship(
        "Progression", backref="talibe", lazy=True, cascade="all, delete-orphan"
    )
