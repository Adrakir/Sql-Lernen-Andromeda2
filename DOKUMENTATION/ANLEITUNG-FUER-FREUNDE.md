# SQL Adventure Game - Anleitung für Freunde

## 🎮 SQL Adventure Game - Einfache Installation

### Was Sie brauchen:
1. Docker Desktop installiert
2. Diese Datei: `sql-adventure-game.tar` (vom Freund erhalten)

### Installation (3 einfache Schritte):

#### Schritt 1: Docker Image laden
```bash
docker load -i sql-adventure-game.tar
```

#### Schritt 2: Spiel starten
```bash
docker run -d --name sql-adventure -p 5000:5000 sql-adventure-game
```

#### Schritt 3: Spiel öffnen
Öffne deinen Browser und gehe zu: **http://localhost:5000**

### 🎯 Das war's! Das Spiel läuft jetzt!

---

## 📋 Nützliche Befehle:

```bash
# Spiel stoppen
docker stop sql-adventure

# Spiel wieder starten
docker start sql-adventure

# Spiel komplett entfernen
docker stop sql-adventure
docker rm sql-adventure
docker rmi sql-adventure-game

# Status prüfen
docker ps
```

---

## 🐛 Falls Probleme auftreten:

### Port bereits belegt?
```bash
docker run -d --name sql-adventure -p 8080:5000 sql-adventure-game
# Dann: http://localhost:8080
```

### Container läuft nicht?
```bash
docker logs sql-adventure
```

---

## ❓ Fragen?
Frag einfach den Entwickler! 😊
