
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
def afficher_depenses(depenses):
    """Affiche les dépenses sous forme de tableau."""
    if not depenses:
        print("Aucune dépense.")
        return
    print(f"{'N°':<5}{'Montant':>10}  {'Catégorie':<15}{'Date':<12}Description")
    for d in depenses:
        print(f"{d['numero']:<5}{d['montant']:>10.2f}  {d['categorie']:<15}"
              f"{d['date']:<12}{d['description']}")
def rechercher_depense(depenses, numero):
    """Retourne l'indice de la dépense, ou -1 si elle est absente."""
    for indice, depense in enumerate(depenses):
        if depense["numero"] == numero:
            return indice
    return -1
def filtrer_par_periode(depenses, debut, fin):
    """Dépenses entre deux dates incluses (AAAA-MM-JJ)."""
    return [d for d in depenses if debut <= d["date"] <= fin]


def filtrer_par_categorie(depenses, categorie):
    """Dépenses d'une catégorie, sans tenir compte de la casse."""
    return [d for d in depenses
            if d["categorie"].casefold() == categorie.casefold()]


def filtrer_par_montant(depenses, minimum, maximum):
    """Dépenses dont le montant est entre minimum et maximum inclus."""
    return [d for d in depenses if minimum <= d["montant"] <= maximum]
def total_depenses(depenses):
    return round(sum(d["montant"] for d in depenses), 2)


def depense_moyenne(depenses):
    if not depenses:
        return 0
    return round(total_depenses(depenses) / len(depenses), 2)


def depense_maximale(depenses):
    """Retourne la dépense la plus élevée, ou None si la liste est vide."""
    return max(depenses, key=lambda d: d["montant"], default=None)


def total_par_categorie(depenses):
    totaux = {}
    for d in depenses:
        cat = d["categorie"].capitalize()
        totaux[cat] = round(totaux.get(cat, 0) + d["montant"], 2)
    return totaux




