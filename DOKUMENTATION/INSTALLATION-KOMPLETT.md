# SQL Adventure Game - Komplette Installation

## 🎮 Für technische Freunde die selbst bauen möchten

### Was Sie brauchen:
- Docker Desktop
- Git (optional)

### Installation:

#### Variante A: Mit Git
```bash
git clone [REPOSITORY_URL]
cd sql-lernen
docker-compose up --build -d
```

#### Variante B: ZIP-Datei entpacken
1. ZIP-Datei entpacken
2. Terminal/CMD im Ordner öffnen
3. Befehle ausführen:

```bash
# Windows
build-docker.bat

# PowerShell  
./build-docker.ps1

# Linux/Mac
make setup

# Docker Compose
docker-compose up --build -d
```

### 🎯 Spiel öffnen:
**http://localhost:5000**

### 📁 Wichtige Dateien:
- `app_final.py` - Haupt-Server
- `create_database.py` - Datenbank-Setup  
- `templates/game.html` - Spiel-Interface
- `Bilder/` - Alle Spielgrafiken
- `adventure.db` - SQLite-Datenbank

### 🔧 Anpassungen möglich:
- Neue Kapitel hinzufügen
- Datenbank erweitern
- Design ändern
- Neue Features implementieren
