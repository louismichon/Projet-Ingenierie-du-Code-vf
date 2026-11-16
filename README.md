# Dashboard des prix des carburants en France métropolitaine

## Présentation du projet

Ce projet permet aux automobilistes de comparer rapidement les prix des carburants et de les aider à faire le plein au meilleur prix. Elle récupère les prix en temps réel depuis une API open data, les transforme, puis les affiche dans un dashboard interactif.

## Données du projet

Les prix des carburants proviennent de l'API open data [Prix des carburants en France – Flux instantané v2](https://data.economie.gouv.fr/explore/dataset/prix-des-carburants-en-france-flux-instantane-v2/api/), mise à jour toutes les 10 minutes.

## Pipline du projet

```mermaid
flowchart LR
    A[API] --> B[Extraction]
    B --> C[Transformation]
    C --> D[Dashboard]
```

## Structure du projet

```
├── 01-extract/
│   └── extract_data.sh        
├── 02-transform/
│   └── transform_data.py      
├── 03-dashboard/
│   ├── app.py                 
│   ├── data.py                
│   ├── filters.py             
│   ├── layout.py              
│   ├── visuals.py             
│   └── referentiels.py        
├── data/                      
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

```bash
git clone https://github.com/<pseudo>/<depot>.git
cd <depot>
```

### Lancer l'application

```bash
docker compose up -d --build
```

### Arrêter l'application

```bash
docker compose down
```

### Accéder au projet

- **http://localhost:8501**

## Auteurs

- **Louis MICHON**
- **Bilal MUHAMMAD**