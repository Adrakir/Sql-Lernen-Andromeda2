# 🎮 SQL-Lernspiele Projekt - Übersicht

## 📁 Aktuelle Struktur (Stand: 1. Juli 2025)

### ✅ FUNKTIONSFÄHIGE SPIELE

#### 🌸 Spiel 1: Maja & Sophie - SQL-Wald (40 Kapitel)
- **Status**: ✅ LÄUFT PERFEKT
- **Datei**: `app_final.py` 
- **Port**: 5000
- **Templates**: `templates/index.html`, `templates/game.html`
- **Bilder**: `Bilder/` (Bild1.png - Bild40.png + Charaktere)
- **Datenbank**: `adventure.db`
- **Start**: `python app_final.py`
- **URL**: http://localhost:5000

#### 🚀 Spiel 3: Mission Andromeda - Das Echo der Zeit (19 Kapitel) 
- **Status**: ✅ LÄUFT PERFEKT
- **Datei**: `mission_andromeda.py`
- **Port**: 5002  
- **Templates**: `templates/andromeda_index.html`, `templates/andromeda_game.html`
- **Bilder**: `Bilder3/` 
- **Datenbank**: `andromeda.db`
- **Start**: `python mission_andromeda.py`
- **URL**: http://localhost:5002

### 🔄 GEPLANT

#### 🧙‍♀️ Spiel 2: [Noch zu implementieren]
- **Status**: ⏳ AUF ANDEREM PC
- **Bilder**: `Bilder2/` (bereit)
- **Port**: 5001 (reserviert)

## 🗂️ ORDNER-BEDEUTUNG

```
📁 Arbeitsverzeichnis (Hauptordner)
├── app_final.py           ← SPIEL 1 (Maja & Sophie)
├── mission_andromeda.py   ← SPIEL 3 (Andromeda)
├── templates/             ← Templates für alle Spiele
├── static/               ← CSS/JS für alle Spiele
├── Bilder/               ← Bilder für Spiel 1
├── Bilder2/              ← Bilder für Spiel 2 (bereit)
├── Bilder3/              ← Bilder für Spiel 3
├── adventure.db          ← Datenbank Spiel 1
├── andromeda.db          ← Datenbank Spiel 3
└── archiv/               ← Alte/experimentelle Dateien
```

## 🚀 SCHNELLSTART

```bash
# Spiel 1 starten (Maja & Sophie)
python app_final.py
→ http://localhost:5000

# Spiel 3 starten (Andromeda) 
python mission_andromeda.py
→ http://localhost:5002
```

## 🧹 AUFRÄUMEN DURCHGEFÜHRT

- ✅ Ordner `spiel2_hexe_wald` → Kann gelöscht werden (war Duplikat)
- ✅ Alte Dateien in `archiv/` verschoben
- ✅ Klare Dokumentation erstellt
- ✅ Funktionale Spiele identifiziert

## 🎯 NÄCHSTE SCHRITTE

1. **Spiel 2 implementieren** (wenn von anderem PC geholt)
2. **Docker-Setup** optional reaktivieren
3. **Hauptmenü** erstellen für alle 3 Spiele
