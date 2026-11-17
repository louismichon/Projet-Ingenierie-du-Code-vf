import pandas as pd
from datetime import date
from pathlib import Path

def load_data():
    """Charge le fichier brut des données récupérées depuis l'API"""
    df = pd.read_csv(f"data/raw/prix_{date.today()}.csv", sep=";", dtype={"cp": str})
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

def add_automate(df):
    """Ajoute les stations qui ont un automate 24h/24"""
    df["automate_24"] = df["horaires_automate_24_24"].astype(str).str.strip().str.lower().isin(["oui", "true", "1"])
    return df

def add_coordinates(df):
    """Ajoute la latitude et la longitude de chaque station"""
    coordonnees = df["geom"].str.split(",", expand=True)
    df["lat"] = pd.to_numeric(coordonnees[0], errors="coerce")
    df["lon"] = pd.to_numeric(coordonnees[1], errors="coerce")
    return df

def compute_fuel_statistics(df):
    """Calcule les statistiques (prix moyen, prix minimum, prix maximum, moyenne France pour chaque carburant et moyenne France de tous les carburants)"""
    resultats = []
    for carburant in ["gazole", "sp95", "sp98", "e10", "e85", "gplc"]:
        stats = df.groupby(["departement", "ville", "adresse", "automate_24", "lat", "lon"], dropna=False, sort=False)[f"{carburant}_prix"].agg(prix_moyen="mean", prix_min="min", prix_max="max")
        stats["carburant"] = carburant
        resultats.append(stats)
    stats = pd.concat(resultats).round(3).reset_index().dropna(subset=["prix_moyen"])
    moyennes = stats.groupby(["departement", "carburant"])["prix_moyen"].mean()
    stats["moyenne_france_carburant"] = stats["carburant"].map(moyennes.groupby("carburant").mean())
    stats["moyenne_france"] = moyennes.mean() 
    stats["date"] = pd.to_datetime(df[["gazole_maj", "sp95_maj", "sp98_maj", "e10_maj", "e85_maj", "gplc_maj"]].stack()).max().tz_localize(None)
    return stats

def save_data(stats):
    """Enregistre les statistiques"""
    dossier = Path("data/processed")
    dossier.mkdir(parents=True, exist_ok=True)
    stats.to_csv(dossier / f"stats_{date.today()}.csv", index=False)

def transform_data():
    """Lance la transformation des données"""
    df = load_data()
    df = clean_addresses(df)
    df = add_department(df)
    df = add_automate(df)
    df = add_coordinates(df)
    stats = compute_fuel_statistics(df)
    save_data(stats)
    print("Transformation terminée")

if __name__ == "__main__":
    transform_data()