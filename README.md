# 🌾 Fertilizer ETL - Dashboard Interactif

Projet ETL (Extract, Transform, Load) pour l'analyse des données de fertilisants avec une interface graphique dynamique.

## 📋 Description

Ce projet permet d'analyser les données de fertilisants en effectuant :
- **Extraction** : Chargement des données depuis un fichier CSV
- **Transformation** : Calcul des coûts par tonne et coûts totaux
- **Visualisation** : Dashboard interactif avec graphiques et filtres dynamiques

## 🚀 Installation

1. Clonez ou téléchargez le projet
2. Installez les dépendances :

```bash
pip install -r requirements.txt
```

## 💻 Utilisation

### Interface Graphique (Recommandé)

Lancez l'interface graphique interactive avec Streamlit :

```bash
streamlit run app.py
```

L'interface s'ouvrira automatiquement dans votre navigateur à l'adresse `http://localhost:8501`

#### Fonctionnalités de l'interface :
- 📊 **Métriques clés** : Coût total, quantité totale, coût moyen par tonne
- 🔍 **Filtres interactifs** : Par site, fournisseur, produit et date
- 📈 **Graphiques dynamiques** :
  - Coût total par site
  - Coût total par fournisseur
  - Évolution temporelle des coûts
  - Répartition des coûts (camembert)
  - Heatmap site vs fournisseur
- 📋 **Tableau de données** : Affichage et export des données filtrées
- 📥 **Export** : Téléchargement des données filtrées en CSV

### Script Python Classique

Vous pouvez aussi utiliser le script Python classique :

```bash
python main.py
```

## 📁 Structure du Projet

```
fertilizer-etl/
├── app.py                 # Interface graphique Streamlit
├── main.py                # Script principal Python
├── requirements.txt       # Dépendances Python
├── README.md             # Documentation
├── data/
│   └── fertilizer_etl_data_1000.csv  # Données d'exemple
└── etl/
    ├── extract.py        # Module d'extraction
    ├── transform.py      # Module de transformation
    └── visualize.py     # Module de visualisation
```

## 🔧 Dépendances

- `pandas` : Manipulation des données
- `matplotlib` : Création de graphiques
- `seaborn` : Visualisations avancées
- `streamlit` : Interface graphique web

## 📊 Données

Le projet utilise un fichier CSV contenant les colonnes suivantes :
- `id` : Identifiant unique
- `date` : Date de l'enregistrement
- `site` : Site de production
- `product` : Type de produit
- `quantity_tons` : Quantité en tonnes
- `material_cost_per_ton` : Coût matériel par tonne
- `energy_cost_per_ton` : Coût énergétique par tonne
- `labor_cost_per_ton` : Coût main d'œuvre par tonne
- `other_costs_per_ton` : Autres coûts par tonne
- `supplier` : Fournisseur
- Et autres colonnes...

## 🎯 Fonctionnalités

### Calculs Automatiques
- **Coût par tonne calculé** : Somme de tous les coûts par tonne
- **Coût total calculé** : Coût par tonne × quantité

### Visualisations
- Graphiques en barres pour les coûts par site/fournisseur
- Graphique temporel pour suivre l'évolution
- Camembert pour la répartition
- Heatmap pour les relations site/fournisseur

## 📝 Notes

- L'interface Streamlit permet de charger vos propres fichiers CSV
- Les filtres sont appliqués en temps réel
- Tous les graphiques sont interactifs et se mettent à jour automatiquement

## 🤝 Contribution

N'hésitez pas à proposer des améliorations ou à signaler des bugs !

