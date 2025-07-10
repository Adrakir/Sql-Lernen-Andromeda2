# Maja & Sophie: SQL-Adventure - Vollständige Spielplanung

## 🎮 Game Design Document

### Kernkonzept
Ein Point-and-Click Adventure im Stil klassischer LucasArts-Spiele, bei dem SQL-Abfragen die Hauptinteraktion darstellen. Die Spieler lernen SQL durch die Lösung von Rätseln, die in eine zusammenhängende, fesselnde Geschichte eingebettet sind.

### Zielgruppe
- **Primär:** Schüler ab 12 Jahren
- **Sekundär:** SQL-Anfänger jeden Alters
- **Kontext:** Schulischer Informatik-Unterricht, Selbststudium

### Narrative Struktur

#### Hauptcharaktere
1. **Maja** (👧) - Die Mutige
   - Persönlichkeit: Abenteuerlustig, direkt, entschlossen
   - Rolle: Treibt die Handlung voran, ermutigt zum Experimentieren

2. **Sophie** (👧‍🦰) - Die Kluge  
   - Persönlichkeit: Analytisch, vorsichtig, wissbegierig
   - Rolle: Gibt strategische Tipps, erklärt komplexe Konzepte

3. **Wibilia Wackelzahn** (🧙‍♀️) - Die Hexe
   - Persönlichkeit: Schrullig, hilfsbereit, vergesslich
   - Rolle: Quest-Geberin, Lehrerin, komisches Relief

4. **Orakel-Kristall** (🔮) - Der Weise
   - Persönlichkeit: Mystisch, geduldig, allwissend
   - Rolle: SQL-Interpreter, Feedback-System, Hint-Geber

#### Story-Arc
**Aufbau:** Normale Welt → Ruf zum Abenteuer → Übergang zur besonderen Welt
**Konflikt:** Uralter Fluch bedroht den Wald
**Auflösung:** Durch SQL-Magie wird der Fluch gebrochen
**Belohnung:** Amulett der Freundschaft und des Wissens

### Gameplay-Mechaniken

#### SQL-Rätsel-Design
1. **Kontextualisierung:** Jede Abfrage ist narrativ begründet
2. **Progression:** Schrittweise Einführung neuer Konzepte
3. **Flexibilität:** Multiple korrekte Lösungen
4. **Feedback:** Sofortiges, konstruktives Feedback

#### Hint-System
- **Level 1:** Subtile Hinweise im Dialog
- **Level 2:** Explizite Tabellen-/Spalten-Hinweise  
- **Level 3:** Teilweise SQL-Syntax
- **Level 4:** Vollständige Lösung (nach mehreren Versuchen)

#### Fortschrittssystem
- **Zauberpunkte:** Primäre Währung für Erfolg
- **Bonus-Punkte:** Für kreative/alternative Lösungen
- **Kapitel-Freischaltung:** Lineare Progression mit Checkpoints
- **Sammelbare Gegenstände:** Für Completionists

### Technische Architektur

#### Datenbank-Design
```sql
-- Beispiel der thematischen Tabellen
orte (id, name, symbol_auf_karte, beschreibung, ist_sicher)
flora (id, pflanzenname, typ, farbe, standort, giftig, magisch)
kreaturen (id, name, gattung, alter, region)
zutatenlager (id, zutat, lagerort_typ, lagerort_name)
```

#### Sicherheitskonzept
- **SQL-Injection-Schutz:** Whitelist-basierte Validierung
- **Beschränkte Operationen:** Nur SELECT-Statements in frühen Kapiteln
- **Sandboxing:** Isolierte Spiel-Datenbank

#### Responsive Design
- **Desktop-First:** Optimiert für Klassenraum-Computer
- **Mobile-Friendly:** Touchscreen-Unterstützung
- **Accessibility:** Screenreader-kompatibel

### Lernziele und Curriculum-Mapping

#### Teil 1: Grundlagen (Kapitel 1-15)
**Lernziele:**
- Verstehen der SELECT-FROM-Syntax
- Anwenden von WHERE-Klauseln
- Kombinieren von Bedingungen mit AND/OR
- Nutzen von IN, LIKE, BETWEEN-Operatoren

**Kompetenzen:**
- Datenabfrage und -filterung
- Logisches Denken
- Problemlösungsfähigkeiten

#### Teil 2: Aggregation (Kapitel 16-23)
**Lernziele:**
- Verwenden von COUNT, SUM, AVG, MIN, MAX
- Gruppieren mit GROUP BY
- Filtern von Gruppen mit HAVING

**Kompetenzen:**
- Statistische Auswertung
- Datenanalyse
- Mathematisches Verständnis

#### Teil 3: Joins (Kapitel 24-30)
**Lernziele:**
- Verknüpfen von Tabellen
- Verstehen verschiedener JOIN-Typen
- Arbeiten mit UNION-Operationen

**Kompetenzen:**
- Relationale Datenmodellierung
- Komplexe Datenstrukturen
- Systemisches Denken

#### Teil 4: Fortgeschrittene Konzepte (Kapitel 31-37)
**Lernziele:**
- Subqueries und CTEs
- Bedingte Logik mit CASE
- Mengenoperationen

**Kompetenzen:**
- Abstrakte Datenmanipulation
- Algorithmisches Denken
- Optimierungsstrategien

#### Teil 5: Datenmanipulation (Kapitel 38-40)
**Lernziele:**
- INSERT, UPDATE, DELETE-Operationen
- Datenintegrität verstehen
- Transaktionskonzepte

**Kompetenzen:**
- Datenverantwortung
- Systemadministration
- Ethische Überlegungen

### Bewertungskriterien

#### Automatische Bewertung
- **Syntaktische Korrektheit:** Gültige SQL-Syntax
- **Semantische Korrektheit:** Richtige Ergebnisse
- **Effizienz:** Optimierte Abfragen (Bonus)

#### Manuelle Bewertung (für Lehrer)
- **Kreativität:** Alternative Lösungsansätze
- **Problemlösung:** Debugging-Fähigkeiten
- **Kollaboration:** Teamwork bei Rätseln

### Erweiterungsmöglichkeiten

#### Phase 2: Fortgeschrittene Features
- **Mehrspieler-Modus:** Kooperative Rätsel
- **Level-Editor:** Eigene Rätsel erstellen
- **Competitive-Modus:** Speed-Challenges

#### Phase 3: Erweiterte Datenbanken
- **NoSQL-Konzepte:** MongoDB-Integration
- **Real-World-Daten:** APIs und Live-Daten
- **Data-Science:** Python/R-Integration

### Erfolgsmetriken

#### Lernfortschritt
- **Completion-Rate:** Prozentsatz absolvierter Kapitel
- **Retry-Rate:** Anzahl Versuche pro Rätsel
- **Hint-Usage:** Häufigkeit der Hilfestellung

#### Engagement
- **Session-Length:** Durchschnittliche Spielzeit
- **Return-Rate:** Wiederkehrende Spieler
- **Exploration:** Verwendung verschiedener Lösungsansätze

#### Lehrerfeedback
- **Classroom-Integration:** Einsatz im Unterricht
- **Curriculum-Alignment:** Passung zu Lehrplänen
- **Technical-Performance:** Stabilität und Usability

### Implementierungsroadmap

#### Sprint 1: Core Gameplay (Kapitel 1-5)
- Grundlegende UI/UX
- Orakel-Kristall-Interaktion
- Erste SQL-Rätsel

#### Sprint 2: Adventure-Elemente (Kapitel 6-15)
- Charakteranimationen
- Erweiterte Dialoge
- Fortschrittssystem

#### Sprint 3: Erweiterte SQL-Konzepte (Kapitel 16-30)
- Aggregation und Joins
- Komplexere Datenbankstrukturen
- Erweiterte Feedback-Mechanismen

#### Sprint 4: Finalisierung (Kapitel 31-40)
- Fortgeschrittene SQL-Operationen
- Finale Story-Elemente
- Testing und Optimierung

### Qualitätssicherung

#### Testing-Strategie
- **Unit-Tests:** SQL-Abfrage-Validierung
- **Integration-Tests:** Gameplay-Flows
- **User-Tests:** Schüler-Feedback-Runden
- **Accessibility-Tests:** Barrierefreiheit

#### Performance-Optimierung
- **Database-Tuning:** Indexierung für häufige Abfragen
- **Frontend-Optimization:** Lazy-Loading von Assets
- **Caching-Strategy:** Statische Inhalte cachen

### Fazit

Dieses Spiel kombiniert die Nostalgie klassischer Point-and-Click-Adventures mit modernen Lernzielen im Bereich Datenbanken. Durch die narrative Einbettung wird SQL von einem abstrakten Programmierkonzept zu einem konkreten Werkzeug für Problemlösung und Kreativität.

Die Geschichte von Maja und Sophie bietet eine perfekte Balance zwischen Unterhaltung und Bildung, die sowohl Schüler als auch Lehrer begeistern wird.
