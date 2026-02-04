# 📈 Finance Data Pipeline : Ingestion & Analyse du CAC 40

## 🎯 Objectif du Projet
Ce projet est un pipeline ETL (Extract, Transform, Load) complet conçu pour automatiser la surveillance d'actifs financiers. L'objectif est de transformer des données de marché brutes en indicateurs décisionnels (Moyennes Mobiles) via une architecture moderne et performante.

## 🛠️ Stack Technique
* [cite_start]**Langage :** Python 3.14 [cite: 53]
* **Base de Données :** DuckDB (Architecture OLAP In-Process)
* **Traitement de Données :** Pandas & SQL avancé (Window Functions)
* **Visualisation :** Streamlit
* **Automatisation :** Task Scheduler / Batch Scripting

## 🏗️ Architecture & Fonctionnement
Le projet suit le cycle de vie de la donnée utilisé en ingénierie financière :

1.  **Extraction (E) :** Récupération automatique des prix de clôture via l'API Yahoo Finance.
2.  **Transformation (T) :** * Pivotage des données (Format Long/Tidy) pour l'évolutivité de la base.
    * Calcul de la **Moyenne Mobile sur 5 jours** via la clause SQL `OVER (PARTITION BY ...)` pour lisser la volatilité.
3.  **Chargement (L) :** Stockage optimisé dans un fichier DuckDB, garantissant des requêtes ultra-rapides.
4.  **Présentation :** Dashboard interactif permettant de comparer les performances des actifs (L'Oréal, BNP Paribas, Hermès).

## 🚀 Installation et Utilisation

### Prérequis
* [cite_start]Python installé [cite: 53, 62]
* [cite_start]Un environnement virtuel activé (`venv`) [cite: 64]

### Lancement
1. Installer les dépendances :
   pip install yfinance duckdb pandas streamlit
2. Lancer la collecter et le traitement :
    python collecte.py
3. Lancer le dashboard :
    streamlit run app.py
et profitez!!