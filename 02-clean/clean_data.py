import pandas as pd
from datetime import date
from pathlib import Path

def load_data():
    """Charge le fichier brut des données récupérées depuis l'API"""
    df = pd.read_csv(f"data/raw/prix_bruts_{date.today()}.csv", sep=";", dtype={"cp": str})
    return df

def clean_addresses(df):
    """Nettoie l'affichage des adresses et des villes"""
    df["adresse"] = df["adresse"].str.strip().str.title()
    df["ville"] = df["ville"].str.strip().str.title()
    return df

def add_department(df):
    """Ajoute le code des départements"""
    df["departement"] = df["cp"].str[:2]
    return df

def add_coordinates(df):
    """Ajoute la latitude et la longitude de chaque station"""
    coordonnees = df["geom"].str.split(",", expand=True)
    df["lat"] = pd.to_numeric(coordonnees[0], errors="coerce")
    df["lon"] = pd.to_numeric(coordonnees[1], errors="coerce")
    return df

def save_data(df):
    """Enregistre les données nettoyées"""
    dossier = Path("data/clean")
    dossier.mkdir(parents=True, exist_ok=True)
    df.to_csv(dossier / f"prix_nettoyes_{date.today()}.csv", index=False)

def clean_data():
    """Lance le nettoyage des données"""
    df = load_data()
    df = clean_addresses(df)
    df = add_department(df)
    df = add_coordinates(df)
    save_data(df)
    print("Nettoyage terminé")

if __name__ == "__main__":
    clean_data()