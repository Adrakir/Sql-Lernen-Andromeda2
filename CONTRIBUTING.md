# 🤝 Beitrag zu SQL-Lernen-Andromeda2

Vielen Dank für Ihr Interesse, zu diesem SQL-Lernspiel-Projekt beizutragen! Jeder Beitrag ist willkommen und hilft dabei, die Spiele noch besser zu machen.

## 🎯 Arten von Beiträgen

### 🐛 Bug-Reports
- **Problem melden:** Beschreiben Sie das Problem detailliert
- **Schritte zur Reproduktion:** Wie kann der Fehler nachgestellt werden?
- **Erwartetes vs. tatsächliches Verhalten**
- **Screenshots/Logs:** Falls verfügbar

### 💡 Feature-Requests
- **Neue SQL-Konzepte** für die Lernspiele
- **Verbesserte Benutzeroberfläche**
- **Erweiterte Story-Elemente**
- **Pädagogische Verbesserungen**

### 📚 Dokumentation
- **README-Verbesserungen**
- **Code-Kommentare**
- **Tutorials und Anleitungen**
- **Übersetzungen**

### 🎮 Spielinhalte
- **Neue Kapitel/Level**
- **Verbesserte Grafiken/Assets**
- **Story-Erweiterungen**
- **SQL-Aufgaben und Lösungen**

## 🚀 Entwicklungsumgebung einrichten

### 1. Repository forken und klonen
```bash
git clone https://github.com/IHR-USERNAME/Sql-Lernen-Andromeda2.git
cd Sql-Lernen-Andromeda2
```

### 2. Python-Umgebung einrichten
```bash
# Virtuelle Umgebung erstellen
python -m venv venv

# Aktivieren (Windows)
venv\Scripts\activate

# Dependencies installieren
pip install -r requirements.txt
```

### 3. Spiele testen
```bash
# Spiel 1: Maja & Sophie
python app_final.py
# Browser: http://localhost:5000

# Spiel 3: Mission Andromeda
python mission_andromeda.py
# Browser: http://localhost:5002
```

### 4. Datenbank prüfen
```bash
# Datenbank-Integrität testen
python check_database.py
python full_database_check.py
```

## 📋 Contribution-Workflow

### 1. Issue erstellen
- **Beschreiben Sie Ihr Vorhaben** vor der Implementierung
- **Diskutieren Sie Änderungen** mit den Maintainern
- **Verwenden Sie Labels:** `bug`, `feature`, `documentation`, `gameplay`

### 2. Branch erstellen
```bash
# Feature-Branch erstellen
git checkout -b feature/neue-funktion

# Bug-Fix-Branch erstellen
git checkout -b bugfix/problem-beschreibung
```

### 3. Änderungen implementieren
- **Kleine, fokussierte Commits**
- **Aussagekräftige Commit-Messages**
- **Code-Style beachten** (siehe unten)

### 4. Tests durchführen
```bash
# Alle Tests ausführen
python check_database.py
python full_database_check.py

# Spiele manuell testen
python app_final.py
python mission_andromeda.py
```

### 5. Pull Request erstellen
- **Klare Beschreibung** der Änderungen
- **Screenshots** bei UI-Änderungen
- **Referenz auf Issues** mit `#issue-nummer`

## 💻 Code-Style Guidelines

### 🐍 Python
- **PEP 8** Style Guide befolgen
- **Deutsche Kommentare** für pädagogischen Kontext
- **Docstrings** für alle Funktionen
- **Typ-Hints** wo möglich

```python
def erstelle_sql_aufgabe(kapitel: int, schwierigkeit: str) -> dict:
    """
    Erstellt eine neue SQL-Aufgabe für das angegebene Kapitel.
    
    Args:
        kapitel: Kapitelnummer (1-30)
        schwierigkeit: 'einfach', 'mittel', 'schwer'
    
    Returns:
        Dictionary mit Aufgaben-Daten
    """
    # Implementation hier...
```

### 🌐 Frontend
- **Konsistente Einrückung** (2 Spaces)
- **Semantisches HTML5**
- **Responsive Design**
- **Accessibility** beachten

### 🗃️ SQL
- **Sichere Parametrisierte Queries**
- **Klare Tabellen- und Spaltennamen**
- **Kommentare bei komplexen Abfragen**

## 🎮 Spieldesign-Prinzipien

### 📚 Pädagogische Richtlinien
- **Progressive Schwierigkeit:** Vom Einfachen zum Komplexen
- **Mehrere Lösungswege:** Kreativität fördern
- **Sofortiges Feedback:** Lernfortschritt sichtbar machen
- **Fehlerfreundlichkeit:** Aus Fehlern lernen

### 🎭 Story-Entwicklung
- **Altersgerechte Inhalte** (12-18 Jahre)
- **Positive Rollenmodelle**
- **Wissenschaftliche Genauigkeit** bei Sci-Fi-Elementen
- **Inklusive Charakterdarstellung**

### 🔧 Technische Standards
- **Sichere SQL-Ausführung:** Keine Injection-Risiken
- **Performante Datenbankabfragen**
- **Browserkompatibilität** (Chrome, Firefox, Safari, Edge)
- **Mobile Freundlichkeit**

## 🧪 Testing Guidelines

### ✅ Was zu testen ist
- **Alle SQL-Lösungen** funktionieren korrekt
- **Kapitel-Navigation** funktioniert
- **Datenbank-Integrität** ist gewährleistet
- **UI-Responsiveness** auf verschiedenen Bildschirmgrößen

### 🔍 Test-Checkliste
```bash
# Datenbank-Tests
□ python check_database.py (100% Erfolg)
□ python full_database_check.py (alle Kapitel)
□ Datenbank-Backups funktionieren

# Spiel-Tests
□ Alle Kapitel erreichbar
□ SQL-Eingabe funktioniert
□ Hint-System funktioniert
□ "Weiter"-Button funktioniert
□ Tabellen-Anzeige korrekt

# Browser-Tests
□ Chrome/Chromium
□ Firefox
□ Safari (falls verfügbar)
□ Edge
```

## 📁 Projektstruktur verstehen

```
sql-lernen/
├── 📁 Bilder/           # Spiel 1 Assets
├── 📁 Bilder2/          # Spiel 2 Assets  
├── 📁 Bilder3/          # Spiel 3 Assets
├── 📁 templates/        # HTML Templates
├── 📁 static/           # CSS, JS, Assets
├── 📁 DOKUMENTATION/    # Entwickler-Docs
├── 📁 archiv/           # Alte Versionen
├── 🐍 app_final.py      # Spiel 1 Backend
├── 🐍 mission_andromeda.py # Spiel 3 Backend
├── 🗃️ adventure.db      # Spiel 1 Datenbank
├── 🗃️ andromeda.db      # Spiel 3 Datenbank
└── 📋 requirements.txt  # Python Dependencies
```

## 🏷️ Commit-Nachrichten

### Format
```
type(scope): kurze Beschreibung

[optional] längere Beschreibung
[optional] Breaking Changes
[optional] Issues: #123, #456
```

### Typen
- `feat`: Neue Features
- `fix`: Bug-Fixes
- `docs`: Dokumentation
- `style`: Code-Formatting
- `refactor`: Code-Umstrukturierung
- `test`: Tests hinzufügen/ändern
- `chore`: Wartungsarbeiten

### Beispiele
```bash
feat(andromeda): Add new JOIN tutorial chapter

- Implement Chapter 15: "Crew Coordination"
- Add new crew_missions table
- Include step-by-step JOIN explanations
- Add visual relationship diagrams

Issues: #45, #52
```

```bash
fix(ui): Repair "Next Chapter" button functionality

The nextChapter() function was missing in andromeda_game.js
causing the success modal button to be non-functional.

Issues: #78
```

## 🌟 Anerkennungen

### 🏆 Contributor-Anerkennung
Alle Beiträge werden anerkannt:
- **README-Erwähnung** für bedeutende Beiträge
- **CONTRIBUTORS.md** für alle Mitwirkenden
- **GitHub-Profile-Verlinkung**

### 🎯 Besondere Beiträge
- **Neue Kapitel:** Vollständige Autorenschaft-Anerkennung
- **Major Features:** Co-Autor-Status
- **Übersetzungen:** Sprach-Maintainer-Status

## 📞 Kontakt & Support

### 💬 Kommunikation
- **GitHub Issues:** Für Bugs und Features
- **GitHub Discussions:** Für allgemeine Fragen
- **Pull Request Comments:** Für Code-Reviews

### 🆘 Hilfe benötigt?
- **Dokumentation lesen:** README.md, SCHNELLSTART.md
- **Beispiele anschauen:** Bestehende Kapitel studieren
- **Fragen stellen:** Keine Scheu vor "dummen" Fragen!

## 📜 Code of Conduct

### 🤝 Unsere Werte
- **Respektvoller Umgang** miteinander
- **Konstruktives Feedback** geben und annehmen
- **Inklusive Kommunikation**
- **Lernfreundliche Atmosphäre**

### 🚫 Nicht toleriert
- Beleidigungen oder persönliche Angriffe
- Diskriminierung jeder Art
- Spam oder Off-Topic-Inhalte
- Kopieren fremder Arbeiten ohne Lizenz

---

## 🚀 Los geht's!

Bereit zum Beitragen? Hier sind die ersten Schritte:

1. ⭐ **Repository sternen**
2. 🍴 **Repository forken**
3. 🔍 **Issues durchsuchen** oder neues erstellen
4. 💻 **Code schreiben**
5. ✅ **Tests durchführen**
6. 📤 **Pull Request erstellen**

**Vielen Dank, dass Sie SQL-Lernen noch besser machen möchten!** 🎉

---

*Diese Contribution-Guidelines werden regelmäßig aktualisiert. Bei Fragen oder Verbesserungsvorschlägen erstellen Sie gerne ein Issue.*
