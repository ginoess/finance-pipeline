import streamlit as st
import duckdb
import pandas as pd

st.set_page_config(page_title="Bourso-Tracker 2026", layout="wide")

st.title("📈 Dashboard d'Analyse - CAC 40")
st.write("Projet de veille financière - Données issues de DuckDB")

con = duckdb.connect('finance_data.db')

# Barre latérale pour choisir l'action
ticker = st.sidebar.selectbox("Choisissez une action", ["BNP.PA", "OR.PA", "RMS.PA"])

# Requête SQL
query = f"""
    SELECT Date, Price,
    AVG(Price) OVER (ORDER BY Date ROWS 4 PRECEDING) as Moyenne_5j
    FROM PRIX_BOURSE
    WHERE Ticker = '{ticker}'
"""
df = con.execute(query).df()

# Calcul de la performance (dernier prix vs premier prix)
first_price = df['Price'].iloc[0]
last_price = df['Price'].iloc[-1]
perf = ((last_price - first_price) / first_price) * 100

# Affichage en mode "Banque"
col1, col2 = st.columns(2)
col1.metric("Prix Actuel", f"{last_price:.2f} €")
col2.metric("Performance (30j)", f"{perf:.2f} %", delta=f"{perf:.2f}%")

# 3. Affichage du graphique
st.line_chart(df.set_index('Date'))

# 4. Affiche les dernières données
st.subheader(f"Dernières cotations pour {ticker}")
st.dataframe(df.tail(5))