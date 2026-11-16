FROM python:3.14-slim
COPY --from=ghcr.io/astral-sh/uv:0.13.7 /uv /uvx /bin/
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen
COPY . .
ENV PATH="/app/.venv/bin:$PATH"
EXPOSE 8501
CMD ["bash", "-c", "bash 01-extract/extract_data.sh && python 02-transform/transform_data.py && streamlit run 03-dashboard/app.py --server.address=0.0.0.0 --server.port=8501"]