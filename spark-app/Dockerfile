FROM python:3.11-slim

WORKDIR /app

# Installer les dépendances système
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copier le code
COPY spark_streaming.py .

# Installer les librairies Python nécessaires
RUN pip install --no-cache-dir \
    kafka-python \
    psycopg2-binary \
    pandas

CMD ["python", "spark_streaming.py"]
