import streamlit as st
from data import load_data
from filters import fuel_filter, region_filter, department_filter, city_filter, services_filter, address_filter, radius_filter, reset_filter
from layout import display_dashboard_title, display_sidebar_info, check_data
from visuals import display_kpi_price, display_charts_price, display_map_price, display_itinerary_price

def run_dashboard():
    """Lance le dashboard"""
    st.set_page_config(page_title="Plein Malin", layout="wide")
    st.sidebar.header("Filtres de recherche")
    df = load_data()
    df, carburant = fuel_filter(df)
    df, region = region_filter(df)
    df, departement = department_filter(df)
    df, ville = city_filter(df)
    adresse = address_filter()
    df, rayon = radius_filter(df, adresse)
    df, services = services_filter(df)
    reset_filter()
    display_dashboard_title(carburant, region, departement, ville, services, adresse, rayon)
    check_data(df)
    display_sidebar_info(df)
    display_kpi_price(df, carburant, region, departement, ville, adresse, services)
    display_charts_price(df, carburant, region, departement, ville, adresse)
    display_map_price(df, region, departement, ville, adresse, rayon)
    display_itinerary_price(df, ville, adresse)

if __name__ == "__main__":
    run_dashboard()