import csv
import io
from flask import make_response


def exporter_csv(nom_fichier: str, entetes: list, lignes: list):
    """Construit une réponse HTTP téléchargeable au format CSV.

    entetes : liste des noms de colonnes (ligne d'en-tête)
    lignes  : liste de listes, une sous-liste par enregistrement
    """
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(entetes)
    for ligne in lignes:
        writer.writerow(ligne)

    response = make_response(output.getvalue())
    response.headers["Content-Disposition"] = f"attachment; filename={nom_fichier}"
    response.headers["Content-Type"] = "text/csv; charset=utf-8"
    return response
