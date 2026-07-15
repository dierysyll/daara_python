class DaaraException(RuntimeError):
    """Exception de base pour toute l'application."""
    pass


# --- Maître ---
class MaitreIntrouvableException(DaaraException):
    def __init__(self, matricule):
        super().__init__(f"Aucun maître pour le matricule : {matricule}")


class MaitreDejaExistantException(DaaraException):
    def __init__(self, matricule):
        super().__init__(f"Le matricule maître {matricule} existe déjà")


# --- Classe ---
class ClasseIntrouvableException(DaaraException):
    def __init__(self, code):
        super().__init__(f"Aucune classe pour le code : {code}")


class ClasseDejaExistanteException(DaaraException):
    def __init__(self, code):
        super().__init__(f"Le code classe {code} existe déjà")


# --- Talibé ---
class TalibeIntrouvableException(DaaraException):
    def __init__(self, matricule):
        super().__init__(f"Aucun talibé pour le matricule : {matricule}")


class TalibeDejaExistantException(DaaraException):
    def __init__(self, matricule):
        super().__init__(f"Le matricule talibé {matricule} existe déjà")


# --- Progression ---
class ProgressionIntrouvableException(DaaraException):
    def __init__(self, id_):
        super().__init__(f"Aucune progression pour l'id : {id_}")


class ProgressionInvalideException(DaaraException):
    def __init__(self, message="Progression invalide : sourate vide ou nombre de versets négatif"):
        super().__init__(message)


# --- Suppression protégée (relation existante) ---
class SuppressionImpossibleException(DaaraException):
    def __init__(self, message="Suppression impossible : des éléments liés existent"):
        super().__init__(message)
