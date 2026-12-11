"""Persistance des données au format JSON."""
import json
import os

FICHIER = "donnees.json"


def lire_donnees(fichier=FICHIER):
    """Lit le fichier JSON. Retourne {} s'il est absent ou illisible."""
    try:
        with open(fichier, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    except (json.JSONDecodeError, UnicodeDecodeError):
        # on met le fichier abîmé de côté pour ne pas l'écraser
        os.replace(fichier, fichier + ".bak")
        print(f"Fichier illisible, copié dans {fichier}.bak")
        return {}


def sauvegarder_utilisateur(utilisateur, fichier=FICHIER):
    """Enregistre le profil sans toucher aux dépenses."""
    donnees = lire_donnees(fichier)
    donnees["utilisateur"] = utilisateur
    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)


def charger_utilisateur(fichier=FICHIER):
    return lire_donnees(fichier).get("utilisateur", {})


def sauvegarder_depenses(depenses, fichier=FICHIER):
    """Enregistre les dépenses sans toucher au profil."""
    donnees = lire_donnees(fichier)
    donnees["depenses"] = depenses
    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)


def charger_depenses(fichier=FICHIER):
    return lire_donnees(fichier).get("depenses", [])
