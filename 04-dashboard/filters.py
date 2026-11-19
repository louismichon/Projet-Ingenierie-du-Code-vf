import streamlit as st
import requests
import numpy as np
from referentiels import noms_carburants, nom_carburant, nom_departement, noms_services, nom_service

def fuel_filter(df):
    """Affiche le filtre du carburant et l'applique aux données"""
    carburant = st.sidebar.selectbox("Carburant", list(noms_carburants), index=None, format_func=nom_carburant, placeholder="Tous les carburants", key="carburant")
    if carburant is not None: 
        df = df[df["carburant"] == carburant]
    return df, carburant

def region_filter(df):
    """Affiche le filtre de la région et l'applique aux données"""
    region = st.sidebar.selectbox("Région", sorted(df["region"].dropna().unique()), index=None, placeholder="Toutes les régions", key="region")
    if region is not None:
        df = df[df["region"] == region]
    return df, region

def department_filter(df):
    """Affiche le filtre du département et l'applique aux données"""
    departement = st.sidebar.selectbox("Département", sorted(df["departement"].unique()), index=None, format_func=nom_departement, placeholder="Tous les départements", key="departement")
    if departement is not None: 
        df = df[df["departement"] == departement]
    return df, departement

def city_filter(df):
    """Affiche le filtre de la ville et l'applique aux données"""
    villes = df["ville"] + " (" + df["departement"] + ")"
    ville = st.sidebar.selectbox("Ville", sorted(villes.dropna().unique()), index=None, placeholder="Toutes les villes", key="ville")
    if ville is not None: 
        df = df[villes == ville]
    return df, ville

def services_filter(df):
    """Affiche le filtre des services et l'applique aux données"""
    services = st.sidebar.multiselect("Services", list(noms_services), format_func=nom_service, placeholder="Tous les services", key="services")
    for service in services:
        df = df[df["services"].str.contains(service, regex=False, na=False)]
    return df, services

@st.cache_data
def get_address_position(adresse):
    """Récupère la position GPS d'une adresse avec l'API de l'IGN"""
    try:
        reponse = requests.get("https://data.geopf.fr/geocodage/search", params={"q": adresse, "limit": 1}, timeout=10)
        resultat = reponse.json()["features"][0]
    except Exception:
        return None
    lon, lat = resultat["geometry"]["coordinates"]
    return {"lat": lat, "lon": lon, "label": resultat["properties"]["label"]}

def address_filter():
    """Affiche le filtre adresse et récupère sa position GPS"""
    saisie = st.sidebar.text_input("Mon adresse", placeholder="Ex. 1 place de l'Hôtel de Ville, Paris", key="adresse")
    if not saisie:
        return None
    adresse = get_address_position(saisie)
    if adresse is None:
        st.sidebar.error("Adresse introuvable, vérifie l'orthographe.")
    else:
        st.sidebar.caption(f"Adresse trouvée : {adresse['label']}")
    return adresse

def radius_filter(df, adresse):
    """Affiche le filtre du rayon et l'applique aux données"""
    rayon = None
    if adresse is not None:
        rayon = st.sidebar.slider("Rayon (km)", min_value=1, max_value=50, value=10, key="rayon")
        lat1, lon1 = np.radians(adresse["lat"]), np.radians(adresse["lon"])
        lat2, lon2 = np.radians(df["lat"]), np.radians(df["lon"])
        a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
        distance = 6371 * 2 * np.arcsin(np.sqrt(a))
        df = df.assign(distance=distance)[distance <= rayon]
    return df, rayon

def reset_filter():
    """Affiche le filtre de réinitialisation et l'applique aux filtres"""
    valeurs_de_depart = {"carburant": None, "region": None, "departement": None, "ville": None, "adresse": None, "rayon": 10, "services": []}
    st.sidebar.button("Réinitialiser les filtres", on_click=st.session_state.update, args=(valeurs_de_depart,))