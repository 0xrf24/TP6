"""Tests unitaires de l'exercice 1."""
import unittest
from dataclasses import FrozenInstanceError

from livre import Livre


class TestLivre(unittest.TestCase):
    def setUp(self):
        self.livre = Livre("1984", "George Orwell", 1949, 9.90)

    def test_to_json(self):
        self.assertEqual(
            self.livre.to_json(),
            '{"titre": "1984", "auteur": "George Orwell", '
            '"annee": 1949, "prix": 9.9}',
        )

    def test_from_json(self):
        self.assertEqual(Livre.from_json(self.livre.to_json()), self.livre)

    def test_immuable(self):
        with self.assertRaises(FrozenInstanceError):
            self.livre.prix = 1

    def test_promo(self):
        reduit = self.livre.promo(5.0)
        self.assertEqual(reduit.prix, 5.0)
        self.assertEqual(self.livre.prix, 9.90)

    def test_promo_negative(self):
        with self.assertRaises(ValueError):
            self.livre.promo(-1)

    def test_tri_par_prix(self):
        cher = Livre("A", "B", 2000, 20)
        pas_cher = Livre("Z", "B", 2000, 2)
        self.assertEqual(
            sorted([cher, self.livre, pas_cher]), [pas_cher, self.livre, cher]
        )

    def test_types_invalides(self):
        for champs in (
            (None, "B", 2000, 1),
            ("A", None, 2000, 1),
            ("A", "B", "2000", 1),
            ("A", "B", 2000, None),
        ):
            with self.subTest(champs=champs):
                with self.assertRaises(TypeError):
                    Livre(*champs)


if __name__ == "__main__":
    unittest.main()
