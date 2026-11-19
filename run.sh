#!/bin/sh
set -e

if ! command -v docker > /dev/null; then
    echo "Docker n'est pas installé : https://docs.docker.com/get-docker/"
    exit 1
fi

docker compose up -d --build

echo "Application lancée : http://localhost:8501"