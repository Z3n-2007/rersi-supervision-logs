import json
import sys
from pathlib import Path

CHAMPS_LOG = {"timestamp", "source", "type_evenement", "message"}
CHAMPS_ALERTE = {"titre", "gravite", "source", "timestamp", "statut", "details"}

def verifier(chemin_fichier):
    fichier = Path(chemin_fichier)
    if not fichier.exists():
        print(f"ERREUR : fichier introuvable -> {chemin_fichier}")
        return

    try:
        donnees = json.loads(fichier.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"ERREUR JSON dans {chemin_fichier} : {e}")
        return

    if not isinstance(donnees, list) or len(donnees) == 0:
        print(f"ATTENTION : {chemin_fichier} n'est pas une liste non vide.")
        return

    premier = donnees[0]
    if not isinstance(premier, dict):
        print(f"ERREUR : chaque element doit etre un objet JSON.")
        return

    cles = set(premier.keys())
    if CHAMPS_LOG.issubset(cles):
        print(f"OK (LOG) : {len(donnees)} entree(s) validee(s) dans {chemin_fichier}")
    elif CHAMPS_ALERTE.issubset(cles):
        print(f"OK (ALERTE) : {len(donnees)} alerte(s) validee(s) dans {chemin_fichier}")
    else:
        print(f"CHAMPS INCOMPLETS dans {chemin_fichier} : {sorted(cles)}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage : python verifier_json.py chemin/vers/fichier.json")
    else:
        verifier(sys.argv[1])