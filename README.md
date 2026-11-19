# Dashboard des prix des carburants en France métropolitaine

## Présentation du projet

Ce projet aide les automobilistes à comparer rapidement les prix des carburants et à faire le plein au meilleur prix. Il récupère les prix en temps réel depuis une API open data, les nettoie, les transforme, puis les affiche dans un dashboard interactif.

## Données du projet

Les prix des carburants proviennent de l'API open data [Prix des carburants en France – Flux instantané v2](https://data.economie.gouv.fr/explore/dataset/prix-des-carburants-en-france-flux-instantane-v2/api/), mise à jour toutes les 10 minutes.

## Pipeline du projet

```mermaid
flowchart LR
    A[API] -->|curl| B[Extraction]
    B -->|pandas| C[Nettoyage]
    C -->|pandas| D[Transformation]
    D -->|Streamlit| E[Dashboard]
```

## Structure du projet

```
├── 01-extract/
│   └── extract_data.sh
├── 02-clean/
│   └── clean_data.py
├── 03-transform/
│   └── transform_data.py
├── 04-dashboard/
│   ├── app.py
│   ├── data.py
│   ├── filters.py
│   ├── layout.py
│   ├── visuals.py
│   └── referentiels.py
├── data/
│   ├── raw/
│   ├── clean/
│   └── processed/
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── uv.lock
└── README.md
```

## Installation du projet

### Prérequis

- [Git](https://git-scm.com/)
- [Docker](https://www.docker.com/)

### Récupérer le projet

```sh
git clone https://github.com/<pseudo>/<depot>.git
cd <depot>
```

### Lancer l'application

```sh
./run.sh
```

### Accéder au dashboard

- **http://localhost:8501**

### Arrêter l'application

```sh
./stop.sh
```

## Auteurs

- **Louis MICHON**
- **Bilal MUHAMMAD**