# SQL Adventure Game - Docker Deployment

Dieses Verzeichnis enthält alles, was Sie brauchen, um das SQL Adventure Game als Docker Container zu starten.

## 🚀 Schnellstart

### Option 1: Mit Build-Skript (Empfohlen)
```bash
# Windows Batch
build-docker.bat

# PowerShell
./build-docker.ps1
```

### Option 2: Mit Docker Compose
```bash
docker-compose up --build -d
```

### Option 3: Manuell
```bash
# Image erstellen
docker build -t sql-adventure-game .

# Container starten
docker run -d --name sql-adventure-game -p 5000:5000 sql-adventure-game
```

## 🎮 Game aufrufen

Nach dem Start ist das Spiel unter folgender URL verfügbar:
**http://localhost:5000**

## 📋 Docker Befehle

```bash
# Container Status prüfen
docker ps

# Container Logs anzeigen
docker logs sql-adventure-game

# Container stoppen
docker stop sql-adventure-game

# Container entfernen
docker rm sql-adventure-game

# Container neu starten
docker restart sql-adventure-game

# In Container einsteigen (Debugging)
docker exec -it sql-adventure-game /bin/bash
```

## 🗂️ Dateien

- `Dockerfile` - Container-Definition
- `docker-compose.yml` - Compose-Konfiguration
- `.dockerignore` - Ignorierte Dateien
- `build-docker.bat` - Windows Build-Skript
- `build-docker.ps1` - PowerShell Build-Skript

## 🔧 Konfiguration

### Ports
- **5000** - Web-Interface (HTTP)

### Volumes
- Die SQLite-Datenbank wird im Container erstellt
- Optional: Datenbank-Persistence mit Volume

### Umgebungsvariablen
- `FLASK_ENV=production`
- `PYTHONPATH=/app`

## 🐛 Troubleshooting

### Container startet nicht
```bash
# Logs prüfen
docker logs sql-adventure-game

# Image neu erstellen
docker build --no-cache -t sql-adventure-game .
```

### Port bereits belegt
```bash
# Anderen Port verwenden
docker run -d --name sql-adventure-game -p 8080:5000 sql-adventure-game
# Game dann unter http://localhost:8080
```

### Datenbank-Probleme
```bash
# Container neu erstellen (Datenbank wird neu angelegt)
docker stop sql-adventure-game
docker rm sql-adventure-game
docker run -d --name sql-adventure-game -p 5000:5000 sql-adventure-game
```

## 📦 Image-Info

- **Basis:** python:3.12-slim
- **Größe:** ~150MB
- **Architekturen:** amd64, arm64
- **Enthält:** Python, SQLite, Flask, Game-Code, Datenbank

## 🚀 Produktionshinweise

Für Produktionsumgebungen:
1. Reverse Proxy (nginx/Apache) verwenden
2. HTTPS konfigurieren
3. Umgebungsvariablen für Sicherheit setzen
4. Container-Orchestrierung (Docker Swarm/Kubernetes) verwenden
5. Monitoring und Logging einrichten
