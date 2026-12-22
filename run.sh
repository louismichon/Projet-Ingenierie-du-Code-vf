#!/bin/bash
set -e

URL="http://localhost:8501"

if ! command -v docker > /dev/null; then
    echo "Docker n'est pas installé : https://docs.docker.com/get-docker/"
    exit 1
fi

if ! docker info > /dev/null 2>&1; then
    echo "Docker n'est pas démarré : ouvrez Docker Desktop, puis relancez : bash run.sh"
    exit 1
fi

echo "Démarrage en cours, le navigateur s'ouvrira tout seul (quelques minutes la première fois)"

# --wait : attend que le dashboard réponde (voir healthcheck dans docker-compose.yml)
if ! docker compose build --quiet || ! docker compose up -d --wait; then
    echo "Le démarrage a échoué, voici le détail :"
    docker compose logs --tail 40
    exit 1
fi

echo "Application lancée : $URL"

# Ouvre le navigateur : Windows, puis macOS, puis Linux
if command -v explorer.exe > /dev/null; then
    explorer.exe "$URL" || true
elif [ "$(uname)" = "Darwin" ]; then
    open "$URL" || true
elif command -v xdg-open > /dev/null; then
    xdg-open "$URL" > /dev/null 2>&1 || true
else
    echo "Ouvrez cette adresse dans votre navigateur"
fi

echo "Pour arrêter l'application : bash stop.sh"