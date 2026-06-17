# projet-petrole-secteurs
Analyse de l’impact du pétrole sur plusieurs secteurs boursiers
# Analyse dynamique des sensibilités sectorielles françaises aux chocs énergétiques et géopolitiques

**Projet de fin d'études — Jedha Data Analyst Fullstack Bootcamp**

## Description du projet

L'objectif de ce projet est d'étudier l'influence des facteurs énergétiques, géopolitiques et macroéconomiques sur les rendements de plusieurs actifs français entre 2007 et 2024.

Les actifs étudiés sont :

* Air France-KLM
* Renault
* TotalEnergies
* CAC40

Les variables explicatives analysées sont :

* Brent
* VIX
* GPR (Geopolitical Risk Index)
* CLI (Composite Leading Indicator)
* EUR/USD
* Euro Stoxx 50

Le projet combine l'analyse exploratoire des données (EDA), les statistiques descriptives et plusieurs modèles de Machine Learning afin de prédire les variations journalières des actifs étudiés.

---

## Structure du projet

```text
PROJET_PETROLE_ML/
│
├── Data/
│   ├── 1-Raw/
│   │   └── Données brutes téléchargées
│   │
│   ├── 2-External/
│   │   └── Données externes (GPR, CLI...)
│   │
│   └── 3-Processed/
│       └── Dataset final prêt pour l'analyse
│
├── Notebooks/
│   ├── 01_collecte_data.ipynb
│   ├── 02_Nettoyage.ipynb
│   ├── 03_Features.ipynb
│   ├── 04_Eda.ipynb
│   ├── 05_statistiques.ipynb
│   ├── 06_Random_Forest.ipynb
│   ├── 07_Logistic_regressionTETS.ipynb
│   ├── 07_Regression_lineaire.ipynb
│   ├── 08_Xgboost.ipynb
│   ├── 09_logistic_regression.ipynb
│   └── 10_Model_performance.py
│
├── reports/
│   └── Graphiques et résultats exportés
│
└── README.md
```

---

## Données utilisées

| Catégorie          | Variables                              |
| ------------------ | -------------------------------------- |
| Marchés financiers | CAC40, Euro Stoxx 50                   |
| Actions            | Air France-KLM, Renault, TotalEnergies |
| Énergie            | Brent                                  |
| Macroéconomie      | CLI                                    |
| Géopolitique       | GPR                                    |
| Risque de marché   | VIX                                    |
| Change             | EUR/USD                                |

**Période étudiée :** 2007 – 2024

---

## Méthodologie

### 1. Collecte des données

Récupération des données financières, macroéconomiques et géopolitiques à partir de différentes sources publiques.

### 2. Préparation des données

* Nettoyage des séries temporelles
* Gestion des valeurs manquantes
* Calcul des rendements journaliers
* Création des variables retardées (lags)
* Construction du dataset final

### 3. Analyse exploratoire (EDA)

* Évolution des actifs financiers
* Analyse des corrélations
* Distribution des rendements
* Étude des périodes de crise

### 4. Analyse statistique

* Statistiques descriptives
* Analyse des corrélations
* Étude des distributions

### 5. Modélisation

Les modèles suivants ont été comparés :

* Régression Linéaire
* Régression Logistique
* Random Forest
* XGBoost

Objectif :

Prédire la direction du rendement journalier (hausse ou baisse) des actifs étudiés.

---

## Évaluation des modèles

Les performances ont été évaluées à l'aide des métriques suivantes :

* Accuracy
* AUC (Area Under Curve)
* F1-score

Le **F1-score** a été retenu comme métrique principale de comparaison car il permet d'équilibrer la précision et le rappel.

Une optimisation du seuil de décision a également été réalisée. Un seuil de **0,40** améliore les performances de classification sur plusieurs actifs étudiés.

---

## Principaux résultats

* Les performances des modèles varient selon les actifs étudiés.
* La Régression Logistique obtient les meilleurs F1-scores sur Air France et TotalEnergies après optimisation du seuil.
* XGBoost présente les meilleures performances sur Renault.
* Les variables énergétiques, géopolitiques et macroéconomiques contribuent à expliquer une partie des variations observées sur les marchés financiers français.

---

## Technologies utilisées

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-Learn
* XGBoost
* Jupyter Notebook
* Git / GitHub

---

## Auteurs

Projet réalisé dans le cadre du Data Analyst Fullstack Bootcamp de Jedha.
