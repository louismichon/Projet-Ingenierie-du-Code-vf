FROM python:3.14.4-slim
COPY --from=ghcr.io/astral-sh/uv:0.13.7 /uv /uvx /bin/
ENV UV_PYTHON_DOWNLOADS=never
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen
COPY . .
RUN sed -i 's/\r$//' 01-extract/extract_data.sh
ENV PATH="/app/.venv/bin:$PATH"
EXPOSE 8501
CMD ["sh", "-c", "{ sh 01-extract/extract_data.sh && python 02-clean/clean_data.py && python 03-transform/transform_data.py; } || { echo 'Mise à jour impossible, utilisation des dernières données' && ls data/processed/*.csv; } && streamlit run 04-dashboard/app.py --server.address=0.0.0.0 --server.port=8501"]