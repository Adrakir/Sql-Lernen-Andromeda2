# SQL Adventure Game Collection 🎮

Eine Sammlung von **drei eigenständigen SQL-Lernspielen** für Schüler und SQL-Anfänger!

## 🎯 Übersicht der Spiele

### 🌸 Spiel 1: Maja & Sophie - Die ersten Schritte
- **Port:** 5001
- **Schwierigkeit:** ⭐ Anfänger
- **Kapitel:** 10
- **Zielgruppe:** SQL-Neulinge
- **Konzepte:** Grundlagen von SELECT, WHERE, ORDER BY

### 🧙‍♀️ Spiel 2: Maja & Sophie - Abenteuer im SQL-Wald
- **Port:** 5000
- **Schwierigkeit:** ⭐⭐⭐ Fortgeschritten
- **Kapitel:** 40
- **Zielgruppe:** Adventure-Fans
- **Konzepte:** Alle SQL-Befehle von SELECT bis DELETE

### 🚀 Spiel 3: Mission Andromeda - Das Echo der Zeit
- **Port:** 5002
- **Schwierigkeit:** ⭐⭐ Mittel
- **Kapitel:** 19
- **Zielgruppe:** Sci-Fi-Fans
- **Konzepte:** Moderne SQL mit Raumschiff-Datenbanken

## 🚀 Schnellstart

### Option 1: Hauptmenü (Empfohlen)
```bash
python main_menu.py
```
Öffne dann http://localhost:3000 im Browser für eine schöne Übersicht aller Spiele.

### Option 2: Einzelne Spiele direkt starten

**Spiel 1 - Anfänger:**
```bash
cd spiel1_maja_sophie
python app_spiel1.py
```
→ http://localhost:5001

**Spiel 2 - Hexe Wald:**
```bash
cd spiel2_hexe_wald
python app_spiel2.py
```
→ http://localhost:5000

**Spiel 3 - Mission Andromeda:**
```bash
python mission_andromeda.py
```
→ http://localhost:5002

## 📋 Systemanforderungen

- Python 3.8 oder höher
- Flask
- SQLite3 (bereits in Python enthalten)

### Installation
```bash
pip install -r requirements.txt
```

## 🎮 Spielbeschreibungen

### Spiel 1: Die ersten Schritte 🌸
Perfekt für **absolute SQL-Anfänger**! Maja und Sophie führen sanft in die Grundlagen ein.

**Lernziele:**
- SELECT-Abfragen verstehen
- WHERE-Bedingungen anwenden
- Einfache Filterung und Sortierung

**Features:**
- Einsteigerfreundliche Aufgaben
- Viele Hilfestellungen
- Klare, einfache Datenbank-Struktur

### Spiel 2: Abenteuer im SQL-Wald 🧙‍♀️
Das **Hauptspiel** mit klassischem Adventure-Feeling! 40 Kapitel voller Rätsel mit der Hexe Wibilia.

**Lernziele:**
- Alle SQL-Grundlagen (SELECT, WHERE, JOIN)
- Aggregatfunktionen (COUNT, SUM, AVG)
- Erweiterte Konzepte (Subqueries, UNION)
- Datenmanipulation (INSERT, UPDATE, DELETE)

**Features:**
- Point-and-Click Adventure-Interface
- Pixel-Art Atmosphäre
- Zertifikat am Ende
- Multiple Lösungswege

### Spiel 3: Mission Andromeda 🚀
Ein **Science-Fiction Abenteuer** mit moderner UI! Elara kämpft auf einem fremden Planeten ums Überleben.

**Lernziele:**
- SQL in realistischen Sci-Fi Szenarien
- Komplexe Datenbankstrukturen
- Fortgeschrittene Abfragen
- Datenanalyse und Reporting

**Features:**
- Modernes, responsives Design
- Skill-Tree System
- Profilbereich mit Fortschritt
- SQL-Übungskonsole
- 3-stufiges Hilfesystem

## 🛠️ Technische Details

### Projektstruktur
```
sql-lernen/
├── main_menu.py                    # Hauptmenü (Port 3000)
├── mission_andromeda.py            # Spiel 3 (Port 5002)
├── spiel1_maja_sophie/
│   └── app_spiel1.py              # Spiel 1 (Port 5001)
├── spiel2_hexe_wald/
│   └── app_spiel2.py              # Spiel 2 (Port 5000)
├── templates/                      # HTML-Templates
├── static/                         # CSS, JS, Assets
├── Bilder/                        # Bilder für Spiel 2
├── Bilder2/                       # Bilder für Spiel 1
├── Bilder3/                       # Bilder für Spiel 3
└── README_GAMES.md               # Diese Datei
```

### Datenbanken
Jedes Spiel hat seine **eigene SQLite-Datenbank**:
- `spiel1_adventure.db` - Einfache Struktur für Anfänger
- `spiel2_hexe_wald.db` - Komplexe Struktur für Adventure
- `andromeda.db` - Sci-Fi Datenbank mit Raumschiff-Daten

### Unabhängigkeit
- ✅ Alle Spiele laufen **komplett unabhängig** voneinander
- ✅ Eigene Datenbanken, eigene Assets, eigene Ports
- ✅ Keine Überschneidungen oder Konflikte
- ✅ Einzelne Spiele können separat deployed werden

## 🎓 Pädagogisches Konzept

### Progressionssystem
1. **Spiel 1** → Grundlagen lernen
2. **Spiel 2** → Alle Konzepte vertiefen
3. **Spiel 3** → Fortgeschrittene Anwendung

### Lernansatz
- **Storytelling-basiert:** Jede SQL-Abfrage ist Teil der Geschichte
- **Multiple Lösungen:** Kreativität wird gefördert und belohnt
- **Sofortiges Feedback:** Hilfen und Erklärungen bei jedem Schritt
- **Schrittweise Progression:** Aufbauende Schwierigkeit ohne Überforderung

## 🔧 Entwicklung & Debugging

### Logs anzeigen
Jedes Spiel zeigt beim Start wichtige Informationen:
- Server-URL und Port
- Datenbankstatus
- Feature-Übersicht

### Fehlerbehebung
1. **Port bereits belegt:** Ändere den Port in der entsprechenden app.py
2. **Datenbank-Fehler:** Lösche die .db-Datei, sie wird automatisch neu erstellt
3. **Template-Fehler:** Prüfe, ob alle HTML-Dateien im `templates/` Ordner sind

### Erweiterungen
- Neue Kapitel: Erweitere die STORY_DATA Dictionaries
- Neue Tabellen: Ergänze die `init_database()` Funktionen
- UI-Änderungen: Bearbeite die CSS-Dateien in `static/css/`

## 📞 Support

Bei Fragen oder Problemen:
1. Prüfe die Konsolen-Ausgabe beim Server-Start
2. Kontrolliere, ob alle Dependencies installiert sind
3. Stelle sicher, dass die Ports frei sind

---

**Viel Spaß beim SQL-Lernen! 🎉**
