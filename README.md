# Python pour l'analyse de données

Les 12 exercices du cours : scripts Python (exercices 1 à 5), puis analyse du jeu de données Titanic et d'un mois de courses de taxis à New York avec pandas, seaborn et matplotlib (exercices 6 à 12).

## Installation

```
python -m pip install -r requirements.txt
```

## Contenu

| Dossier | Contenu |
|---|---|
| `exercice-01` à `exercice-04` | scripts : variables, conditions, listes, dictionnaires |
| `exercice-05` | fonctions dans `outils.py`, utilisées par `main.py` |
| `exercice-06` | premier contact avec le Titanic |
| `exercice-07` | interroger les passagers |
| `exercice-08` | nettoyage, journal de nettoyage, création de `data/titanic_propre.csv` |
| `exercice-09` | quatre questions sur la survie et les prix |
| `exercice-10` | jointure avec une table de pays |
| `exercice-11` | analyse d'un mois de taxis |
| `exercice-12` | cinq graphiques, enregistrés dans `figures/` |

## Exécution

Les scripts se lancent depuis leur dossier, par exemple :

```
cd exercice-05
python main.py
```

Les notebooks s'ouvrent avec `jupyter notebook`. L'exercice 08 doit être exécuté avant les exercices 09, 10 et 12, car il crée `data/titanic_propre.csv`.

## Données

- Titanic et taxis : jeux de données fournis par seaborn (`sns.load_dataset`).
- `data/titanic_propre.csv` : Titanic nettoyé (889 passagers), produit par l'exercice 08.

## Résultats

![Âges](figures/ages.png)
![Survie par classe et par sexe](figures/survie_classe_sexe.png)
