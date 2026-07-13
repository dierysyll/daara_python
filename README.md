# Gestion d'une Daara

Application web de gestion d'une école coranique (daara) : maîtres, classes, talibés et suivi des progressions dans la mémorisation du Coran.

**Projet d'examen — ISI, Licence 2 Génie Logiciel**

## Technologies

| Composant | Technologie |
|---|---|
| Langage | Python 3.11+ |
| Framework web | Flask (Blueprints, app factory) |
| ORM | Flask-SQLAlchemy |
| Migrations | Flask-Migrate (Alembic) |
| Formulaires | Flask-WTF / WTForms |
| Templates | Jinja2 |
| Base de données | PostgreSQL |
| Architecture | MVC |

## Fonctionnalités

Pour chacune des 4 entités (Maître, Classe, Talibé, Progression) :
- Lister avec recherche / filtre
- Ajouter avec validation des champs
- Modifier (clé en lecture seule)
- Supprimer avec confirmation et respect des contraintes de relation
- Exporter la liste affichée au format CSV

Règles métier principales :
- Un maître ne peut pas être supprimé s'il encadre au moins une classe
- Une classe ne peut pas être supprimée si elle contient au moins un talibé
- Supprimer un talibé supprime automatiquement ses progressions (cascade)
- Une progression exige une sourate non vide et un nombre de versets positif

## Installation

### Prérequis
- Python 3.11 ou supérieur
- PostgreSQL

### 1. Créer la base de données

```sql
CREATE DATABASE daara;
```

### 2. Environnement virtuel et dépendances

```bash
python -m venv venv
# Windows :
venv\Scripts\activate
# Linux / macOS :
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Configuration

Dans `config.py`, adapter l'URL de connexion PostgreSQL (utilisateur et mot de passe) :

```python
SQLALCHEMY_DATABASE_URI = "postgresql+psycopg2://postgres:motdepasse@localhost:5432/daara"
```

L'URL peut aussi être fournie via la variable d'environnement `DEV_DATABASE_URL`.

### 4. Initialiser la base

```bash
flask db init
flask db migrate -m "init"
flask db upgrade
```

### 5. Lancer l'application

```bash
flask run
```

L'application est accessible sur http://127.0.0.1:5000

## Structure du projet

```
daara/
├── run.py               # Point d'entrée
├── config.py            # Configurations (dev / production)
├── requirements.txt
└── app/
    ├── __init__.py      # App factory (create_app)
    ├── extension.py     # db, migrate, csrf
    ├── models/          # Entités SQLAlchemy
    ├── forms/           # Formulaires WTForms
    ├── views/           # Blueprints (contrôleurs)
    ├── exceptions/      # Hiérarchie d'exceptions métier
    ├── utils/           # Export CSV
    └── templates/       # Templates Jinja2
```
