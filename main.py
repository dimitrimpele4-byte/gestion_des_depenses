
FICHIER = "donnees.json"
def sauvegarder_depenses(depenses, fichier=FICHIER):
    """Enregistre les dépenses sans toucher au profil."""
    donnees = lire_donnees(fichier)
    donnees["depenses"] = depenses
    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)








