<img src="assets/banner.svg" alt="Plein Malin" width="100%">

## 01 · Objectif du projet

Les prix des carburants varient beaucoup d'une station à l'autre, et d'une région à l'autre.  Plein Malin aide les automobilistes à comparer rapidement les prix des carburants et à faire le plein au meilleur prix. Il récupère les prix en temps réel depuis une API open data, les nettoie, les transforme, puis les affiche dans un dashboard interactif.

</details>

## 02 · Fonctionnalités du projet

<table>
<tr>
<td width="33%" valign="top">

### 🎚️ Les filtres
Sélectionnent le carburant, la zone, l'adresse et les services de la station.

</td>
<td width="33%" valign="top">

### 📊 Les indicateurs
Affichent le prix moyen, le prix minimum et le prix maximum de la zone.

</td>
<td width="33%" valign="top">

### 🏆 Les classements
Comparent les zones ou les stations les moins chères et les plus chères.

</td>
</tr>
<tr>
<td valign="top">

### 🗺️ La carte
Situe chaque station, colorée du vert au rouge selon son prix.

</td>
<td valign="top">

### 📍 Le rayon
Délimite les stations autour d'une adresse, avec un cercle sur la carte.

</td>
<td valign="top">

### 🚗 L'itinéraire
Ouvre Google Maps vers les 5 stations les moins chères de la zone.

</td>
</tr>
</table>

## 03 · Installation du projet

### Prérequis

| Système | Docker à installer | Terminal à utiliser |
| :--- | :--- | :--- |
| 🪟 Windows | [Docker Desktop](https://www.docker.com/products/docker-desktop/) | Ubuntu |
| 🍎 macOS | [Docker Desktop](https://www.docker.com/products/docker-desktop/) | Terminal |
| 🐧 Linux | [Docker Engine](https://docs.docker.com/engine/install/) | Terminal |

### Récupérer l'application

```sh
git clone https://github.com/<pseudo>/projet-dashboard-ingenierie-du-code.git
cd projet-dashboard-ingenierie-du-code
```

### Démarrer l'application

```sh
./run.sh
```

### Arrêter l'application

```sh
./stop.sh
```

Après le démarrage, attendez quelques minutes, le temps que Docker construise l'image et récupère les prix du jour, puis ouvrez **http://localhost:8501**.

## 04 · Fonctionnement du projet

### Données

Les prix proviennent de l'API open data [Prix des carburants en France – Flux instantané v2](https://data.economie.gouv.fr/explore/dataset/prix-des-carburants-en-france-flux-instantane-v2/api/) du ministère de l'Économie, mise à jour toutes les 10 minutes. Elle couvre la France métropolitaine, soit environ 9 500 stations.

### Pipeline

<img src="assets/pipeline.svg" alt="Pipeline du projet" width="100%">

### Structure 

```
├── 01-extract/
│   └── extract_data.sh        # Extraction des données
├── 02-clean/
│   └── clean_data.py          # Nettoyage des données
├── 03-transform/
│   └── transform_data.py      # Transformation des données
├── 04-dashboard/
│   ├── app.py                 # Lancement du dashboard
│   ├── data.py                # Chargement des données
│   ├── filters.py             # Filtres
│   ├── layout.py              # Titre et informations
│   ├── visuals.py             # Indicateurs, graphiques, carte, itinéraires
│   └── referentiels.py        # Carburants, départements, services
├── data/                      # Données créées au lancement (raw, clean, processed)
├── Dockerfile                 # Construction de l'image
├── docker-compose.yml         # Lancement du conteneur
├── run.sh                     # Lancement de l'application
├── stop.sh                    # Arrêt de l'application
├── pyproject.toml             # Bibliothèques Python
└── uv.lock                    # Versions exactes des bibliothèques
```

<br>

---

<div align="center">

**Louis MICHON** · **Bilal MUHAMMAD**

</div>