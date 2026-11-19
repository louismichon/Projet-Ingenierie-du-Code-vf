import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from referentiels import nom_carburant, nom_departement, noms_departements, couleur_carburant

def display_kpi_price(df, carburant, region, departement, ville, adresse, services):
    """Affiche les KPI (prix moyen, prix minimum et prix maximum) selon les filtres"""
    moyenne_france = df["moyenne_france_carburant"].iloc[0] if carburant else df["moyenne_france"].iloc[0]
    station_k2 = df.nsmallest(1, "prix_min").iloc[0]
    station_k3 = df.nlargest(1, "prix_max").iloc[0]
    moyenne = df.groupby(["departement", "carburant"])["prix_moyen"].mean().mean()
    ecart = moyenne - moyenne_france
    france = region is None and departement is None and ville is None and adresse is None and not services
    trait = f"<div style='height:4px;background:{couleur_carburant(carburant)};border-radius:2px;margin-bottom:6px'></div>"
    if adresse is not None or ville is not None:
        titre_k2, titre_k3 = "Prix le plus bas", "Prix le plus haut"
        legende_k2 = f"{station_k2['ville']} · {station_k2['adresse']}"
        legende_k3 = f"{station_k3['ville']} · {station_k3['adresse']}"
    elif departement is not None:
        titre_k2, titre_k3 = "Prix le plus bas", "Prix le plus haut"
        legende_k2 = station_k2["ville"]
        legende_k3 = station_k3["ville"]
    elif region is not None:
        titre_k2, titre_k3 = "Prix le plus bas", "Prix le plus haut"
        legende_k2 = nom_departement(station_k2["departement"])
        legende_k3 = nom_departement(station_k3["departement"])
    else:
        titre_k2, titre_k3 = "Prix le plus bas", "Prix le plus haut"
        legende_k2 = f"{station_k2['region']}"
        legende_k3 = f"{station_k3['region']}"
    if "distance" in df.columns:
        legende_k2 += f" · à {station_k2['distance']:.1f} km"
        legende_k3 += f" · à {station_k3['distance']:.1f} km"
    if carburant is None:
        legende_k2 += f" · {nom_carburant(station_k2['carburant'])}"
        legende_k3 += f" · {nom_carburant(station_k3['carburant'])}"
    k1, k2, k3 = st.columns(3)
    with k1.container(border=True, height=180):
        st.markdown(trait, unsafe_allow_html=True)
        if france:
            st.metric("Prix moyen", f"{moyenne:.3f} €")
            st.caption("Moyenne France")
        else:
            st.metric("Prix moyen", f"{moyenne:.3f} €", delta=f"{ecart:+.3f} € vs France", delta_color="inverse")
    with k2.container(border=True, height=180):
        st.markdown(trait, unsafe_allow_html=True)
        st.metric(titre_k2, f"{station_k2['prix_min']:.3f} €")
        st.caption(legende_k2)
    with k3.container(border=True, height=180):
        st.markdown(trait, unsafe_allow_html=True)
        st.metric(titre_k3, f"{station_k3['prix_max']:.3f} €")
        st.caption(legende_k3)

def display_charts_price(df, carburant, region, departement, ville, adresse):
    """Affiche les graphiques (classement des régions, des départements, des villes ou des stations) selon les filtres"""
    couleur_gauche = couleur_carburant(carburant) if carburant else "#2ecc71"
    couleur_droite = couleur_carburant(carburant) if carburant else "#e74c3c"
    titre_axe = "Prix (€/L)" if (ville is not None or adresse is not None) and carburant is not None else "Prix moyen (€/L)"
    if adresse is not None:
        titre = "Les stations les moins chères autour de toi"
        prix_stations = df.groupby(["ville", "adresse", "distance"])["prix_moyen"].mean().reset_index()
        classement = prix_stations.nsmallest(10, "prix_moyen")
        classement["nom"] = classement["adresse"] + " · " + classement["ville"] + " (" + classement["distance"].round(1).astype(str) + " km)"
    elif ville is not None:
        titre = f"Classement des stations · {ville}"
        titre_gauche = "Les 5 stations les moins chères" if carburant else "Les 5 stations les moins chères en moyenne"
        titre_droite = "Les 5 stations les plus chères" if carburant else "Les 5 stations les plus chères en moyenne"
        prix_stations = df.groupby("adresse")["prix_moyen"].mean().reset_index()
        classement = prix_stations
        classement["nom"] = classement["adresse"]
    elif departement is not None:
        titre = f"Classement des villes · {noms_departements[departement]} ({departement})"
        titre_gauche = "Les 5 villes les moins chères en moyenne"
        titre_droite = "Les 5 villes les plus chères en moyenne"
        prix_stations = df.groupby(["ville", "adresse"])["prix_moyen"].mean().reset_index()
        classement = prix_stations.groupby("ville")["prix_moyen"].mean().reset_index()
        classement["nom"] = classement["ville"]
    elif region is not None:
        titre = f"Classement des départements · {region}"
        titre_gauche = "Les 5 départements les moins chers en moyenne"
        titre_droite = "Les 5 départements les plus chers en moyenne"
        prix_carburants = df.groupby(["departement", "carburant"])["prix_moyen"].mean().reset_index()
        classement = prix_carburants.groupby("departement")["prix_moyen"].mean().reset_index()
        classement["nom"] = [nom_departement(code) for code in classement["departement"]]
    else:
        titre = "Classement des régions · France"
        titre_gauche = "Les 5 régions les moins chères en moyenne"
        titre_droite = "Les 5 régions les plus chères en moyenne"
        prix_carburants = df.groupby(["region", "departement", "carburant"])["prix_moyen"].mean().reset_index()
        classement = prix_carburants.groupby("region")["prix_moyen"].mean().reset_index()
        classement["nom"] = classement["region"]
    st.subheader(titre)
    if len(classement) <= 10:
        prix_unique = classement.sort_values("prix_moyen", ascending=False)
        st.plotly_chart(px.bar(prix_unique, x="prix_moyen", y="nom", orientation="h",
                               text=prix_unique["prix_moyen"].map(lambda prix: f"{prix:.3f} €"),
                               labels={"prix_moyen": titre_axe, "nom": ""},
                               color_discrete_sequence=[couleur_gauche],
                               range_x=[prix_unique["prix_moyen"].min() - 0.05, prix_unique["prix_moyen"].max() + 0.03],
                               height=max(250, 42 * len(prix_unique))),
                               key="graphique_unique")
    else:
        gauche, droite = st.columns(2)
        prix_gauche = classement.nsmallest(5, "prix_moyen").sort_values("prix_moyen", ascending=False)
        gauche.markdown(f"**{titre_gauche}**")
        gauche.plotly_chart(px.bar(prix_gauche, x="prix_moyen", y="nom", orientation="h",
                                   text=prix_gauche["prix_moyen"].map(lambda prix: f"{prix:.3f} €"),
                                   labels={"prix_moyen": titre_axe, "nom": ""},
                                   color_discrete_sequence=[couleur_gauche],
                                   range_x=[prix_gauche["prix_moyen"].min() - 0.05, prix_gauche["prix_moyen"].max() + 0.03],
                                   height=max(250, 42 * len(prix_gauche))),
                                   key="graphique_gauche")
        prix_droite = classement.nlargest(5, "prix_moyen").sort_values("prix_moyen")
        droite.markdown(f"**{titre_droite}**")
        droite.plotly_chart(px.bar(prix_droite, x="prix_moyen", y="nom", orientation="h",
                                   text=prix_droite["prix_moyen"].map(lambda prix: f"{prix:.3f} €"),
                                   labels={"prix_moyen": titre_axe, "nom": ""},
                                   color_discrete_sequence=[couleur_droite],
                                   range_x=[prix_droite["prix_moyen"].min() - 0.05, prix_droite["prix_moyen"].max() + 0.03],
                                   height=max(250, 42 * len(prix_droite))),
                                   key="graphique_droite")

def display_map_price(df, region, departement, ville, adresse, rayon):
    """Affiche la carte des stations (avec l'adresse et le rayon) selon les filtres"""
    infos = df.assign(carburants=df["carburant"].map(nom_carburant) + " : " + df["prix_moyen"].map(lambda prix: f"{prix:.3f} €"))
    colonnes_station = ["ville", "adresse", "lat", "lon", "distance"] if "distance" in df.columns else ["ville", "adresse", "lat", "lon"]
    stations = infos.groupby(colonnes_station).agg(prix_moyen=("prix_moyen", "mean"), carburants=("carburants", "<br>".join)).reset_index()
    stations = stations[stations["lat"].between(41, 52) & stations["lon"].between(-5.5, 10)]
    stations["infos"] = "Ville : " + stations["ville"] + "<br>" + stations["carburants"]
    if "distance" in stations.columns:
        stations["infos"] += "<br>Distance : " + stations["distance"].round(1).astype(str) + " km"
    stations["taille"] = stations["prix_moyen"] - stations["prix_moyen"].min() + 0.02
    centre = {"lat": stations["lat"].median(), "lon": stations["lon"].median()}
    etendue = max(stations["lat"].max() - stations["lat"].min(), stations["lon"].max() - stations["lon"].min())
    if stations.empty:
        st.info("Aucune station avec une position valide pour ces filtres.")
        return
    if adresse is not None:
        titre = "Carte des stations autour de toi"
        centre = {"lat": adresse["lat"], "lon": adresse["lon"]}
        zoom = 12 if etendue < 0.1 else 10 if etendue < 0.5 else 8.5
        taille_points = 6 if len(stations) > 500 else 15
    elif ville is not None:
        titre = f"Carte des stations · {ville}"
        zoom = 12 if etendue < 0.1 else 10
        taille_points = 15
    elif departement is not None:
        titre = f"Carte des stations · {noms_departements[departement]} ({departement})"
        zoom = 10 if etendue < 0.5 else 8.5 if etendue < 1.5 else 7
        taille_points = 15
    elif region is not None:
        titre = f"Carte des stations · {region}"
        zoom = 8.5 if etendue < 1.5 else 7
        taille_points = 6
    else:
        titre = "Carte des stations · France"
        zoom = 4.8
        taille_points = 6
    st.subheader(titre)
    carte = px.scatter_map(stations, lat="lat", lon="lon", color="prix_moyen", size="taille",
                           size_max=taille_points, color_continuous_scale="RdYlGn_r",
                           hover_name="adresse", custom_data=["infos"],
                           labels={"prix_moyen": "Prix (€/L)"},
                           center=centre, zoom=zoom, height=650, map_style="carto-positron")
    carte.update_traces(hovertemplate="<b>%{hovertext}</b><br><br>%{customdata[0]}<extra></extra>")
    if adresse is not None:
        angles = np.linspace(0, 2 * np.pi, 72)
        cercle_lat = adresse["lat"] + rayon / 111.32 * np.sin(angles)
        cercle_lon = adresse["lon"] + rayon / (111.32 * np.cos(np.radians(adresse["lat"]))) * np.cos(angles)
        carte.add_trace(go.Scattermap(lat=cercle_lat, lon=cercle_lon, mode="lines",
                                      line={"color": "#333333", "width": 2},
                                      hoverinfo="skip", showlegend=False))
        carte.add_trace(go.Scattermap(lat=[adresse["lat"]], lon=[adresse["lon"]], mode="markers",
                                      marker={"size": 16, "color": "#111111"},
                                      hovertext=[f"Mon adresse : {adresse['label']}"],
                                      hoverinfo="text", showlegend=False))
    st.plotly_chart(carte, key="carte_stations")

def display_itinerary_price(df, ville, adresse):
    """Affiche les 5 stations les moins chères avec un lien pour s'y rendre selon les filtres"""
    if adresse is not None:
        titre = "Itinéraires vers les stations autour de toi"
        prix_stations = df.groupby(["adresse", "ville", "lat", "lon", "distance"])["prix_moyen"].mean().reset_index()
    elif ville is not None:
        titre = f"Itinéraires vers les stations · {ville}"
        prix_stations = df.groupby(["adresse", "ville", "lat", "lon"])["prix_moyen"].mean().reset_index()
    else:
        return
    stations = prix_stations.nsmallest(5, "prix_moyen")
    stations["lien"] = "https://www.google.com/maps/dir/?api=1&destination=" + stations["lat"].astype(str) + "," + stations["lon"].astype(str)
    st.subheader(titre)
    colonnes = st.columns(5)
    for numero, station in enumerate(stations.to_dict("records")):
        with colonnes[numero].container(border=True, height=260):
            st.markdown(f"#### {station['prix_moyen']:.3f} €")
            st.link_button("Y aller", station["lien"])
            st.markdown(f"**{station['adresse']}**")
            st.caption(f"{station['ville']} · {station['distance']:.1f} km" if adresse is not None else station["ville"])