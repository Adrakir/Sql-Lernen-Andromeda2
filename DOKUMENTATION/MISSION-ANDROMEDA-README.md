# Mission Andromeda - Das Echo der Zeit

Ein interaktives SQL-Lernspiel für Schüler mit Science-Fiction-Setting.

## 🚀 Über das Spiel

**Mission Andromeda** ist ein bildungsbasiertes SQL-Adventure, bei dem die Spieler als Astro-Archäologin Elara die Geheimnisse einer verschwundenen Zivilisation in der Andromeda-Galaxis entschlüsseln. Durch das Lösen von SQL-Rätseln steuern die Spieler das Raumschiff "Zeitenwanderer" und analysieren mysteriöse Signale aus dem Weltraum.

### 🌟 Hauptmerkmale

- **40 spannende Kapitel** mit progressiv steigender Schwierigkeit
- **Moderne Science-Fiction-Story** mit Elara als Protagonistin
- **Interaktives SQL-Terminal** mit Syntax-Highlighting
- **Sofortiges Feedback** und hilfreiche Tipps
- **Futuristisches UI-Design** mit Weltraum-Animationen
- **Mehrere Lösungswege** für jede Aufgabe

### 🎯 Lernziele

Das Spiel vermittelt folgende SQL-Konzepte:
- Grundlegende SELECT-Abfragen
- WHERE-Bedingungen und Filterung
- ORDER BY und Sortierung
- Aggregatfunktionen (COUNT, SUM, AVG)
- GROUP BY und HAVING
- JOIN-Operationen
- Subqueries und fortgeschrittene Techniken

## 🛠️ Installation und Start

### Voraussetzungen
- Python 3.8 oder höher
- Flask
- SQLite3

### Schnellstart

1. **Repository klonen oder Dateien herunterladen**
   ```bash
   git clone <repository-url>
   cd sql-lernen
   ```

2. **Abhängigkeiten installieren**
   ```bash
   pip install -r requirements.txt
   ```

3. **Mission Andromeda starten**
   ```bash
   python mission_andromeda.py
   ```

4. **Browser öffnen**
   - Navigiere zu: `http://localhost:5000/andromeda`
   - Klicke auf "Mission starten"

### Alternative: VS Code Task verwenden
```bash
# Im VS Code Terminal:
Ctrl+Shift+P → "Tasks: Run Task" → "SQL Adventure starten"
```

## 🎮 Spielanleitung

### Story
Du bist Elara, eine brillante Astro-Archäologin, die mit dem Raumschiff "Zeitenwanderer" in die Andromeda-Galaxis gereist ist. Deine Mission: Entschlüssele die Geheimnisse einer längst verschwundenen außerirdischen Zivilisation durch die Analyse mysteriöser Signale und Datenbanken.

### Gameplay
1. **Kapitel lesen**: Jedes Kapitel beginnt mit einer Story-Sequenz
2. **Aufgabe verstehen**: Die Mission wird im rechten Panel erklärt
3. **SQL schreiben**: Verwende das Terminal um SQL-Abfragen zu erstellen
4. **Ausführen**: Teste deine Lösung und erhalte sofortiges Feedback
5. **Weiter**: Nach erfolgreicher Lösung zum nächsten Kapitel

### Tastenkürzel
- `Ctrl/Cmd + Enter`: SQL-Abfrage ausführen
- `Escape`: Modals schließen
- `F1`: Hilfe anzeigen

### Verfügbare Tabellen

#### `crew` - Raumschiff-Besatzung
- `id`: Eindeutige ID
- `name`: Name des Crew-Mitglieds
- `rang`: Position/Rang
- `spezialisierung`: Fachgebiet
- `erfahrung`: Jahre Erfahrung
- `heimatplanet`: Herkunftsplanet

#### `systeme` - Schiffssysteme
- `id`: System-ID
- `name`: Systemname
- `status`: Aktueller Status
- `effizienz`: Effizienz in %
- `energieverbrauch`: kW/h
- `prioritaet`: Wichtigkeit (1-10)

#### `ressourcen` - Verfügbare Rohstoffe
- `id`: Ressourcen-ID
- `name`: Ressourcenname
- `menge`: Verfügbare Menge
- `einheit`: Maßeinheit
- `wert_pro_einheit`: Wert in Credits

#### `planeten` - Entdeckte Planeten
- `id`: Planeten-ID
- `name`: Planetenname
- `entfernung`: Entfernung in Lichtjahren
- `atmosphaere`: Atmosphären-Zusammensetzung
- `temperatur`: Durchschnittstemperatur
- `bewertung`: Bewertung für Bewohnbarkeit

#### `signale` - Empfangene Signale
- `id`: Signal-ID
- `quelle`: Ursprung des Signals
- `frequenz`: Frequenz in MHz
- `staerke`: Signalstärke in dB
- `zeitstempel`: Empfangszeitpunkt

## 🎨 Technische Details

### Architektur
- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Datenbank**: SQLite3
- **Design**: Responsive, Mobile-First

### Sicherheit
- SQL-Injection-Schutz durch Parameterisierung
- Eingabe-Validierung und Sanitization
- Sichere Dateipfad-Behandlung
- Error-Handling mit Logging

### Browser-Kompatibilität
- Chrome 80+
- Firefox 75+
- Safari 13+
- Edge 80+

## 📁 Dateistruktur

```
mission_andromeda.py          # Haupt-Backend (Flask-App)
templates/
  ├── andromeda_index.html    # Startseite
  └── andromeda_game.html     # Spiel-Interface
static/
  ├── css/
  │   └── andromeda_style.css # Spiel-Styling
  └── js/
      └── andromeda_game.js   # Frontend-Logik
Bilder3/                      # Science-Fiction Assets
  ├── Elara.png              # Charakterportrait
  ├── Bild1.png - Bild40.png # Kapitelbilder
  └── README.md              # Bildspezifikationen
```

## 🔧 Entwicklung und Anpassung

### Neue Kapitel hinzufügen
Erweitere das `STORY_DATA` Dictionary in `mission_andromeda.py`:

```python
STORY_DATA = {
    # ... bestehende Kapitel ...
    41: {
        'title': 'Neues Kapitel',
        'story': 'Deine Story hier...',
        'task': 'SQL-Aufgabe beschreiben',
        'hint': 'Hilfreicher Tipp',
        'image': 'Bild41.png',
        'expected_result': 'erwartetes_ergebnis'
    }
}
```

### Design anpassen
- **Farben**: Bearbeite CSS-Variablen in `andromeda_style.css`
- **Animationen**: Anpassung der `@keyframes` Definitionen
- **Layout**: Grid/Flexbox-Strukturen im CSS

### Datenbank erweitern
```python
def create_tables():
    # Neue Tabelle hinzufügen
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS neue_tabelle (
            id INTEGER PRIMARY KEY,
            spalte1 TEXT,
            spalte2 INTEGER
        )
    ''')
```

## 🐛 Troubleshooting

### Häufige Probleme

**Problem**: Spiel lädt nicht / Bilder fehlen
```bash
# Lösung: Bilder-Verzeichnis prüfen
ls -la Bilder3/
# Oder Platzhalter-Bilder erstellen
```

**Problem**: SQL-Abfragen funktionieren nicht
```bash
# Lösung: Datenbank neu initialisieren
rm andromeda.db  # Vorsicht: Löscht alle Daten!
python mission_andromeda.py
```

**Problem**: Port bereits in Verwendung
```python
# In mission_andromeda.py ändern:
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Anderen Port verwenden
```

### Logs prüfen
```bash
# Flask-Server starten mit Debug-Modus
python mission_andromeda.py
# Logs werden in der Konsole angezeigt
```

## 📚 Pädagogische Hinweise

### Für Lehrkräfte
- **Alter**: Empfohlen ab 14 Jahren (Sekundarstufe I/II)
- **Dauer**: 2-4 Unterrichtsstunden je nach Tempo
- **Vorkenntnisse**: Grundlagen der Informatik von Vorteil
- **Lernkontrolle**: Automatisches Tracking des Fortschritts

### Differenzierung
- **Anfänger**: Fokus auf Kapitel 1-15 (Grundlagen)
- **Fortgeschrittene**: Kapitel 16-30 (Komplexere Abfragen)
- **Experten**: Kapitel 31-40 (Fortgeschrittene Techniken)

### Erweiterungsmöglichkeiten
- Eigene Geschichten entwickeln
- Neue Tabellen und Daten hinzufügen
- Multiplayer-Modus implementieren
- Leaderboards und Achievements

## 🤝 Beiträge und Support

### Feature Requests
Neue Ideen und Verbesserungsvorschläge sind willkommen! Erstelle ein Issue im Repository.

### Bug Reports
Gefundene Fehler bitte mit folgenden Informationen melden:
- Browser und Version
- Fehlermeldung (falls vorhanden)
- Schritte zur Reproduktion
- Screenshot (optional)

## 📄 Lizenz

Dieses Projekt ist für Bildungszwecke entwickelt. Die Nutzung in Schulen und Bildungseinrichtungen ist ausdrücklich erwünscht.

## 🙏 Danksagungen

- **Science-Fiction-Community** für Inspiration
- **SQL-Lerngemeinschaft** für Feedback
- **Lehrkräfte** für pädagogische Beratung
- **Schüler** für das Testen und Bewerten

---

**Bereit für die Mission? Die Andromeda-Galaxis wartet auf dich! 🚀**
