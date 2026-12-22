#!/bin/sh
set -e

URL="https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/prix-des-carburants-en-france-flux-instantane-v2/exports/csv"
FICHIER="data/raw/prix_bruts_$(date +%F).csv"

mkdir -p data/raw
curl --fail --compressed --max-time 60 --retry 3 --retry-delay 3 --retry-all-errors -o "$FICHIER" "$URL"

echo "Fichier enregistré : $FICHIER"