# Prédiction du désabonnement client (Churn Prediction)

## 1. Introduction
Ce projet vise à prédire le désabonnement des clients (churn) en utilisant un ensemble de données de télécommunications. L'objectif est d'identifier les facteurs qui contribuent au désabonnement des clients et de construire des modèles de classification capables de prédire avec précision quels clients sont susceptibles de se désabonner.

## 2.Les technologies utilisées
- **Pandas**
- **matplotlib**
- **scikit-learn**

## 3. Les données
Les données utilisé contient 7043 entrées et 21 colonnes, incluant des informations démographiques sur les clients, les services auxquels ils sont abonnés, les informations de facturation et le statut de désabonnement (`Churn`).

Les types de données et le nombre de valeurs non nulles ont été vérifiés pour chaque colonne. La plupart des colonnes sont de type `object`, `int64` ou `float64`.

## 4. Analyse Exploratoire des Données (EDA)
L'EDA a été réalisée pour comprendre la distribution des données et les relations entre les variables. Les étapes clés incluent:
- **Vérification des valeurs manquantes**: Aucune valeur manquante n'a été trouvée initialement dans les colonnes, à l'exception potentielle de `TotalCharges` qui a été gérée ultérieurement.
- **Vérification des doublons**: Aucune ligne dupliquée n'a été identifiée.
- **Distribution du désabonnement (`Churn`)**: Le jeu de données montre un déséquilibre de classe, avec 5174 clients n'ayant pas désabonné (`No`) et 1869 clients ayant désabonné (`Yes`).
- **Analyse univariée et bivariée**: Des fonctions `My_countplot` ont été créées pour visualiser la distribution des variables catégorielles par rapport au `Churn`.

## 5. Préparation des Données
Avant la modélisation, les données ont été préparées comme suit:
- La colonne `Churn` a été encodée numériquement (`Yes`: 1, `No`: 0).
- La colonne `TotalCharges` a été convertie en type numérique, et les valeurs manquantes ont été imputées avec la moyenne de la colonne.
- Les colonnes `customerID`, `gender`, `tenure` ont été supprimées pour la modélisation par ce que ne pas effecter par cible `Churn` :

  ![Churn By Gender ](images/output.png)
  ![Chrun By Partner](images/output_Partner.png)
- Les caractéristiques numériques (`TotalCharges`, `MonthlyCharges`) ont été mises à l'échelle en utilisant `MinMaxScaler`.
- Les variables catégorielles restantes ont été encodées en utilisant `LabelEncoder`.

## 6. Modélisation
Plusieurs modèles de classification ont été entraînés et évalués pour prédire le désabonnement des clients:
- **RandomForestClassifier**
- **LogisticRegression**

Les données ont été divisées en ensembles d'entraînement et de test avec un ratio de 80/20 (`test_size=0.2`, `random_state=42`).

## 7. Évaluation des Modèles
Les modèles ont été évalués en utilisant l'**Accuracy** et le **F1-Score**.

Voici les performances obtenues pour chaque modèle:

| Model                  | Accuracy | F1-Score |
|------------------------|----------|----------|
| RandomForestClassifier | 0.791341 | 0.542056 |
| LogisticRegression     | 0.814762 | 0.617862 |


### Justification du choix du modèle pour la production :
Bien que plusieurs modèles aient été évalués, la **Régression Logistique** est retenue pour la mise en production pour plusieurs raisons clés:

- **Performances Équilibrées**: Elle a démontré les meilleures performances globales en termes d'Accuracy (0.80) et de F1-Score (0.57) parmi les modèles testés, indiquant une bonne capacité à prédire correctement les classes positives (désabonnement) et négatives (non-désabonnement).

![Comparison Des Models](images/Figure_1.png)

## 8. Conclusion
Parmi les modèles testés, la **Logistic Regression** a montré les meilleures performances en termes d'Accuracy et de F1-Score pour ce jeu de données. Ce projet fournit une base solide pour la prédiction du désabonnement des clients, ce qui peut aider les entreprises à prendre des mesures proactives pour retenir leurs clients.


