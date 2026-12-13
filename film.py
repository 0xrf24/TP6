"""Exercice 2 : films avec une dataclass immuable, comparables par note."""
import json
from dataclasses import asdict, dataclass


@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):
        for nom, valeur in (
            ("titre", self.titre),
            ("realisateur", self.realisateur),
        ):
            if not isinstance(valeur, str):
                raise TypeError(f"{nom} doit être une chaîne.")
            if not valeur.strip():
                raise ValueError(f"{nom} ne peut pas être vide.")
        if not isinstance(self.annee, int) or isinstance(self.annee, bool):
            raise TypeError("annee doit être un entier.")
        if not isinstance(self.note, (int, float)) or isinstance(self.note, bool):
            raise TypeError("note doit être un nombre.")
        # Cette comparaison rejette aussi nan et inf.
        if not 0 <= self.note <= 10:
            raise ValueError("note doit être comprise entre 0 et 10.")

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    @classmethod
    def from_json(cls, texte):
        """Reconstitue un Film depuis une chaîne JSON."""
        donnees = json.loads(texte)
        if not isinstance(donnees, dict):
            raise ValueError("Un objet JSON est attendu.")
        return cls(**donnees)

    def est_classique(self):
        return self.annee < 2000

    def __lt__(self, autre):
        """Ordre naturel : note croissante."""
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note < autre.note


class Favoris:
    """Liste de films favoris, sérialisable en JSON."""

    def __init__(self, films=()):
        self.films = []
        for film in films:
            self.ajouter(film)

    def ajouter(self, film):
        if not isinstance(film, Film):
            raise TypeError("Seuls les objets Film peuvent être ajoutés.")
        self.films.append(film)

    def to_json(self):
        return json.dumps([asdict(film) for film in self.films], ensure_ascii=False)

    @classmethod
    def from_json(cls, texte):
        donnees = json.loads(texte)
        if not isinstance(donnees, list) or not all(
            isinstance(element, dict) for element in donnees
        ):
            raise ValueError("Une liste d'objets JSON est attendue.")
        return cls(Film(**element) for element in donnees)


if __name__ == "__main__":
    favoris = Favoris(
        [
            Film("Inception", "Christopher Nolan", 2010, 8.8),
            Film("Le Parrain", "Francis Ford Coppola", 1972, 9.2),
        ]
    )
    for film in sorted(favoris.films):
        print(film.to_json(), "- classique" if film.est_classique() else "")
