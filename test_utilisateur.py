import unittest
from unittest.mock import patch,MagicMock

from gestion_des_depenses import utilisateur as u


class test_utilisateur(unittest.TestCase):
    def setUp(self):
        self.profil = {"prenom": "Ana", "nom": "Roy", "age": 20,
                       "courriel": "ana@mail.com"}

    @patch("builtins.input", side_effect=["Ana", "Roy", "20", "ana@mail.com"])
    def test_saisie(self, _):
        profil = {}
        u.saisir_utilisateur(profil)
        self.assertEqual(profil, self.profil)

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["abc", "-3", "200", "25"])
    def test_age_invalide(self, *_):
        self.assertEqual(u.saisir_age(), 25)

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["ana", "a@b", "a@b.ca"])
    def test_courriel_invalide(self, *_):
        self.assertEqual(u.saisir_courriel(), "a@b.ca")

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["", "Cote", "", ""])
    def test_modification_partielle(self, *_):
        u.modifier_utilisateur(self.profil)
        self.assertEqual(self.profil["nom"], "Cote")
        self.assertEqual(self.profil["age"], 20)

    @patch("builtins.print")
    def test_affichage_vide(self, faux_print):
        u.afficher_utilisateur({})
        faux_print.assert_called_with("Aucun profil enregistré.")


if __name__ == "__main__":
    unittest.main()

