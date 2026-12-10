def saisir_age():
    """Demande un âge jusqu'à obtenir un entier entre 1 et 120."""
    while True:
        saisie = input("Âge : ").strip()
        if saisie.isdecimal() and 1 <= int(saisie) <= 120:
            return int(saisie)
        print("Âge invalide (entier entre 1 et 120).")


def saisir_courriel():
    """Demande un courriel de la forme nom@domaine.ext."""
    while True:
        courriel = input("Courriel : ").strip()
        nom, _, domaine = courriel.partition("@")
        if nom and "." in domaine and " " not in courriel:
            return courriel
        print("Courriel invalide.")


def saisir_texte(message):
    """Demande un texte non vide."""
    while True:
        texte = input(message).strip()
        if texte:
            return texte
        print("Ce champ est obligatoire.")


def saisir_utilisateur(utilisateur):
    """Remplit le dictionnaire utilisateur."""
    utilisateur["prenom"] = saisir_texte("Prénom : ")
    utilisateur["nom"] = saisir_texte("Nom : ")
    utilisateur["age"] = saisir_age()
    utilisateur["courriel"] = saisir_courriel()


def afficher_utilisateur(utilisateur):
    """Affiche les informations de l'utilisateur."""
    if not utilisateur:
        print("Aucun profil enregistré.")
        return
    print(f"Prénom   : {utilisateur['prenom']}")
    print(f"Nom      : {utilisateur['nom']}")
    print(f"Âge      : {utilisateur['age']}")
    print(f"Courriel : {utilisateur['courriel']}")


def modifier_utilisateur(utilisateur):
    """Modifie le profil. Entrée vide : on garde l'ancienne valeur."""
    if not utilisateur:
        print("Aucun profil à modifier.")
        return
    print("Appuyez sur Entrée pour conserver la valeur actuelle.")
    for cle, libelle in (("prenom", "Prénom"), ("nom", "Nom")):
        valeur = input(f"{libelle} [{utilisateur[cle]}] : ").strip()
        if valeur:
            utilisateur[cle] = valeur

    while True:
        valeur = input(f"Âge [{utilisateur['age']}] : ").strip()
        if not valeur:
            break
        if valeur.isdecimal() and 1 <= int(valeur) <= 120:
            utilisateur["age"] = int(valeur)
            break
        print("Âge invalide.")

    while True:
        valeur = input(f"Courriel [{utilisateur['courriel']}] : ").strip()
        if not valeur:
            break
        nom, _, domaine = valeur.partition("@")
        if nom and "." in domaine and " " not in valeur:
            utilisateur["courriel"] = valeur
            break
        print("Courriel invalide.")


utilisateur = {}
saisir_utilisateur(utilisateur)
afficher_utilisateur(utilisateur)
modifier_utilisateur(utilisateur)
afficher_utilisateur(utilisateur)
