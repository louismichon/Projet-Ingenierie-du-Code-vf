import pandas as pd
from datetime import date
from pathlib import Path

def load_data():
    """Charge le fichier des données nettoyées"""
    df = pd.read_csv(f"data/clean/prix_nettoyes_{date.today()}.csv", dtype={"cp": str, "departement": str})
    return df

def compute_fuel_statistics(df):
    """Calcule les statistiques (prix moyen, prix minimum, prix maximum, moyenne France pour chaque carburant et moyenne France de tous les carburants)"""
    resultats = []
    for carburant in ["gazole", "sp95", "sp98", "e10", "e85", "gplc"]:
        stats = df.groupby(["region", "departement", "ville", "adresse", "services", "lat", "lon"], dropna=False, sort=False)[f"{carburant}_prix"].agg(prix_moyen="mean", prix_min="min", prix_max="max")
        stats["carburant"] = carburant
        resultats.append(stats)
    stats = pd.concat(resultats).round(3).reset_index().dropna(subset=["prix_moyen"])
    moyennes = stats.groupby(["departement", "carburant"])["prix_moyen"].mean()
    stats["moyenne_france_carburant"] = stats["carburant"].map(moyennes.groupby("carburant").mean())
    stats["moyenne_france"] = moyennes.mean() 
    stats["date"] = pd.to_datetime(df[["gazole_maj", "sp95_maj", "sp98_maj", "e10_maj", "e85_maj", "gplc_maj"]].stack()).max().tz_localize(None)
    return stats

def save_data(stats):
    """Enregistre les données transformées"""
    dossier = Path("data/processed")
    dossier.mkdir(parents=True, exist_ok=True)
    stats.to_csv(dossier / f"prix_statistiques_{date.today()}.csv", index=False)

def transform_data():
    """Lance la transformation des données"""
    df = load_data()
    stats = compute_fuel_statistics(df)
    save_data(stats)
    print("Transformation terminée")

if __name__ == "__main__":
    transform_data()