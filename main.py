
FICHIER = "donnees.json"

def charger_utilisateur(fichier=FICHIER):
    donnees = lire_donnees(fichier)
    if not isinstance(donnees, dict):
        return {}
    utilisateur = donnees.get("utilisateur", {})
    return utilisateur if isinstance(utilisateur, dict) else {}







