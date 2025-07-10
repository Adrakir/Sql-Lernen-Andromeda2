# 🚀 Mission Andromeda - Das Echo der Zeit

Ein **Science-Fiction SQL-Lernspiel** für fortgeschrittene Anfänger und Mittelstufenschüler.

## 🌌 Die Geschichte

**Protagonistin:** Elara Renner, 15-jährige Kadettin  
**Setting:** Fremder Planet Andromeda-7 nach Raumschiff-Absturz  
**Mission:** Überleben durch geschickte SQL-Datenbankabfragen

Nach einem mysteriösen Vorfall ist das Forschungsschiff "Pioneer" auf dem unbekannten Planeten Andromeda-7 abgestürzt. Elara Renner, eine junge Kadettin, muss die Bordcomputer durch SQL-Befehle kontrollieren, um die Crew zu retten und das Geheimnis des Planeten zu lüften.

## 🎮 Gameplay

### 🎯 Spielkonzept
- **19 spannende Kapitel** mit fortschreitender Schwierigkeit
- **Science-Fiction Setting** mit Raumschiffen, Aliens und Technologie
- **Realistische Datenbanken** - Crew, Systeme, Planeten, Ressourcen
- **Überlebenselemente** - Energie, Sauerstoff, Nahrung verwalten

### 🛸 Thematische Datenbanken
- **`crew`** - Besatzungsmitglieder und ihre Spezialisierungen
- **`systeme`** - Schiffssysteme und ihr Status
- **`planeten`** - Erforschte Welten und ihre Eigenschaften
- **`missionen`** - Expeditionen und Erkundungsaufträge
- **`ressourcen`** - Überlebensnotwendige Materialien
- **`signale`** - Mysteriöse Kommunikation aus dem All

## 🚀 Schnellstart

### 1. Spiel starten
```bash
python mission_andromeda.py
```

### 2. Browser öffnen
```
http://localhost:5002
```

### 3. Das Abenteuer beginnt!
Das Spiel startet automatisch mit Kapitel 1: "Notlandung auf Andromeda-7"

## 📊 SQL-Konzepte nach Kapiteln

### 🔰 Grundlagen (Kapitel 1-6)
- **SELECT, FROM, WHERE** - Basisdatenabfragen
- **AND, OR** - Logische Verknüpfungen
- **ORDER BY, LIMIT** - Sortierung und Begrenzung

### 🔍 Datenanalyse (Kapitel 7-12)
- **COUNT, SUM, AVG** - Aggregatfunktionen
- **GROUP BY** - Datengruppierung
- **DISTINCT** - Eindeutige Werte

### 🔗 Erweiterte Abfragen (Kapitel 13-19)
- **JOIN** - Tabellen verknüpfen
- **HAVING** - Gruppierte Daten filtern
- **Subqueries** - Verschachtelte Abfragen

## 🎭 Charaktere

### 👩‍🚀 Elara Renner (Protagonistin)
- **Alter:** 15 Jahre
- **Rang:** Kadettin
- **Spezialisierung:** Datenanalytik und Systemtechnik
- **Besonderheit:** Kann durch SQL-Befehle mit dem Bordcomputer kommunizieren

### 🤖 ARIA (KI-Assistent)
- **Funktion:** Bordcomputer des Pioneer
- **Persönlichkeit:** Hilfsbereit, aber manchmal sarkastisch
- **Aufgabe:** Führt Elaras SQL-Befehle aus und gibt Feedback

### 👨‍🚀 Weitere Crew-Mitglieder
- **Commander Sarah Chen** - Schiffskommandantin
- **Dr. Marcus Webb** - Wissenschaftsoffizier
- **Lieutenant Torres** - Sicherheitschef
- **Ingenieur Kim** - Technischer Spezialist

## 🌍 Das Andromeda-7 System

### 🪐 Planeten-Eigenschaften
- **Atmosphäre:** 78% Stickstoff, 21% Sauerstoff, 1% Edelgase
- **Gravitation:** 0.9 G (erdähnlich)
- **Temperatur:** -15°C bis +25°C
- **Besonderheiten:** Mysteriöse Energiesignale aus dem Planetenkern

### 🛸 Das Raumschiff Pioneer
- **Klasse:** Forschungsschiff der Odyssey-Klasse
- **Besatzung:** 47 Personen
- **Mission:** Erforschung des Andromeda-Systems
- **Status:** Nach Absturz teilweise funktionsfähig

## 🎯 Lernziele

### 📈 Technische Kompetenzen
- **SQL-Grundlagen** sicher anwenden
- **Datenbanken verstehen** und navigieren
- **Problemlösung** durch systematische Datenanalyse
- **Logisches Denken** in komplexen Situationen

### 🧠 Pädagogische Ziele
- **MINT-Interesse** fördern durch Science-Fiction
- **Abstraktes Denken** entwickeln
- **Systematisches Vorgehen** bei Problemlösung
- **Technologie-Verständnis** aufbauen

## 🎨 Visuelle Gestaltung

### 🌌 Art Direction
- **Futuristisches UI-Design** mit holografischen Elementen
- **Dunkle Weltraum-Ästhetik** mit blauen und grünen Akzenten
- **Sci-Fi Sounddesign** (geplant)
- **Immersive Atmosphäre** durch detaillierte Beschreibungen

### 💻 Interface-Elemente
- **Holographische Datenbanktabellen**
- **Raumschiff-Computer-Ästhetik**
- **Fortschrittsanzeige** für Systemreparaturen
- **Echtzeit-Statusanzeigen** für Ressourcen

## 🛠️ Technische Details

### 🐍 Backend
- **Framework:** Python Flask
- **Datenbank:** SQLite (andromeda.db)
- **Port:** 5002
- **Templates:** HTML5 mit Jinja2

### 🌐 Frontend
- **UI:** Responsive HTML5/CSS3
- **Interaktion:** Vanilla JavaScript
- **Design:** Science-Fiction Theme
- **Kompatibilität:** Moderne Browser

### 📊 Datenbank-Schema
```sql
-- Beispiel der Crew-Tabelle
CREATE TABLE crew (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    rang TEXT,
    spezialisierung TEXT,
    erfahrung INTEGER,
    status TEXT DEFAULT 'aktiv',
    standort TEXT DEFAULT 'Pioneer'
);
```

## 🔧 Entwicklung & Wartung

### 📝 Logging
Das Spiel protokolliert alle SQL-Abfragen für Lernanalysen:
```
[2025-07-01 12:30:15] Kapitel 3: SELECT name FROM crew WHERE rang = 'Commander'
[2025-07-01 12:31:02] Kapitel 3: ✅ Erfolgreich - 1 Ergebnis gefunden
```

### 🧪 Testing
```bash
# Datenbank-Integrität prüfen
python test_andromeda.py

# Alle Kapitel durchlaufen
python -c "import mission_andromeda; mission_andromeda.test_all_chapters()"
```

### 🔄 Updates
Das Spiel wird regelmäßig aktualisiert mit:
- **Neuen Kapiteln** basierend auf Spieler-Feedback
- **Erweiterten SQL-Konzepten** für Fortgeschrittene
- **Verbesserte Storytelling-Elemente**

## 🎓 Für Lehrkräfte

### 📚 Unterrichtsintegration
- **Dauer:** 2-3 Schulstunden (je nach Vorerfahrung)
- **Zielgruppe:** 14-18 Jahre, Mittelstufenschüler
- **Fächer:** Informatik, MINT, Digitale Bildung
- **Vorkenntnisse:** Grundlagen der Programmierung hilfreich

### 📋 Bewertungsmöglichkeiten
- **Fortschritt** durch Kapitel-Completion
- **SQL-Effizienz** durch optimale Lösungen
- **Problemlösungs-Kompetenz** durch alternative Ansätze
- **Kreativität** bei multiplen Lösungswegen

## 🌟 Besondere Features

### 🏆 Achievements
- **"Erster Kontakt"** - Erstes Kapitel abgeschlossen
- **"Datendetektiv"** - Komplexe JOIN-Abfrage gelöst
- **"Systemrettung"** - Kritisches Schiffssystem repariert
- **"Planetenforscher"** - Alle Planeten-Daten analysiert

### 🎮 Easter Eggs
- **Science-Fiction Referenzen** zu bekannten Filmen/Büchern
- **Versteckte Datenbank-Einträge** für neugierige Spieler
- **Bonus-Kapitel** für besonders engagierte Lernende

## 🚀 Zukunftspläne

### 📈 Geplante Features
- **Mehrspieler-Modus** für Klassenaktivitäten
- **Erweiterte Grafiken** und Animationen
- **Sprachausgabe** für Charakterdialoge
- **Mobile App** für Tablets

### 🌌 Story-Erweiterungen
- **Mission Andromeda II:** Rückkehr zur Erde
- **Spin-offs** mit anderen Charakteren
- **Community-Kapitel** von Spielern erstellt

---

## 📞 Support & Community

**Entwickler-Kontakt:** Über das Hauptprojekt  
**Bug-Reports:** Direkt im Code-Repository  
**Feature-Requests:** Community-Diskussionen erwünscht

**🌟 Viel Spaß beim SQL-Lernen im Weltall! 🚀**
