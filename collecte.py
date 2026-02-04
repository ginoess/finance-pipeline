import yfinance as yf
import duckdb

# IBLES
cibles = ["OR.PA", "RMS.PA", "BNP.PA"]

def mission_collecte():
    print("🚀 Lancement de la collecte...")
    
    # EXTRACTION
    donnees_brutes = yf.download(cibles, period="1mo", interval="1d")['Close']
    
    # TRANSFORMATION
    df_propre = donnees_brutes.reset_index().melt(id_vars='Date', var_name='Ticker', value_name='Price')
    
    # CHARGEMENT
    con = duckdb.connect('finance_data.db')
    con.execute("CREATE OR REPLACE TABLE PRIX_BOURSE AS SELECT * FROM df_propre")
    
    print("✅ Mission accomplie ! Les données sont dans le coffre-fort.")
    print(con.execute("SELECT * FROM PRIX_BOURSE LIMIT 5").df())

if __name__ == "__main__":
    mission_collecte()