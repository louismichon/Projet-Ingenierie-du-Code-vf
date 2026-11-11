import pandas as pd
from datetime import date
from pathlib import Path

def load_data():
    """Charge le fichier brut des données récupérées depuis l'API"""
    df = pd.read_csv(f"data/raw/prix_{date.today()}.csv", sep=";", dtype={"cp": str})
    return df

def clean_addresses(df):
    """Nettoie l'affichage des adresses et des villes."""
    df["adresse"] = df["adresse"].str.strip().str.title()
    df["ville"] = df["ville"].str.strip().str.title()
    return df

def add_department(df):
    """Ajoute le code des départements"""
    df["departement"] = df["cp"].str[:2]
    return df

def compute_fuel_statistics(df):
    """Calcule les statistiques (prix moyen, prix minimum et prix maximum) par département pour chaque carburant"""
    resultats = []
    for carburant in ["gazole", "sp95", "sp98", "e10", "e85", "gplc"]:
        stats = df.groupby("departement")[f"{carburant}_prix"].agg(prix_moyen="mean",prix_min="min",prix_max="max")
        stats["carburant"] = carburant
        resultats.append(stats)
    stats = pd.concat(resultats).round(3).reset_index()
    stats["date"] = date.today()
    return stats

def save_data(stations, stats):
    """Enregistre les stations et les statistiques dans data/processed."""
    dossier = Path("data/processed")
    dossier.mkdir(parents=True, exist_ok=True)
    stations.to_csv(dossier / f"stations_{date.today()}.csv", index=False)
    stats.to_csv(dossier / f"stats_{date.today()}.csv", index=False)

def transform_data():
    """Lance toute la transformation des données."""
    df = load_data()
    df = clean_addresses(df)
    df = add_department(df)
    stats = compute_fuel_statistics(df)
    save_data(df, stats)
    print("Transformation terminée")

if __name__ == "__main__":
    transform_data()