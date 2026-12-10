
from datetime import datetime
def saisir_montant(message="Montant : "):
    """Demande un montant positif (accepte la virgule)."""
    while True:
        try:
            montant = float(input(message).strip().replace(",", "."))
            if 0 < montant < float("inf"):
                return round(montant, 2)
        except ValueError:
            pass
        print("Montant invalide.")


def saisir_date(message="Date (AAAA-MM-JJ) : "):
    """Demande une date valide et la retourne au format AAAA-MM-JJ."""
    while True:
        try:
            saisie = input(message).strip()
            return datetime.strptime(saisie, "%Y-%m-%d").date().isoformat()
        except ValueError:
            print("Date invalide.")


def ajouter_depense(depenses, montant, categorie, date, description):
    """Ajoute une dépense avec un numéro unique et la retourne."""
    numero = max((d["numero"] for d in depenses), default=0) + 1
    depense = {"numero": numero, "montant": montant, "categorie": categorie,
               "date": date, "description": description}
    depenses.append(depense)
    return depense
def supprimer_depense(depenses, numero):
    """Supprime la dépense. Retourne False si elle n'existe pas."""
    for indice, depense in enumerate(depenses):
        if depense["numero"] == numero:
            del depenses[indice]
            return True
    return False
def modifier_depense(depenses, numero, **changements):
    """Modifie les champs fournis. Retourne False si introuvable."""
    for depense in depenses:
        if depense["numero"] == numero:
            for cle, valeur in changements.items():
                if cle != "numero" and cle in depense:
                    depense[cle] = valeur
            return True
    return False




