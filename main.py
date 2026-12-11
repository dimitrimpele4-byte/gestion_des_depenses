
import depenses as dep
from utilisateur import (afficher_utilisateur, modifier_utilisateur,
                         saisir_texte, saisir_utilisateur)
from persistance import (charger_depenses, charger_utilisateur,
                         sauvegarder_depenses, sauvegarder_utilisateur)


def lire_numero():
    """Demande un numéro de dépense. Retourne -1 si la saisie est invalide."""
    saisie = input("Numéro de la dépense : ").strip()
    return int(saisie) if saisie.isdecimal() else -1


def menu_profil(utilisateur):
    print("1. Saisir  2. Afficher  3. Modifier  0. Retour")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        saisir_utilisateur(utilisateur)
    elif choix == "2":
        afficher_utilisateur(utilisateur)
    elif choix == "3":
        modifier_utilisateur(utilisateur)
    elif choix != "0":
        print("Choix invalide.")


def menu_ajouter(liste):
    montant = dep.saisir_montant()
    categorie = saisir_texte("Catégorie : ")
    date = dep.saisir_date()
    description = input("Description : ").strip()
    depense = dep.ajouter_depense(liste, montant, categorie, date, description)
    print(f"Dépense n° {depense['numero']} ajoutée.")


def menu_modifier(liste):
    numero = lire_numero()
    indice = dep.rechercher_depense(liste, numero)
    if indice == -1:
        print("Dépense introuvable.")
        return
    dep.afficher_depenses([liste[indice]])
    print("1. Montant  2. Catégorie  3. Date  4. Description  0. Annuler")
    choix = input("Champ à modifier : ").strip()
    if choix == "1":
        dep.modifier_depense(liste, numero, montant=dep.saisir_montant())
    elif choix == "2":
        dep.modifier_depense(liste, numero, categorie=saisir_texte("Catégorie : "))
    elif choix == "3":
        dep.modifier_depense(liste, numero, date=dep.saisir_date())
    elif choix == "4":
        dep.modifier_depense(liste, numero, description=input("Description : ").strip())
    elif choix != "0":
        print("Choix invalide.")
        return
    if choix != "0":
        print("Dépense modifiée.")


def menu_filtrer(liste):
    print("1. Par période  2. Par catégorie  3. Par montant  0. Retour")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        debut = dep.saisir_date("Début (AAAA-MM-JJ) : ")
        fin = dep.saisir_date("Fin (AAAA-MM-JJ) : ")
        dep.afficher_depenses(dep.filtrer_par_periode(liste, debut, fin))
    elif choix == "2":
        categorie = saisir_texte("Catégorie : ")
        dep.afficher_depenses(dep.filtrer_par_categorie(liste, categorie))
    elif choix == "3":
        minimum = dep.saisir_montant("Montant minimum : ")
        maximum = dep.saisir_montant("Montant maximum : ")
        dep.afficher_depenses(dep.filtrer_par_montant(liste, minimum, maximum))
    elif choix != "0":
        print("Choix invalide.")


def afficher_statistiques(liste):
    if not liste:
        print("Aucune dépense.")
        return
    print(f"Total   : {dep.total_depenses(liste):.2f} $")
    print(f"Moyenne : {dep.depense_moyenne(liste):.2f} $")
    print("Dépense la plus élevée :")
    dep.afficher_depenses([dep.depense_maximale(liste)])
    print("Total par catégorie :")
    for categorie, total in dep.total_par_categorie(liste).items():
        print(f"  {categorie} : {total:.2f} $")


def afficher_menu():
    print("""
===== Gestion des dépenses personnelles =====
1. Gérer le profil utilisateur
2. Ajouter une dépense
3. Modifier une dépense
4. Supprimer une dépense
5. Afficher toutes les dépenses
6. Rechercher une dépense
7. Filtrer les dépenses
8. Afficher les statistiques
9. Sauvegarder les données
0. Quitter""")


def main():
    utilisateur = charger_utilisateur()
    liste = charger_depenses()
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            menu_profil(utilisateur)
        elif choix == "2":
            menu_ajouter(liste)
        elif choix == "3":
            menu_modifier(liste)
        elif choix == "4":
            if dep.supprimer_depense(liste, lire_numero()):
                print("Dépense supprimée.")
            else:
                print("Dépense introuvable.")
        elif choix == "5":
            dep.afficher_depenses(liste)
        elif choix == "6":
            indice = dep.rechercher_depense(liste, lire_numero())
            if indice == -1:
                print("Dépense introuvable.")
            else:
                print(f"Trouvée à l'indice {indice} :")
                dep.afficher_depenses([liste[indice]])
        elif choix == "7":
            menu_filtrer(liste)
        elif choix == "8":
            afficher_statistiques(liste)
        elif choix == "9":
            sauvegarder_utilisateur(utilisateur)
            sauvegarder_depenses(liste)
            print("Données sauvegardées.")
        elif choix == "0":
            sauvegarder_utilisateur(utilisateur)
            sauvegarder_depenses(liste)
            print("Données sauvegardées.")
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()










