"""Exercice 1 : comparaison entre la dataclass Livre et un namedtuple."""
from collections import namedtuple

from livre import Livre

LivreTuple = namedtuple("LivreTuple", ["titre", "auteur", "annee", "prix"])

if __name__ == "__main__":
    valeurs = ("1984", "George Orwell", 1949, 9.90)
    livre = Livre(*valeurs)
    livre_tuple = LivreTuple(*valeurs)

    print("dataclass  :", livre)
    print("namedtuple :", livre_tuple)
    print("dataclass égale à un tuple simple  :", livre == valeurs)
    print("namedtuple égal à un tuple simple  :", livre_tuple == valeurs)
    print("Premier élément du namedtuple      :", livre_tuple[0])
