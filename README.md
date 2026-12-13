# TP 6 — Dataclasses en Python

Modélisation d'objets immuables avec `@dataclass`, sérialisation JSON et comparaison.

## Prérequis

Python **3.10 ou supérieur** (pour `slots=True`). Aucune bibliothèque externe.

## Contenu

| Fichier | Rôle |
|---------|------|
| `livre.py` | Exercice 1 : classe `Livre` |
| `film.py` | Exercice 2 : classes `Film` et `Favoris` |
| `comparaison.py` | Exercice 1 : dataclass et `namedtuple` |
| `captures/` | Captures d'exécution |
| `test_livre.py` | Tests de l'exercice 1 |
| `test_film.py` | Tests de l'exercice 2 |

## Utilisation

```bash
python livre.py
python film.py
python comparaison.py
```

## Tests

```bash
python -m unittest -v
```

## Captures d'exécution

Images générées à partir de la sortie réelle des commandes.

### Exercice 1 : `Livre`

![Exécution de livre.py](captures/livre.png)

### Exercice 2 : `Film`

![Exécution de film.py](captures/film.png)

### Comparaison avec `namedtuple`

![Exécution de comparaison.py](captures/comparaison.png)

### Tests unitaires

![Exécution des tests](captures/tests.png)

## Fonctionnalités

- `frozen=True` : un objet ne peut pas être modifié après sa création.
- `slots=True` : moins de mémoire par objet.
- `to_json()` et `from_json()` : sérialisation et chargement.
- `Livre.promo(prix_reduit)` : retourne un nouveau livre.
- Comparaison avec `<` : par prix pour `Livre`, par note pour `Film`.
- `Film.est_classique()` : vrai si l'année est avant 2000.
- `Favoris` : liste de films sérialisable en JSON.
- Validation des types et des valeurs dans `__post_init__`.

## Dataclass et namedtuple

| Critère | `@dataclass(frozen=True, slots=True)` | `namedtuple` |
|---------|----------------------------------------|--------------|
| Immuable | oui | oui |
| Accès par index et dépaquetage | non | oui |
| Égalité avec un simple tuple | non | oui |
| Validation à la création | `__post_init__` | à écrire dans `__new__` d'une sous-classe |
