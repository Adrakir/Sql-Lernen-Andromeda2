# 🚀 SQL-Adventure: Mission Andromeda - Rückflug ins Leben

Ein fortgeschrittenes SQL-Lernspiel für Schüler ab der 10. Klasse und Auszubildende.

## 📖 Story

Nach einem katastrophalen Raumschiffabsturz erwacht der 17-jährige **Lio** auf einem fremden Planeten. Nur ein beschädigtes Tablet mit Zugang zur Bordcomputer-Datenbank funktioniert noch. Seine Mission: **Überleben, das Raumschiff reparieren und den Heimweg zur Erde finden** – ausschließlich durch SQL-Kommandos.

## 🎯 Zielgruppe

- **Schüler ab der 10. Klasse** (Informatik, Technik)
- **Auszubildende** (Fachinformatik, Daten- und Prozessanalyse)
- **Fortgeschrittene SQL-Lerner**
- **Studierende** der Informatik und verwandter Bereiche

## 🎮 Spielfeatures

### 30 Spannende Kapitel
Von grundlegenden SELECT-Abfragen bis zu komplexen rekursiven Queries. Jedes Kapitel bringt Lio seinem Ziel näher.

### Fortgeschrittene SQL-Techniken
- **Grundlagen**: SELECT, WHERE, ORDER BY, LIMIT
- **Verknüpfungen**: JOIN, LEFT JOIN, RIGHT JOIN
- **Aggregation**: GROUP BY, HAVING, COUNT, SUM, AVG
- **Erweitert**: CASE, UPDATE, DELETE, INSERT
- **Profi**: Subqueries, CTEs, Window Functions
- **Expert**: Recursive CTEs, Complex Joins

### Realistische Datenbanken
- Systemlogs und Fehlermeldungen
- Inventar- und Ressourcenverwaltung
- Sensordaten und Messungen
- Kommunikationsprotokolle
- Navigationsdaten

### Schwierigkeitssteigerung
- **Level 1**: Anfänger (Kapitel 1-7)
- **Level 2**: Fortgeschritten (Kapitel 8-20)
- **Level 3**: Experte (Kapitel 21-30)

## 🚀 Installation und Start

### Voraussetzungen
```bash
# Python 3.7+
python --version

# Flask installieren
pip install flask
```

### Spiel starten
```bash
# Einfacher Start
python start_andromeda.py

# Oder direkt die App starten
python app_andromeda.py
```

### Im Browser öffnen
```
http://localhost:5000
```

## 📚 Kapitelübersicht

| Kapitel | Titel | SQL-Techniken | Schwierigkeit |
|---------|-------|---------------|---------------|
| 1 | Systemabsturz analysieren | SELECT, WHERE | ⭐ |
| 2 | Energiecheck | ORDER BY, LIMIT | ⭐ |
| 3 | Wasservorkommen finden | BETWEEN, WHERE | ⭐ |
| 4 | Notnahrung erkennen | JOIN, WHERE | ⭐⭐ |
| 5 | Nährwertberechnung | SUM, GROUP BY | ⭐⭐ |
| 6 | Giftpflanzen filtern | NOT IN, EXISTS | ⭐⭐ |
| 7 | Nahrung priorisieren | ORDER BY, LIMIT | ⭐⭐ |
| 8 | Inventar sichten | DISTINCT, COUNT | ⭐⭐ |
| 9 | Ersatzteilliste erstellen | GROUP BY, COUNT | ⭐⭐⭐ |
| 10 | Fehler lokalisieren | CASE, UPDATE | ⭐⭐⭐ |
| ... | ... | ... | ... |
| 30 | Startfreigabe | Komplexabfrage | ⭐⭐⭐ |

## 🎯 Lernziele

### Fachkompetenzen
- **Strukturierte Datenabfrage** mit SQL (CRUD-Operationen)
- **Joins und Verknüpfungen** zwischen Tabellen
- **Aggregatfunktionen** und Gruppierungen
- **Bedingte Abfragen** und Filterung
- **Datenmanipulation** (INSERT, UPDATE, DELETE)
- **Fortgeschrittene Konzepte** (Subqueries, CTEs)

### Methodenkompetenzen
- **Problemlösung** durch systematische Analyse
- **Debugging** von SQL-Abfragen
- **Optimierung** von Datenbankabfragen
- **Dokumentation** von Lösungsansätzen

### Sozialkompetenzen
- **Teamarbeit** durch gemeinsames Lösen von Aufgaben
- **Kommunikation** über technische Inhalte
- **Präsentation** von Lösungsstrategien

## 🛠️ Technische Details

### Technologie-Stack
- **Backend**: Python Flask
- **Datenbank**: SQLite
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Modern CSS mit Sci-Fi-Theme

### Datenbankstruktur
```sql
-- Beispiel: Systemlogs
CREATE TABLE system_logs (
    id INTEGER PRIMARY KEY,
    timestamp TEXT,
    subsystem TEXT,
    log_level TEXT,
    message TEXT
);

-- Beispiel: Energiequellen
CREATE TABLE power_sources (
    id INTEGER PRIMARY KEY,
    source_name TEXT,
    status TEXT,
    output_kw INTEGER
);
```

### Sicherheitsfeatures
- **Parametrisierte Abfragen** gegen SQL-Injection
- **Read-Only Modus** für Spieldaten
- **Validierung** aller Benutzereingaben
- **Sichere Session-Verwaltung**

## 🎨 Design und Benutzerführung

### Visuelles Design
- **Sci-Fi-Ästhetik** mit Grün-Cyan-Farbschema
- **Sternenfeld-Animation** für Atmosphäre
- **Responsive Design** für alle Bildschirmgrößen
- **Accessibility** mit guter Kontrastverhältnissen

### Benutzerfreundlichkeit
- **Intuitive Navigation** zwischen Kapiteln
- **Hilfe-System** mit Tipps und Erklärungen
- **Fortschrittsanzeige** mit Statistiken
- **Datenbank-Explorer** zum Erkunden der Tabellen

## 📊 Bewertung und Fortschritt

### Punktesystem
- **10 Punkte** pro erfolgreich gelöstem Kapitel
- **Bonus-Punkte** für besonders elegante Lösungen
- **Achievements** für Meilensteine

### Fortschrittsverfolgung
- **Kapitel-Status**: Abgeschlossen, Aktuell, Gesperrt
- **Gesamtfortschritt** in Prozent
- **Spielzeit** und letzte Aktivität
- **Statistiken** über gelöste Aufgaben

## 🏆 Achievements

- 🔍 **Erste Schritte**: Erstes Kapitel abgeschlossen
- ⚡ **Energiemeister**: 5 Kapitel abgeschlossen
- 🌱 **Überlebenskünstler**: 10 Kapitel abgeschlossen
- 🔧 **Reparaturexperte**: 15 Kapitel abgeschlossen
- 🚀 **Startbereit**: 25 Kapitel abgeschlossen
- 🏠 **Heimkehr**: Mission vollständig abgeschlossen
- 💯 **Punktesammler**: 100 Punkte erreicht
- 🌟 **SQL-Meister**: 300 Punkte erreicht

## 🎓 Einsatz im Unterricht

### Unterrichtsformen
- **Einzelarbeit**: Selbstständiges Lernen und Entdecken
- **Partnerarbeit**: Gemeinsames Problemlösen
- **Gruppenarbeit**: Diskussion verschiedener Lösungsansätze
- **Plenum**: Präsentation und Reflexion

### Differenzierung
- **Grundniveau**: Kapitel 1-10 mit Hilfestellungen
- **Erweitertes Niveau**: Kapitel 11-25 eigenständig
- **Experteniveau**: Kapitel 26-30 mit eigenen Optimierungen

### Leistungsbewertung
- **Prozessbewertung**: Lösungsweg und Dokumentation
- **Produktbewertung**: Funktionalität der SQL-Abfragen
- **Präsentation**: Erklärung der Lösungsstrategien

## 🤝 Beitragen und Entwicklung

### Weitere Entwicklung
Das Spiel kann erweitert werden um:
- Zusätzliche Kapitel und Szenarien
- Multiplayer-Funktionen
- Erweiterte Datenbank-Systeme (PostgreSQL, MySQL)
- Integration in Lernmanagementsysteme

### Feedback
Feedback und Verbesserungsvorschläge sind willkommen!

## 🔧 Spielmechanik & Betrieb

### Offline spielbar
Das Spiel benötigt **keine Internetverbindung**: Alle Bilder, Styles und Skripte werden lokal ausgeliefert, die Daten liegen in einer lokalen SQLite-Datenbank (`andromeda.db`).

### Kapitel-Freischaltung
Spieler können nur Kapitel bis zu ihrem aktuellen Fortschritt öffnen. Der Versuch, ein gesperrtes Kapitel aufzurufen, leitet automatisch zum aktuellen Kapitel weiter.

### Lösungshilfe
Nach **3 Fehlversuchen** in einem Kapitel erscheint der Button „🔓 Lösung anzeigen".

### Entwicklermodus
Start mit der Umgebungsvariable `ANDROMEDA_DEV=1`:

```powershell
# Windows PowerShell
$env:ANDROMEDA_DEV = '1'; python start_andromeda.py
```

```bash
# Linux/Mac
ANDROMEDA_DEV=1 python start_andromeda.py
```

Im Entwicklermodus gilt:
- **Alle 30 Kapitel sind frei aufrufbar** (für Spieler bleibt die Sperre aktiv)
- Musterlösungen sind sofort einsehbar
- Auf der Fortschrittsseite gibt es „🛠️ Spiel zurücksetzen" (setzt alle Spielstände und Tabellen auf den Ausgangszustand)

### Server-Start
- Lokal: `python start_andromeda.py` oder `python app_andromeda.py` → http://localhost:5000
- Docker: `docker-compose up --build -d` → http://localhost:5000 (nutzt den Produktionsserver *waitress*; die Datenbank liegt im benannten Volume `andromeda-data` und überlebt Container-Neustarts)

### Öffentlich online spielen
Das Spiel kann über Render bereitgestellt werden. Das Repository enthält dafür eine `render.yaml`-Konfiguration. Nach dem Verbinden des GitHub-Repositories mit Render wird eine öffentliche `onrender.com`-Adresse bereitgestellt.

Der kostenlose Render-Dienst verwendet ein flüchtiges Dateisystem. Deshalb können Spielstände nach Neustarts, Deployments oder einem Aufwachen aus dem Ruhezustand verloren gehen. Für dauerhaft gespeicherte Spielstände ist ein kostenpflichtiger Dienst mit persistentem Speicher erforderlich.

### Tests
Die automatische Testsuite prüft Kapitel-Lösungen, Kapitelsperre, Fehlversuchs-Logik, SQL-Schutz, Mutations-Kapitel und den Entwicklermodus – mit einer eigenen Wegwerf-Datenbank, echte Spielstände bleiben unberührt:

```bash
python tests.py
```

## 📝 Lizenz

Dieses Projekt ist für Bildungszwecke entwickelt und kann frei in Schulen und Ausbildungseinrichtungen verwendet werden.

---

**Viel Erfolg bei der Mission zurück zur Erde! 🌍**
