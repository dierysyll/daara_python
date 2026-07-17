from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_wtf import CSRFProtect

# Ces objets sont créés ici "vides" et connectés à l'app dans create_app()
db = SQLAlchemy()
migrate = Migrate()
csrf = CSRFProtect()
