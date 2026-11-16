import glob
import pandas as pd

def load_data():
    """Charge le fichier le plus récent"""
    fichier = sorted(glob.glob("data/processed/stats_*.csv"))[-1]
    df = pd.read_csv(fichier, dtype={"departement": str})
    return df