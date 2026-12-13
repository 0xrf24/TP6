"""Exercice 1 : catalogue de livres avec une dataclass immuable."""
import json
import math
from dataclasses import asdict, dataclass, replace


@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def __post_init__(self):
        for nom, valeur in (("titre", self.titre), ("auteur", self.auteur)):
            if not isinstance(valeur, str):
                raise TypeError(f"{nom} doit être une chaîne.")
            if not valeur.strip():
                raise ValueError(f"{nom} ne peut pas être vide.")
        # bool est une sous-classe de int : on le refuse explicitement.
        if not isinstance(self.annee, int) or isinstance(self.annee, bool):
            raise TypeError("annee doit être un entier.")
        if not isinstance(self.prix, (int, float)) or isinstance(self.prix, bool):
            raise TypeError("prix doit être un nombre.")
        if not math.isfinite(self.prix) or self.prix < 0:
            raise ValueError("prix doit être un nombre positif ou nul.")

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    @classmethod
    def from_json(cls, texte):
        """Reconstitue un Livre depuis une chaîne JSON."""
        donnees = json.loads(texte)
        if not isinstance(donnees, dict):
            raise ValueError("Un objet JSON est attendu.")
        return cls(**donnees)

    def promo(self, prix_reduit):
        """Retourne un nouveau livre au prix réduit, sans modifier l'original."""
        return replace(self, prix=prix_reduit)

    def __lt__(self, autre):
        """Ordre croissant selon le prix."""
        if not isinstance(autre, Livre):
            return NotImplemented
        return self.prix < autre.prix


if __name__ == "__main__":
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    print(livre.to_json())
