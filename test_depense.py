import unittest

from gestion_des_depenses import depenses as dep


class TestDepenses(unittest.TestCase):
    def setUp(self):
        self.liste = []
        dep.ajouter_depense(self.liste, 45.5, "Transport", "2026-12-01", "Essence")
        dep.ajouter_depense(self.liste, 120, "Alimentation", "2026-12-02", "Épicerie")

    def test_ajout(self):
        self.assertEqual([d["numero"] for d in self.liste], [1, 2])

    def test_suppression(self):
        self.assertTrue(dep.supprimer_depense(self.liste, 1))
        self.assertFalse(dep.supprimer_depense(self.liste, 99))
        self.assertEqual(len(self.liste), 1)

    def test_modification(self):
        self.assertTrue(dep.modifier_depense(self.liste, 1, montant=60))
        self.assertEqual(self.liste[0]["montant"], 60)
        self.assertFalse(dep.modifier_depense(self.liste, 99, montant=1))

    def test_recherche(self):
        self.assertEqual(dep.rechercher_depense(self.liste, 2), 1)
        self.assertEqual(dep.rechercher_depense(self.liste, 9), -1)

    def test_filtres(self):
        self.assertEqual(len(dep.filtrer_par_periode(self.liste, "2026-12-02", "2026-12-31")), 1)
        self.assertEqual(len(dep.filtrer_par_categorie(self.liste, "TRANSPORT")), 1)
        self.assertEqual(len(dep.filtrer_par_montant(self.liste, 100, 200)), 1)

    def test_statistiques(self):
        self.assertEqual(dep.total_depenses(self.liste), 165.5)
        self.assertEqual(dep.depense_moyenne(self.liste), 82.75)
        self.assertEqual(dep.depense_maximale(self.liste)["numero"], 2)
        self.assertEqual(dep.total_par_categorie(self.liste),
                         {"Transport": 45.5, "Alimentation": 120})

    def test_liste_vide(self):
        self.assertEqual(dep.depense_moyenne([]), 0)
        self.assertIsNone(dep.depense_maximale([]))


if __name__ == "__main__":
    unittest.main()
