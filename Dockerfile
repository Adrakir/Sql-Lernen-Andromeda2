# SQL Adventure Game - Docker Container
# Basis-Image mit Python 3.12
FROM python:3.12-slim

# Arbeitsverzeichnis im Container setzen
WORKDIR /app

# System-Pakete aktualisieren, sqlite3 und curl (für Healthcheck) installieren
RUN apt-get update && apt-get install -y \
    sqlite3 \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Python-Dependencies kopieren und installieren
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Anwendungscode kopieren
COPY . .

# Port 5000 freigeben
EXPOSE 5000

# Umgebungsvariablen setzen
ENV FLASK_APP=app_andromeda.py
ENV FLASK_ENV=production
ENV FLASK_RUN_HOST=0.0.0.0
ENV PYTHONPATH=/app
# Datenbank liegt in einem Volume, damit Spielstände Container-Neustarts überleben
ENV ANDROMEDA_DB=/data/andromeda.db
RUN mkdir -p /data
VOLUME /data

# Gesundheitscheck hinzufügen
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:5000/ || exit 1

# Anwendung starten
CMD ["python", "app_andromeda.py"]
