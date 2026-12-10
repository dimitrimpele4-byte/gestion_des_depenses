from utilisateur import afficher_utilisateur, modifier_utilisateur, saisir_utilisateur
import depenses as dep

utilisateur = {}
saisir_utilisateur(utilisateur)
afficher_utilisateur(utilisateur)
modifier_utilisateur(utilisateur)
afficher_utilisateur(utilisateur)

liste = []
dep.ajouter_depense(liste, 45.50, "Transport", "2026-12-01", "Essence")
dep.afficher_depenses(liste)
print("Total :", dep.total_depenses(liste))





