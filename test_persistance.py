import os
import tempfile
import unittest

from gestion_des_depenses import persistance as p


class TestPersistance(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.fichier = os.path.join(self.dossier.name, "test.json")

    def tearDown(self):
        self.dossier.cleanup()

    def test_fichier_absent(self):
        self.assertEqual(p.charger_utilisateur(self.fichier), {})
        self.assertEqual(p.charger_depenses(self.fichier), [])

    def test_sauvegarde_et_lecture(self):
        profil = {"prenom": "Nadine", "age": 20}
        depenses = [{"numero": 1, "montant": 45.5, "description": "Épicerie"}]
        p.sauvegarder_utilisateur(profil, self.fichier)
        p.sauvegarder_depenses(depenses, self.fichier)
        self.assertEqual(p.charger_utilisateur(self.fichier), profil)
        self.assertEqual(p.charger_depenses(self.fichier), depenses)


if __name__ == "__main__":
    unittest.main()

