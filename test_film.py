"""Tests unitaires de l'exercice 2."""
import json
import unittest
from dataclasses import FrozenInstanceError

from film import Favoris, Film


class TestFilm(unittest.TestCase):
    def setUp(self):
        self.film = Film("Le Parrain", "Francis Ford Coppola", 1972, 9.2)

    def test_json_aller_retour(self):
        self.assertEqual(json.loads(self.film.to_json())["note"], 9.2)
        self.assertEqual(Film.from_json(self.film.to_json()), self.film)

    def test_immuable(self):
        with self.assertRaises(FrozenInstanceError):
            self.film.note = 1

    def test_est_classique(self):
        self.assertTrue(Film("A", "B", 1999, 5).est_classique())
        self.assertFalse(Film("A", "B", 2000, 5).est_classique())

    def test_tri_par_note(self):
        faible = Film("Z", "B", 2020, 3)
        self.assertEqual(sorted([self.film, faible]), [faible, self.film])

    def test_notes_limites(self):
        for note in (0, 10):
            with self.subTest(note=note):
                self.assertEqual(Film("A", "B", 2000, note).note, note)

    def test_notes_hors_limites(self):
        for note in (-0.1, 10.1, float("nan"), float("inf")):
            with self.subTest(note=note):
                with self.assertRaises(ValueError):
                    Film("A", "B", 2000, note)

    def test_types_invalides(self):
        for champs in (
            (None, "B", 2000, 5),
            ("A", 3, 2000, 5),
            ("A", "B", True, 5),
            ("A", "B", 2000, "5"),
            ("A", "B", 2000, None),
        ):
            with self.subTest(champs=champs):
                with self.assertRaises(TypeError):
                    Film(*champs)

    def test_textes_vides(self):
        for titre, realisateur in (("", "B"), ("A", "  ")):
            with self.subTest(titre=titre, realisateur=realisateur):
                with self.assertRaises(ValueError):
                    Film(titre, realisateur, 2000, 5)

    def test_json_invalide(self):
        for texte in ("pas du json", "[1, 2]"):
            with self.subTest(texte=texte):
                with self.assertRaises(ValueError):
                    Film.from_json(texte)


class TestFavoris(unittest.TestCase):
    def test_json_aller_retour(self):
        films = [Film("A", "B", 1990, 7), Film("C", "D", 2010, 8)]
        copie = Favoris.from_json(Favoris(films).to_json())
        self.assertEqual(copie.films, films)

    def test_liste_vide(self):
        self.assertEqual(Favoris().to_json(), "[]")

    def test_objet_invalide(self):
        with self.assertRaises(TypeError):
            Favoris().ajouter("pas un film")


if __name__ == "__main__":
    unittest.main()
