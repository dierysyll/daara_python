from datetime import datetime
from app.extension import db


class BaseModel(db.Model):
    """Classe abstraite : donne cree_le/maj_le à toutes les entités.
    __abstract__ = True => aucune table n'est créée pour BaseModel elle-même."""
    __abstract__ = True

    cree_le = db.Column(db.DateTime, default=datetime.utcnow)
    maj_le = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
