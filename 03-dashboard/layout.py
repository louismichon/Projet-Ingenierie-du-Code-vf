import pandas as pd
import streamlit as st
from referentiels import noms_departements, nom_carburant, couleur_carburant, nom_service

def display_dashboard_title(carburant, region, departement, ville, services, adresse, rayon):
    """Affiche le titre du dashboard selon les filtres choisis"""
    nom = f"<span style='color:{couleur_carburant(carburant)}'>{nom_carburant(carburant)}</span>" if carburant else "des carburants"
    zone = region if region else "France"
    zone = f"{noms_departements[departement]} ({departement})" if departement else zone
    zone = ville if ville else zone
    zone = f"à {rayon} km de {adresse['label']}" if adresse else zone
    st.markdown(f"<h1>Prix {nom} · {zone}</h1>", unsafe_allow_html=True)
    if services:
        st.caption("Stations avec : " + ", ".join(nom_service(service) for service in services))

def display_sidebar_info(df):
    """Affiche la date des données et le nombre de stations"""
    st.sidebar.divider()
    st.sidebar.caption(f"Prix mis à jour le {pd.to_datetime(df['date'].iloc[0]):%d/%m/%Y à %H:%M}")
    st.sidebar.caption(f"{len(df[['ville', 'adresse']].drop_duplicates())} stations")

def check_data(df):
    """Arrête si aucune donnée ne correspond aux filtres"""
    if df.empty:
        st.warning("Aucune station pour ces filtres")
        st.stop()