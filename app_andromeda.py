from flask import Flask, render_template, request, jsonify, session, redirect
import sqlite3
import os
import re

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY') or os.urandom(32)

# Entwicklermodus: alle Kapitel frei aufrufbar, Lösungen sofort einsehbar,
# Spiel-Reset erlaubt. Aktivieren mit Umgebungsvariable ANDROMEDA_DEV=1
DEV_MODE = os.environ.get('ANDROMEDA_DEV', '0') == '1'

# Nach so vielen Fehlversuchen darf sich ein Spieler die Lösung anzeigen lassen
MAX_FEHLVERSUCHE = 3

ANZAHL_KAPITEL = 30

# Datenbankpfad (per Umgebungsvariable überschreibbar, z.B. für Docker-Volume oder Tests)
DB_PATH = os.environ.get('ANDROMEDA_DB', 'andromeda.db')

def init_database():
    """Initialisiere die Andromeda-Spiel-Datenbank"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Lösche ALLE alten Tabellen, damit ein Reset auch auf einer
    # bestehenden Datenbank zuverlässig funktioniert
    cursor.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'")
    for (tabellen_name,) in cursor.fetchall():
        cursor.execute(f'DROP TABLE IF EXISTS "{tabellen_name}"')
    
    # Spieler-Fortschritt
    cursor.execute('''
        CREATE TABLE spieler_fortschritt (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            spieler_name TEXT,
            aktuelles_kapitel INTEGER DEFAULT 1,
            punkte INTEGER DEFAULT 0,
            letzte_aktivitaet TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Kapitel-Informationen
    cursor.execute('''
        CREATE TABLE kapitel (
            nummer INTEGER PRIMARY KEY,
            titel TEXT,
            beschreibung TEXT,
            sql_technik TEXT,
            story TEXT,
            aufgabe TEXT,
            loesung TEXT,
            hilfe TEXT,
            bild_pfad TEXT,
            schwierigkeit INTEGER DEFAULT 1
        )
    ''')
    
    # Spiel-Datenbanken für verschiedene Kapitel
    
    # Kapitel 1: System Logs
    cursor.execute('''
        CREATE TABLE system_logs (
            id INTEGER PRIMARY KEY,
            timestamp TEXT,
            subsystem TEXT,
            log_level TEXT,
            message TEXT
        )
    ''')
    
    # Kapitel 2: Energiequellen
    cursor.execute('''
        CREATE TABLE power_sources (
            id INTEGER PRIMARY KEY,
            source_name TEXT,
            status TEXT,
            output_kw INTEGER
        )
    ''')
    
    # Kapitel 3: Bodenproben
    cursor.execute('''
        CREATE TABLE soil_samples (
            id INTEGER PRIMARY KEY,
            location_id TEXT,
            sample_depth_m INTEGER,
            moisture_percent INTEGER
        )
    ''')
    
    # Kapitel 4: Flora und Standorte
    cursor.execute('''
        CREATE TABLE flora (
            id INTEGER PRIMARY KEY,
            plant_name TEXT,
            is_edible BOOLEAN,
            is_poisonous BOOLEAN,
            location_id TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE locations (
            id TEXT PRIMARY KEY,
            soil_quality TEXT
        )
    ''')
    
    # Kapitel 5: Essbare Pflanzen
    cursor.execute('''
        CREATE TABLE edible_plants (
            id INTEGER PRIMARY KEY,
            plant_name TEXT,
            energy_kcal INTEGER,
            type TEXT
        )
    ''')
    
    # Kapitel 8: Inventar
    cursor.execute('''
        CREATE TABLE inventory (
            id INTEGER PRIMARY KEY,
            item_name TEXT,
            category TEXT,
            quantity INTEGER,
            condition TEXT
        )
    ''')
    
    # Kapitel 9: Ersatzteile
    cursor.execute('''
        CREATE TABLE spare_parts (
            id INTEGER PRIMARY KEY,
            part_name TEXT,
            required_quantity INTEGER,
            available_quantity INTEGER,
            priority INTEGER
        )
    ''')
    
    # Kapitel 10: System Status
    cursor.execute('''
        CREATE TABLE system_status (
            id INTEGER PRIMARY KEY,
            subsystem TEXT,
            status TEXT,
            error_code INTEGER,
            critical BOOLEAN
        )
    ''')
    
    # Weitere Tabellen für fortgeschrittene Kapitel...
    
    # Nachrichten für Kapitel 13, 21
    cursor.execute('''
        CREATE TABLE messages (
            id INTEGER PRIMARY KEY,
            type TEXT NOT NULL,
            message TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Sensordaten für Kapitel 14, 18, 19
    cursor.execute('''
        CREATE TABLE sensor_data (
            id INTEGER PRIMARY KEY,
            type TEXT NOT NULL,
            latitude REAL,
            longitude REAL,
            measurement_time DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Luftqualität für Kapitel 18
    cursor.execute('''
        CREATE TABLE air_quality (
            id INTEGER PRIMARY KEY,
            oxygen_level REAL,
            co2_level REAL,
            measurement_time DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Bewegungssensoren für Kapitel 19
    cursor.execute('''
        CREATE TABLE motion_sensors (
            id INTEGER PRIMARY KEY,
            sensor_location TEXT,
            activity_level INTEGER,
            detected_time DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Komponenten für Kapitel 15, 16
    cursor.execute('''
        CREATE TABLE components (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            priority INTEGER,
            available INTEGER DEFAULT 0
        )
    ''')
    
    # Werkbank für Kapitel 15
    cursor.execute('''
        CREATE TABLE workshop (
            id INTEGER PRIMARY KEY,
            status TEXT DEFAULT 'inactive'
        )
    ''')
    
    # KI-System für Kapitel 22
    cursor.execute('''
        CREATE TABLE ai_system (
            id INTEGER PRIMARY KEY,
            memory_bank TEXT,
            processing_power INTEGER
        )
    ''')
    
    # Navigation für Kapitel 23, 25
    cursor.execute('''
        CREATE TABLE navigation_paths (
            id INTEGER PRIMARY KEY,
            from_location TEXT,
            next_location TEXT,
            step_distance REAL
        )
    ''')
    
    # Navigationssystem für Kapitel 30
    cursor.execute('''
        CREATE TABLE navigation_system (
            id INTEGER PRIMARY KEY,
            status TEXT DEFAULT 'offline'
        )
    ''')
    
    # Treibstoffstationen für Kapitel 25
    cursor.execute('''
        CREATE TABLE fuel_stations (
            id INTEGER PRIMARY KEY,
            current_station TEXT,
            next_station TEXT,
            distance REAL,
            fuel_cost INTEGER,
            fuel_capacity INTEGER
        )
    ''')
    
    # Item-Kategorien für Kapitel 26
    cursor.execute('''
        CREATE TABLE item_categories (
            id INTEGER PRIMARY KEY,
            item_name TEXT,
            correct_category TEXT
        )
    ''')
    
    # Systeme für Kapitel 27
    cursor.execute('''
        CREATE TABLE systems (
            id INTEGER PRIMARY KEY,
            system_name TEXT NOT NULL
        )
    ''')
    
    # Kommunikationslinks für Kapitel 27
    cursor.execute('''
        CREATE TABLE communication_links (
            id INTEGER PRIMARY KEY,
            system_a_id INTEGER,
            system_b_id INTEGER,
            connection_status TEXT
        )
    ''')
    
    # Verteidigungssysteme für Kapitel 28
    cursor.execute('''
        CREATE TABLE defense_systems (
            id INTEGER PRIMARY KEY,
            shield_status TEXT DEFAULT 'inactive',
            power_level INTEGER DEFAULT 0
        )
    ''')
    
    # Bedrohungssensoren für Kapitel 28
    cursor.execute('''
        CREATE TABLE threat_sensors (
            id INTEGER PRIMARY KEY,
            threat_level INTEGER,
            threat_type TEXT,
            detection_time DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Missionslog für Kapitel 29
    cursor.execute('''
        CREATE TABLE mission_log (
            id INTEGER PRIMARY KEY,
            log_type TEXT,
            description TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            priority INTEGER DEFAULT 0
        )
    ''')
    
    # Kapitel-Daten einfügen
    kapitel_daten = [
        (1, "Systemabsturz analysieren", "Finde die Ursache des Absturzes", "SELECT, WHERE", 
         "Lio erwacht in den Trümmern seines Raumschiffs auf einem fremden Planeten. Das einzige funktionierende Gerät ist ein beschädigtes Tablet mit Zugang zur Bordcomputer-Datenbank. Seine erste Aufgabe: Herauszufinden, was zum Absturz geführt hat.",
         "Durchsuche die Systemlogs und finde alle kritischen Fehlermeldungen des Antriebssystems.",
         "SELECT * FROM system_logs WHERE subsystem = 'Antrieb' AND log_level = 'CRITICAL'",
         "Verwende SELECT mit WHERE, um nach bestimmten Werten zu suchen. Achte auf die Spalten 'subsystem' und 'log_level'.",
         "Bilder2/Kapitel1.png", 1),
        
        (2, "Energiecheck", "Prüfe verfügbare Energiequellen", "ORDER BY, LIMIT",
         "Die Notbatterien werden nicht ewig halten. Lio muss herausfinden, welche Energiequellen noch funktionieren und wie viel Leistung sie liefern können.",
         "Finde die stärkste noch funktionierende Energiequelle. Sortiere alle Online-Energiequellen nach Leistung.",
         "SELECT * FROM power_sources WHERE status = 'online' ORDER BY output_kw DESC LIMIT 1",
         "Nutze ORDER BY um zu sortieren und LIMIT um nur das beste Ergebnis zu erhalten.",
         "Bilder2/Kapitel2.png", 1),
        
        (3, "Wasservorkommen finden", "Analysiere Bodenproben", "BETWEEN, WHERE",
         "Lios Wasservorräte schwinden. Die Sensoren haben Bodenproben genommen - er muss Standorte mit hohem Wasseranteil finden.",
         "Identifiziere alle Standorte mit einer Bodenfeuchtigkeit zwischen 70 und 90 Prozent.",
         "SELECT location_id FROM soil_samples WHERE moisture_percent BETWEEN 70 AND 90",
         "BETWEEN hilft dir, Werte in einem bestimmten Bereich zu finden.",
         "Bilder2/Kapitel3.png", 1),
        
        (4, "Notnahrung erkennen", "Verknüpfe Datenbanken", "JOIN, WHERE",
         "Der Planet ist voller fremdartiger Pflanzen. Lio muss die Flora-Datenbank mit den Standortdaten abgleichen, um sichere, essbare Pflanzen zu finden.",
         "Finde alle essbaren, ungiftigen Pflanzen, die an Standorten mit guter Bodenqualität wachsen.",
         "SELECT f.plant_name FROM flora f JOIN locations l ON f.location_id = l.id WHERE f.is_edible = 1 AND f.is_poisonous = 0 AND l.soil_quality = 'rich'",
         "Verwende JOIN um Tabellen zu verknüpfen. Achte darauf, die richtige Verknüpfungsspalte zu verwenden.",
         "Bilder2/Kapitel4.png", 2),
        
        (5, "Nährwertberechnung", "Berechne Gesamtwerte", "SUM, GROUP BY",
         "Lio hat essbare Pflanzen gefunden, aber welche geben ihm die meiste Energie? Er muss die Nährwerte strategisch berechnen.",
         "Berechne die Gesamtenergie (Kalorien) für jeden Pflanzentyp.",
         "SELECT type, SUM(energy_kcal) as total_energy FROM edible_plants GROUP BY type",
         "GROUP BY gruppiert Daten, SUM addiert Werte innerhalb jeder Gruppe.",
         "Bilder2/Kapitel5.png", 2),
        
        (6, "Giftpflanzen filtern", "Ausschließen von Daten", "NOT IN, EXISTS",
         "Sicherheit geht vor! Lio muss sicherstellen, dass keine giftigen Pflanzen in seiner Nahrungsauswahl landen.",
         "Erstelle eine Liste aller essbaren Pflanzen, die NICHT giftig sind.",
         "SELECT plant_name FROM flora WHERE is_edible = 1 AND plant_name NOT IN (SELECT plant_name FROM flora WHERE is_poisonous = 1)",
         "NOT IN schließt bestimmte Werte aus. Du kannst auch NOT EXISTS verwenden.",
         "Bilder2/Kapitel6.png", 2),
        
        (7, "Nahrung priorisieren", "Sortieren und Begrenzen", "ORDER BY, LIMIT",
         "Mit begrenzter Energie muss Lio die nährstoffreichsten Pflanzen zuerst sammeln.",
         "Zeige die 3 energiereichsten essbaren Pflanzen an.",
         "SELECT plant_name, energy_kcal FROM edible_plants WHERE plant_name IN (SELECT plant_name FROM flora WHERE is_edible = 1 AND is_poisonous = 0) ORDER BY energy_kcal DESC LIMIT 3",
         "Kombiniere WHERE, ORDER BY und LIMIT für eine gezielte Auswahl.",
         "Bilder2/Kapitel7.png", 2),
        
        (8, "Inventar sichten", "Eindeutige Werte finden", "DISTINCT, COUNT",
         "Lio muss wissen, was nach dem Absturz noch brauchbar ist. Eine Bestandsaufnahme ist nötig.",
         "Zähle, wie viele verschiedene Kategorien von Gegenständen noch vorhanden sind.",
         "SELECT COUNT(DISTINCT category) as category_count FROM inventory WHERE condition != 'destroyed'",
         "DISTINCT entfernt Duplikate, COUNT zählt die Anzahl.",
         "Bilder2/Kapitel8.png", 2),
        
        (9, "Ersatzteilliste erstellen", "Gruppierung und Zählung", "GROUP BY, COUNT",
         "Für die Reparatur braucht Lio einen Überblick über benötigte vs. verfügbare Ersatzteile.",
         "Zeige für jedes Ersatzteil, wie viele benötigt werden und wie viele verfügbar sind.",
         "SELECT part_name, required_quantity, available_quantity, (required_quantity - available_quantity) as shortage FROM spare_parts WHERE required_quantity > available_quantity",
         "Berechne die Differenz zwischen benötigten und verfügbaren Teilen.",
         "Bilder2/Kapitel9.png", 3),
        
        (10, "Fehler lokalisieren", "Bedingte Aktualisierung", "CASE, UPDATE",
         "Lio muss fehlerhafte Subsysteme in der Datenbank markieren, um Prioritäten zu setzen.",
         "Markiere alle Subsysteme mit Fehlercodes über 100 als 'kritisch'.",
         "UPDATE system_status SET status = CASE WHEN error_code > 100 THEN 'kritisch' ELSE status END WHERE error_code IS NOT NULL",
         "CASE ermöglicht bedingte Werte-Zuweisung. UPDATE verändert bestehende Daten.",
         "Bilder2/Kapitel10.png", 3),
        
        (11, "Energiequellen priorisieren", "Bewertung und Sortierung", "CASE, ORDER BY",
         "Lio muss entscheiden, welche Energiequellen zuerst repariert werden sollen.",
         "Bewerte alle Energiequellen nach Priorität (hohe Leistung = 'hoch', mittlere = 'mittel', niedrige = 'niedrig') und sortiere.",
         "SELECT source_name, status, output_kw, CASE WHEN output_kw > 150 THEN 'hoch' WHEN output_kw > 50 THEN 'mittel' ELSE 'niedrig' END as prioritaet FROM power_sources WHERE status != 'offline' ORDER BY output_kw DESC",
         "CASE bewertet Bedingungen stufenweise. ORDER BY sortiert nach Kriterien.",
         "Bilder2/Kapitel11.png", 3),
        
        (12, "Speicherdaten bereinigen", "Daten löschen", "DELETE, WHERE",
         "Beschädigte Logeinträge verstopfen das System. Lio muss sie entfernen.",
         "Lösche alle Systemlogs mit dem Status 'CORRUPTED' oder 'NULL'.",
         "DELETE FROM system_logs WHERE log_level = 'CORRUPTED' OR log_level IS NULL",
         "DELETE entfernt Datensätze dauerhaft. Immer mit WHERE-Bedingung verwenden!",
         "Bilder2/Kapitel12.png", 2),
        
        (13, "Fremdsignale analysieren", "Textmuster suchen", "LIKE, SUBSTRING",
         "Das Tablet empfängt seltsame Signale. Lio muss die Nachrichten entschlüsseln.",
         "Finde alle Nachrichten, die mit 'SOS' beginnen oder 'HELP' enthalten.",
         "SELECT * FROM messages WHERE message LIKE 'SOS%' OR message LIKE '%HELP%'",
         "LIKE findet Textmuster. % steht für beliebige Zeichen.",
         "Bilder2/Kapitel13.png", 2),
        
        (14, "Positionsdaten extrahieren", "Datentyp-Konvertierung", "CAST, CONCAT",
         "Lio muss seine Position aus Sensordaten berechnen, um einen Notruf zu senden.",
         "Kombiniere Längen- und Breitengrad zu einer GPS-Koordinate im Format 'LAT,LON'.",
         "SELECT CONCAT(CAST(latitude AS TEXT), ',', CAST(longitude AS TEXT)) as gps_position FROM sensor_data WHERE type = 'GPS'",
         "CAST wandelt Datentypen um. CONCAT verbindet Texte.",
         "Bilder2/Kapitel14.png", 3),
        
        (15, "Werkbank aktivieren", "Existenzprüfung", "EXISTS, UPDATE",
         "Die Werkbank kann nur aktiviert werden, wenn alle benötigten Module vorhanden sind.",
         "Aktiviere die Werkbank, aber nur wenn alle Komponenten mit Priorität 1 verfügbar sind.",
         "UPDATE workshop SET status = 'active' WHERE EXISTS (SELECT 1 FROM components WHERE priority = 1 AND available = 1 GROUP BY priority HAVING COUNT(*) >= 3)",
         "EXISTS prüft, ob eine Bedingung erfüllt ist. Sehr mächtig für komplexe Prüfungen.",
         "Bilder2/Kapitel15.png", 4),
        
        (16, "Werkzeug herstellen", "Daten einfügen", "INSERT, SELECT",
         "Lio muss aus vorhandenen Materialien neues Werkzeug zusammenbauen.",
         "Erstelle ein neues Multi-Tool aus verfügbaren Komponenten.",
         "INSERT INTO inventory (item_name, category, quantity, condition) SELECT 'Multi-Tool', 'Werkzeug', 1, 'good' WHERE (SELECT COUNT(*) FROM inventory WHERE category = 'Elektronik' AND condition = 'functional') >= 2",
         "INSERT mit SELECT erstellt neue Daten basierend auf bestehenden.",
         "Bilder2/Kapitel16.png", 3),
        
        (17, "Ersatzteilproduktion", "Gruppierung mit Bedingung", "JOIN, HAVING",
         "Lio muss berechnen, welche Ersatzteile am dringendsten produziert werden müssen.",
         "Zeige alle Ersatzteile, die öfter als 2-mal benötigt werden und deren Mangel kritisch ist.",
         "SELECT sp.part_name, sp.required_quantity, sp.available_quantity, (sp.required_quantity - sp.available_quantity) as shortage FROM spare_parts sp JOIN components c ON sp.part_name = c.name GROUP BY sp.part_name HAVING sp.required_quantity > 2 AND shortage > 0 ORDER BY shortage DESC",
         "HAVING filtert Gruppen nach Bedingungen. JOIN verbindet verwandte Tabellen.",
         "Bilder2/Kapitel17.png", 4),
        
        (18, "Luftanalyse", "Mittelwerte berechnen", "AVG, ROUND",
         "Die Atemluft muss analysiert werden. Lio braucht die durchschnittlichen Sauerstoffwerte.",
         "Berechne den durchschnittlichen Sauerstoffgehalt aller Messungen, gerundet auf 2 Dezimalstellen.",
         "SELECT ROUND(AVG(oxygen_level), 2) as avg_oxygen FROM air_quality",
         "AVG berechnet Mittelwerte. ROUND rundet Zahlen auf gewünschte Stellen.",
         "Bilder2/Kapitel18.png", 3),
        
        (19, "Lebensformen detektieren", "Extremwerte finden", "MAX, MIN",
         "Sensoren haben ungewöhnliche Bewegungen registriert. Lio muss die Daten analysieren.",
         "Finde die höchste und niedrigste gemessene Bewegungsaktivität sowie deren Differenz.",
         "SELECT MAX(activity_level) as max_activity, MIN(activity_level) as min_activity, (MAX(activity_level) - MIN(activity_level)) as activity_range FROM motion_sensors",
         "MAX und MIN finden Extremwerte. Gut für Anomalie-Erkennung.",
         "Bilder2/Kapitel19.png", 3),
        
        (20, "Tagesplan generieren", "Komplexe Bedingungen", "CASE, Subqueries",
         "Lio braucht einen automatisierten Tagesplan basierend auf Ressourcen und Prioritäten.",
         "Erstelle einen Plan: Wenn Energie < 100, dann 'Energiesammlung', wenn Nahrung < 3, dann 'Nahrungssuche', sonst 'Reparatur'.",
         "SELECT CASE WHEN (SELECT SUM(output_kw) FROM power_sources WHERE status = 'online') < 100 THEN 'Energiesammlung' WHEN (SELECT SUM(quantity) FROM inventory WHERE category = 'Verbrauchsgut' AND item_name LIKE '%Nahrung%') < 3 THEN 'Nahrungssuche' ELSE 'Reparatur' END as tages_prioritaet",
         "Verschachtelte CASE-Anweisungen ermöglichen komplexe Entscheidungslogik.",
         "Bilder2/Kapitel20.png", 4),
        
        (21, "Notruf vorbereiten", "Text zusammenfügen", "CONCAT, INSERT",
         "Lio muss eine Notrufnachricht mit seinen aktuellen Daten erstellen.",
         "Erstelle eine Notrufnachricht mit Position, Status und Zeitstempel.",
         "INSERT INTO messages (type, message, timestamp) SELECT 'EMERGENCY', CONCAT('SOS - Position: ', gps_position, ' - Status: Überlebend - Schiff beschädigt - Benötige Rettung'), datetime('now') FROM (SELECT CONCAT(CAST(latitude AS TEXT), ',', CAST(longitude AS TEXT)) as gps_position FROM sensor_data WHERE type = 'GPS' LIMIT 1)",
         "CONCAT kann mehrere Texte und Werte zu einer Nachricht kombinieren.",
         "Bilder2/Kapitel21.png", 4),
        
        (22, "KI-Speicher reaktivieren", "NULL-Werte reparieren", "IS NULL, UPDATE",
         "Die KI-Datenfelder sind beschädigt. Lio muss sie mit Standardwerten reparieren.",
         "Setze alle NULL-Werte in den KI-Einstellungen auf Standardwerte zurück.",
         "UPDATE ai_system SET memory_bank = COALESCE(memory_bank, 'backup_memory'), processing_power = COALESCE(processing_power, 50) WHERE memory_bank IS NULL OR processing_power IS NULL",
         "IS NULL findet leere Felder. UPDATE repariert sie mit sinnvollen Werten.",
         "Bilder2/Kapitel22.png", 3),
        
        (23, "Wegsimulation", "Rekursive Abfragen", "WITH RECURSIVE",
         "Lio muss den kürzesten Weg zur nächsten Energiequelle berechnen.",
         "Berechne alle möglichen Routen von der aktuellen Position zu Energiequellen.",
         "WITH RECURSIVE route_finder(step, location, distance, path) AS (SELECT 0, 'current_position', 0, 'start' UNION ALL SELECT step + 1, next_location, distance + step_distance, path || ' -> ' || next_location FROM route_finder rf JOIN navigation_paths np ON rf.location = np.from_location WHERE step < 5) SELECT * FROM route_finder WHERE location IN (SELECT location FROM power_sources WHERE status = 'online')",
         "WITH RECURSIVE löst komplexe Wegfindungsprobleme durch schrittweise Berechnung.",
         "Bilder2/Kapitel23.png", 5),
        
        (24, "Verbrauchsprognose", "Zeitberechnungen", "DATE, INTERVAL",
         "Lio muss wissen, wie lange seine Vorräte noch reichen werden.",
         "Berechne, wie viele Tage die Nahrungsvorräte bei aktuellem Verbrauch reichen.",
         "SELECT CAST((SELECT SUM(quantity) FROM inventory WHERE category = 'Verbrauchsgut' AND item_name LIKE '%Nahrung%') / 1.5 AS INTEGER) as tage_vorrat, date('now', '+' || CAST((SELECT SUM(quantity) FROM inventory WHERE category = 'Verbrauchsgut' AND item_name LIKE '%Nahrung%') / 1.5 AS INTEGER) || ' days') as vorrat_bis",
         "Zeitberechnungen helfen bei der Ressourcenplanung und Überlebensstrategien.",
         "Bilder2/Kapitel24.png", 4),
        
        (25, "Rückflugroute berechnen", "Komplexe Verknüpfungen", "RECURSIVE JOIN",
         "Lio muss eine Route zur Erde planen mit allen nötigen Zwischenstopps für Treibstoff.",
         "Plane eine Rückflugroute mit allen Tankstationen zwischen hier und der Erde.",
         "WITH RECURSIVE flight_path(step, current_station, fuel_remaining, total_distance, path) AS (SELECT 0, 'Andromeda_Planet', 1000, 0, 'Start: Andromeda' UNION ALL SELECT fp.step + 1, fs.next_station, fp.fuel_remaining - fs.fuel_cost + fs.fuel_capacity, fp.total_distance + fs.distance, fp.path || ' -> ' || fs.next_station FROM flight_path fp JOIN fuel_stations fs ON fp.current_station = fs.current_station WHERE fp.fuel_remaining - fs.fuel_cost >= 0 AND fp.step < 10) SELECT * FROM flight_path WHERE current_station = 'Earth'",
         "Komplexe rekursive JOINs lösen mehrstufige Planungsprobleme.",
         "Bilder2/Kapitel25.png", 5),
        
        (26, "Datenfehler korrigieren", "Datenbereinigung", "UPDATE, JOIN",
         "Doppelte oder inkonsistente Daten stören das System. Lio muss sie korrigieren.",
         "Korrigiere alle Inventar-Einträge, die falsche Kategorien haben.",
         "UPDATE inventory SET category = (SELECT correct_category FROM item_categories ic WHERE ic.item_name = inventory.item_name) WHERE EXISTS (SELECT 1 FROM item_categories ic WHERE ic.item_name = inventory.item_name AND ic.correct_category != inventory.category)",
         "UPDATE mit JOIN korrigiert Daten basierend auf Referenztabellen.",
         "Bilder2/Kapitel26.png", 4),
        
        (27, "Kommunikation testen", "Äußere Verknüpfungen", "LEFT/RIGHT JOIN, IS NULL",
         "Lio muss prüfen, welche Systeme nicht miteinander kommunizieren können.",
         "Finde alle Systemkombinationen, wo die Kommunikation fehlschlägt.",
         "SELECT s1.system_name as system_a, s2.system_name as system_b, c.connection_status FROM systems s1 LEFT JOIN communication_links c ON s1.id = c.system_a_id LEFT JOIN systems s2 ON c.system_b_id = s2.id WHERE c.connection_status IS NULL OR c.connection_status = 'failed'",
         "LEFT/RIGHT JOIN zeigen auch fehlende Verbindungen. IS NULL findet Kommunikationslücken.",
         "Bilder2/Kapitel27.png", 4),
        
        (28, "Schutz aktivieren", "Bedingte Aktionen", "IF EXISTS, UPDATE",
         "Sensoren haben eine potentielle Bedrohung erkannt. Lio muss Schutzmaßnahmen aktivieren.",
         "Aktiviere den Schutzschild, aber nur wenn eine Bedrohung erkannt wurde.",
         "UPDATE defense_systems SET shield_status = 'active', power_level = 100 WHERE EXISTS (SELECT 1 FROM threat_sensors WHERE threat_level > 5)",
         "IF EXISTS führt Aktionen nur bei erfüllten Bedingungen aus.",
         "Bilder2/Kapitel28.png", 4),
        
        (29, "Missionslog speichern", "Log-Erstellung", "TIMESTAMP, INSERT",
         "Lio muss alle wichtigen Ereignisse für den Missionsbericht dokumentieren.",
         "Erstelle einen abschließenden Missionsbericht mit allen wichtigen Ereignissen.",
         "INSERT INTO mission_log (log_type, description, timestamp, priority) SELECT 'MISSION_COMPLETE', 'Andromeda Mission erfolgreich abgeschlossen. Alle Systeme repariert, Rückflug vorbereitet.', datetime('now'), 1 UNION ALL SELECT 'SURVIVAL_SUMMARY', 'Überlebt: ' || (julianday('now') - julianday('2024-12-20')) || ' Tage auf Andromeda', datetime('now'), 1",
         "Zeitstempel dokumentieren wichtige Ereignisse für spätere Analyse.",
         "Bilder2/Kapitel29.png", 3),
        
        (30, "Startfreigabe", "Finale Komplexabfrage", "ALL, EXISTS, CASE",
         "Lio kann nur starten, wenn alle kritischen Systeme funktionsfähig sind.",
         "Prüfe alle Startbedingungen und gib nur bei Erfolg die Startfreigabe.",
         "SELECT CASE WHEN (SELECT COUNT(*) FROM system_status WHERE status = 'funktional' AND critical = 1) = (SELECT COUNT(*) FROM system_status WHERE critical = 1) AND (SELECT SUM(output_kw) FROM power_sources WHERE status = 'online') >= 500 AND EXISTS (SELECT 1 FROM navigation_system WHERE status = 'ready') THEN 'STARTFREIGABE ERTEILT - Willkommen zurück auf der Erde!' ELSE 'Startfreigabe verweigert - Kritische Systeme nicht bereit' END as start_status",
         "Komplexe Bedingungsprüfungen für kritische Entscheidungen. Das ist echte SQL-Power!",
         "Bilder2/Kapitel30.png", 5)
    ]
    
    cursor.executemany('''
        INSERT INTO kapitel (nummer, titel, beschreibung, sql_technik, story, aufgabe, loesung, hilfe, bild_pfad, schwierigkeit)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', kapitel_daten)
    
    # Beispiel-Daten für die Spieltabellen
    
    # System Logs
    system_log_daten = [
        (1, '2024-12-20 14:30:15', 'Navigation', 'INFO', 'Kurs angepasst auf Sektor 7'),
        (2, '2024-12-20 14:31:22', 'Antrieb', 'WARNING', 'Temperatur überschritten'),
        (3, '2024-12-20 14:32:01', 'Antrieb', 'CRITICAL', 'Kühlsystem ausgefallen'),
        (4, '2024-12-20 14:32:45', 'Antrieb', 'CRITICAL', 'Notabschaltung eingeleitet'),
        (5, '2024-12-20 14:33:12', 'Navigation', 'ERROR', 'Kontrollverlust - Absturz unvermeidlich'),
        (6, '2024-12-20 14:30:00', 'Lebenserhaltung', 'INFO', 'Alle Systeme normal'),
        (7, '2024-12-20 14:29:30', 'Kommunikation', 'WARNING', 'Schwaches Signal zur Erde'),
        (8, '2024-12-20 14:34:02', 'Datenbank', 'CORRUPTED', '###FEHLER### unlesbarer Eintrag'),
        (9, '2024-12-20 14:35:48', 'Sensorik', 'CORRUPTED', 'Datenstrom unterbrochen ###'),
        (10, '2024-12-20 14:36:10', 'Unbekannt', None, 'Log-Level verloren')
    ]
    
    cursor.executemany('INSERT INTO system_logs VALUES (?, ?, ?, ?, ?)', system_log_daten)
    
    # Energiequellen
    power_source_daten = [
        (1, 'Solarpanel Alpha', 'online', 150),
        (2, 'Solarpanel Beta', 'damaged', 0),
        (3, 'Thermogenerator 1', 'online', 200),
        (4, 'Thermogenerator 2', 'offline', 0),
        (5, 'Notbatterie', 'online', 50),
        (6, 'Hauptrektor', 'offline', 0)
    ]
    
    cursor.executemany('INSERT INTO power_sources VALUES (?, ?, ?, ?)', power_source_daten)
    
    # Bodenproben
    soil_sample_daten = [
        (1, 'Alpha-7', 2, 45),
        (2, 'Beta-3', 1, 78),
        (3, 'Gamma-1', 3, 23),
        (4, 'Delta-5', 1, 85),
        (5, 'Epsilon-2', 2, 67),
        (6, 'Zeta-9', 1, 92),
        (7, 'Eta-4', 3, 34)
    ]
    
    cursor.executemany('INSERT INTO soil_samples VALUES (?, ?, ?, ?)', soil_sample_daten)
    
    # Standorte
    location_daten = [
        ('Alpha-7', 'poor'),
        ('Beta-3', 'rich'),
        ('Gamma-1', 'toxic'),
        ('Delta-5', 'rich'),
        ('Epsilon-2', 'poor'),
        ('Zeta-9', 'rich'),
        ('Eta-4', 'toxic')
    ]
    
    cursor.executemany('INSERT INTO locations VALUES (?, ?)', location_daten)
    
    # Flora
    flora_daten = [
        (1, 'Kristallbeere', 1, 0, 'Beta-3'),
        (2, 'Giftdorn', 0, 1, 'Gamma-1'),
        (3, 'Energieblatt', 1, 0, 'Delta-5'),
        (4, 'Stachelwurz', 0, 1, 'Eta-4'),
        (5, 'Nährstoffknolle', 1, 0, 'Zeta-9'),
        (6, 'Leuchtmoos', 1, 0, 'Alpha-7'),
        (7, 'Säurepilz', 0, 1, 'Gamma-1')
    ]
    
    cursor.executemany('INSERT INTO flora VALUES (?, ?, ?, ?, ?)', flora_daten)
    
    # Essbare Pflanzen
    edible_plant_daten = [
        (1, 'Kristallbeere', 120, 'Frucht'),
        (2, 'Energieblatt', 80, 'Blatt'),
        (3, 'Nährstoffknolle', 200, 'Wurzel'),
        (4, 'Leuchtmoos', 30, 'Blatt'),
        (5, 'Süßwurzel', 150, 'Wurzel'),
        (6, 'Kraftfrucht', 180, 'Frucht')
    ]
    
    cursor.executemany('INSERT INTO edible_plants VALUES (?, ?, ?, ?)', edible_plant_daten)
    
    # Inventar
    inventory_daten = [
        (1, 'Tablet', 'Elektronik', 1, 'functional'),
        (2, 'Nahrungsration', 'Verbrauchsgut', 3, 'good'),
        (3, 'Wasserflasche', 'Verbrauchsgut', 2, 'good'),
        (4, 'Reparaturkit', 'Werkzeug', 1, 'damaged'),
        (5, 'Energiezelle', 'Elektronik', 4, 'functional'),
        (6, 'Multitool', 'Werkzeug', 1, 'good'),
        (7, 'Sauerstofffilter', 'Lebenserhaltung', 2, 'destroyed')
    ]
    
    cursor.executemany('INSERT INTO inventory VALUES (?, ?, ?, ?, ?)', inventory_daten)
    
    # Ersatzteile
    spare_parts_daten = [
        (1, 'Kühlsystem-Pumpe', 2, 0, 1),
        (2, 'Navigations-Chip', 1, 1, 2),
        (3, 'Energiekondensator', 3, 1, 1),
        (4, 'Antriebs-Düse', 1, 0, 1),
        (5, 'Sensorkabel', 5, 3, 3)
    ]
    
    cursor.executemany('INSERT INTO spare_parts VALUES (?, ?, ?, ?, ?)', spare_parts_daten)
    
    # System Status
    system_status_daten = [
        (1, 'Navigation', 'fehlerhaft', 150, 1),
        (2, 'Antrieb', 'offline', 200, 1),
        (3, 'Kommunikation', 'schwach', 50, 0),
        (4, 'Lebenserhaltung', 'funktional', 0, 0),
        (5, 'Energieversorgung', 'begrenzt', 75, 0)
    ]
    
    cursor.executemany('INSERT INTO system_status VALUES (?, ?, ?, ?, ?)', system_status_daten)
    
    # Weitere Beispieldaten für erweiterte Kapitel
    
    # Nachrichten für Kapitel 13, 21
    messages_daten = [
        (1, 'UNKNOWN', 'SOS - Rettung benötigt', '2024-12-20 15:00:00'),
        (2, 'ALIEN', 'Unbekannter Code: X7Y9Z2', '2024-12-20 15:15:00'),
        (3, 'DISTRESS', 'HELP - Energie wird knapp', '2024-12-20 15:30:00'),
        (4, 'SYSTEM', 'SOS Signal empfangen', '2024-12-20 15:45:00')
    ]
    cursor.executemany('INSERT INTO messages VALUES (?, ?, ?, ?)', messages_daten)
    
    # Sensordaten für Kapitel 14
    sensor_daten = [
        (1, 'GPS', -42.15, 178.32, '2024-12-20 14:30:00'),
        (2, 'GPS', -42.16, 178.33, '2024-12-20 14:35:00'),
        (3, 'TEMP', None, None, '2024-12-20 14:40:00')
    ]
    cursor.executemany('INSERT INTO sensor_data VALUES (?, ?, ?, ?, ?)', sensor_daten)
    
    # Luftqualität für Kapitel 18
    air_quality_daten = [
        (1, 18.5, 0.04, '2024-12-20 12:00:00'),
        (2, 19.2, 0.035, '2024-12-20 13:00:00'),
        (3, 18.8, 0.038, '2024-12-20 14:00:00'),
        (4, 19.5, 0.032, '2024-12-20 15:00:00')
    ]
    cursor.executemany('INSERT INTO air_quality VALUES (?, ?, ?, ?)', air_quality_daten)
    
    # Bewegungssensoren für Kapitel 19
    motion_daten = [
        (1, 'Nord-Sektor', 15, '2024-12-20 12:00:00'),
        (2, 'Ost-Sektor', 45, '2024-12-20 12:30:00'),
        (3, 'Süd-Sektor', 8, '2024-12-20 13:00:00'),
        (4, 'West-Sektor', 78, '2024-12-20 13:30:00')
    ]
    cursor.executemany('INSERT INTO motion_sensors VALUES (?, ?, ?, ?)', motion_daten)
    
    # Komponenten für Kapitel 15, 16
    components_daten = [
        (1, 'Hauptprozessor', 1, 1),
        (2, 'Speichermodul', 1, 1),
        (3, 'Kühleinheit', 1, 1),
        (4, 'Antriebsmotor', 2, 0),
        (5, 'Energiekern', 3, 1)
    ]
    cursor.executemany('INSERT INTO components VALUES (?, ?, ?, ?)', components_daten)
    
    # Werkbank
    cursor.execute('INSERT INTO workshop (status) VALUES (?)', ('inactive',))
    
    # KI-System für Kapitel 22
    ai_system_daten = [
        (1, None, None),
        (2, 'backup_memory', 75),
        (3, 'main_memory', None)
    ]
    cursor.executemany('INSERT INTO ai_system VALUES (?, ?, ?)', ai_system_daten)
    
    # Navigationspfade für Kapitel 23
    navigation_daten = [
        (1, 'current_position', 'energy_source_1', 5.2),
        (2, 'current_position', 'energy_source_2', 8.7),
        (3, 'energy_source_1', 'energy_source_3', 3.1),
        (4, 'energy_source_2', 'energy_source_3', 6.4)
    ]
    cursor.executemany('INSERT INTO navigation_paths VALUES (?, ?, ?, ?)', navigation_daten)
    
    # Navigationssystem
    cursor.execute('INSERT INTO navigation_system (status) VALUES (?)', ('offline',))
    
    # Treibstoffstationen für Kapitel 25
    fuel_stations_daten = [
        (1, 'Andromeda_Planet', 'Station_Alpha', 50.0, 200, 800),
        (2, 'Station_Alpha', 'Station_Beta', 75.0, 300, 1000),
        (3, 'Station_Beta', 'Earth', 120.0, 400, 600)
    ]
    cursor.executemany('INSERT INTO fuel_stations VALUES (?, ?, ?, ?, ?, ?)', fuel_stations_daten)
    
    # Item-Kategorien für Kapitel 26
    item_categories_daten = [
        (1, 'Tablet', 'Elektronik'),
        (2, 'Multitool', 'Werkzeug'),
        (3, 'Energiezelle', 'Elektronik'),
        (4, 'Nahrungsration', 'Verbrauchsgut')
    ]
    cursor.executemany('INSERT INTO item_categories VALUES (?, ?, ?)', item_categories_daten)
    
    # Systeme für Kapitel 27
    systems_daten = [
        (1, 'Navigation'),
        (2, 'Antrieb'),
        (3, 'Kommunikation'),
        (4, 'Lebenserhaltung')
    ]
    cursor.executemany('INSERT INTO systems VALUES (?, ?)', systems_daten)
    
    # Kommunikationslinks für Kapitel 27
    comm_links_daten = [
        (1, 1, 2, 'active'),
        (2, 1, 3, 'failed'),
        (3, 2, 4, 'active'),
        (4, 3, 4, None)
    ]
    cursor.executemany('INSERT INTO communication_links VALUES (?, ?, ?, ?)', comm_links_daten)
    
    # Verteidigungssystem
    cursor.execute('INSERT INTO defense_systems (shield_status, power_level) VALUES (?, ?)', ('inactive', 0))
    
    # Bedrohungssensoren für Kapitel 28
    threat_daten = [
        (1, 3, 'Unbekannt', '2024-12-20 14:00:00'),
        (2, 7, 'Meteorschauer', '2024-12-20 14:30:00')
    ]
    cursor.executemany('INSERT INTO threat_sensors VALUES (?, ?, ?, ?)', threat_daten)
    
    conn.commit()
    conn.close()
    print("Andromeda-Datenbank erfolgreich initialisiert!")

def get_db():
    """Verbindung zur Datenbank herstellen"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# Kontroll-Abfragen für Kapitel, deren Lösung Daten verändert (UPDATE/DELETE/INSERT).
# Der Datenbank-Zustand nach der Spieler-Eingabe wird mit dem Zustand nach der
# Musterlösung verglichen. Flüchtige Spalten (z.B. Zeitstempel) bleiben außen vor.
PRUEF_QUERIES = {
    10: 'SELECT id, subsystem, status FROM system_status ORDER BY id',
    12: 'SELECT id, subsystem, log_level, message FROM system_logs ORDER BY id',
    15: 'SELECT id, status FROM workshop ORDER BY id',
    16: 'SELECT item_name, category, quantity FROM inventory ORDER BY item_name, category, quantity',
    21: 'SELECT type, COUNT(*) FROM messages GROUP BY type ORDER BY type',
    22: 'SELECT id, memory_bank, processing_power FROM ai_system ORDER BY id',
    26: 'SELECT id, item_name, category FROM inventory ORDER BY id',
    28: 'SELECT id, shield_status, power_level FROM defense_systems ORDER BY id',
    29: 'SELECT COUNT(*) FROM mission_log',
}

# Schutz der Spiel-Datenbank: destruktive Kommandos und Zugriffe auf
# Spiel-Meta-Tabellen sind für Spieler-Eingaben gesperrt.
VERBOTENE_SQL = re.compile(
    r'\b(DROP|ALTER|ATTACH|DETACH|PRAGMA|VACUUM|REINDEX|TRIGGER|kapitel|spieler_fortschritt)\b',
    re.IGNORECASE
)

@app.route('/')
def index():
    """Startseite des Andromeda-Spiels"""
    return render_template('andromeda_index.html')

@app.route('/start_game', methods=['POST'])
def start_game():
    """Spiel starten oder fortsetzen"""
    spieler_name = (request.json.get('spieler_name') or '').strip() or 'Lio'
    # Name auf sinnvolle Länge begrenzen
    spieler_name = spieler_name[:40]
    
    conn = get_db()
    cursor = conn.cursor()
    
    # Prüfe ob Spieler bereits existiert
    cursor.execute('SELECT * FROM spieler_fortschritt WHERE spieler_name = ?', (spieler_name,))
    spieler = cursor.fetchone()
    
    if not spieler:
        # Neuer Spieler
        cursor.execute('''
            INSERT INTO spieler_fortschritt (spieler_name, aktuelles_kapitel, punkte)
            VALUES (?, 1, 0)
        ''', (spieler_name,))
        aktuelles_kapitel = 1
        punkte = 0
    else:
        # Bestehender Spieler
        aktuelles_kapitel = spieler['aktuelles_kapitel']
        punkte = spieler['punkte']
    
    conn.commit()
    conn.close()
    
    session['spieler_name'] = spieler_name
    
    return jsonify({
        'success': True,
        'spieler_name': spieler_name,
        'aktuelles_kapitel': aktuelles_kapitel,
        'punkte': punkte
    })

def get_spieler_fortschritt(cursor):
    """Hole den Fortschritt des aktuellen Spielers (oder None)"""
    spieler_name = session.get('spieler_name', 'Lio')
    cursor.execute('SELECT * FROM spieler_fortschritt WHERE spieler_name = ?', (spieler_name,))
    return cursor.fetchone()

def max_erlaubtes_kapitel(spieler):
    """Bis zu welchem Kapitel darf der aktuelle Spieler spielen?"""
    if DEV_MODE:
        return ANZAHL_KAPITEL
    if spieler:
        return min(spieler['aktuelles_kapitel'], ANZAHL_KAPITEL)
    return 1

@app.route('/kapitel/<int:kapitel_nr>')
def kapitel(kapitel_nr):
    """Zeige ein bestimmtes Kapitel"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Hole Kapitel-Informationen
    cursor.execute('SELECT * FROM kapitel WHERE nummer = ?', (kapitel_nr,))
    kapitel_info = cursor.fetchone()
    
    if not kapitel_info:
        conn.close()
        return "Kapitel nicht gefunden", 404
    
    # Hole Spieler-Fortschritt
    spieler = get_spieler_fortschritt(cursor)
    conn.close()
    
    # Kapitel-Sperre: Spieler dürfen nur bis zu ihrem Fortschritt spielen
    max_kapitel = max_erlaubtes_kapitel(spieler)
    if kapitel_nr > max_kapitel:
        return redirect(f'/kapitel/{max_kapitel}')
    
    return render_template('andromeda_kapitel.html', 
                         kapitel=kapitel_info, 
                         spieler=spieler,
                         max_kapitel=max_kapitel,
                         dev_mode=DEV_MODE)

@app.route('/execute_sql', methods=['POST'])
def execute_sql():
    """Führe SQL-Abfrage aus und prüfe Ergebnis"""
    data = request.json
    sql_query = data.get('sql_query', '').strip()
    kapitel_nr = data.get('kapitel_nr')
    
    if not sql_query:
        return jsonify({'success': False, 'error': 'Keine SQL-Abfrage eingegeben'})
    
    if VERBOTENE_SQL.search(sql_query):
        return jsonify({'success': False, 'error': 'Dieses SQL-Kommando ist im Spiel nicht erlaubt.'})
    
    conn = get_db()
    cursor = conn.cursor()
    
    try:
        # Hole erwartete Lösung
        cursor.execute('SELECT loesung FROM kapitel WHERE nummer = ?', (kapitel_nr,))
        kapitel_info = cursor.fetchone()
        
        if not kapitel_info:
            conn.close()
            return jsonify({'success': False, 'error': 'Kapitel nicht gefunden'})
        
        # Kapitel-Sperre auch beim Ausführen durchsetzen
        spieler = get_spieler_fortschritt(cursor)
        if kapitel_nr > max_erlaubtes_kapitel(spieler):
            conn.close()
            return jsonify({'success': False, 'error': 'Dieses Kapitel ist noch nicht freigeschaltet.'})
        
        erwartete_loesung = kapitel_info['loesung']
        pruef_query = PRUEF_QUERIES.get(kapitel_nr)
        
        if pruef_query:
            # Mutations-Kapitel (UPDATE/DELETE/INSERT):
            # 1. Musterlösung ausführen und Ziel-Zustand festhalten, dann zurückrollen
            cursor.execute(erwartete_loesung)
            cursor.execute(pruef_query)
            erwarteter_zustand = [tuple(str(val) for val in row) for row in cursor.fetchall()]
            conn.rollback()
            
            # 2. Spieler-Eingabe ausführen und erreichten Zustand vergleichen
            cursor.execute(sql_query)
            benutzer_ergebnis = cursor.fetchall()
            benutzer_spalten = [description[0] for description in cursor.description] if cursor.description else []
            cursor.execute(pruef_query)
            aktueller_zustand = [tuple(str(val) for val in row) for row in cursor.fetchall()]
            
            ergebnis_korrekt = (aktueller_zustand == erwarteter_zustand)
        else:
            # SELECT-Kapitel: Ergebnismengen vergleichen
            cursor.execute(sql_query)
            benutzer_ergebnis = cursor.fetchall()
            benutzer_spalten = [description[0] for description in cursor.description] if cursor.description else []
            
            cursor.execute(erwartete_loesung)
            erwartetes_ergebnis = cursor.fetchall()
            
            ergebnis_korrekt = (len(benutzer_ergebnis) == len(erwartetes_ergebnis))
            
            if ergebnis_korrekt:
                # Detaillierter Vergleich Zeile für Zeile
                for benutzer_row, erwartete_row in zip(benutzer_ergebnis, erwartetes_ergebnis):
                    benutzer_werte = [str(val) for val in benutzer_row]
                    erwartete_werte = [str(val) for val in erwartete_row]
                    if benutzer_werte != erwartete_werte:
                        ergebnis_korrekt = False
                        break
        
        # Formatiere Ergebnisse für Anzeige
        if benutzer_ergebnis:
            spalten = benutzer_spalten
            formatierte_ergebnisse = []
            for row in benutzer_ergebnis:
                formatierte_ergebnisse.append(dict(zip(spalten, row)))
        else:
            formatierte_ergebnisse = []
            spalten = []
        
        if ergebnis_korrekt:
            # Punkte vergeben und Fortschritt aktualisieren
            spieler_name = session.get('spieler_name', 'Lio')
            cursor.execute('''
                UPDATE spieler_fortschritt 
                SET punkte = punkte + 10, 
                    aktuelles_kapitel = CASE 
                        WHEN aktuelles_kapitel = ? THEN ? + 1 
                        ELSE aktuelles_kapitel 
                    END,
                    letzte_aktivitaet = CURRENT_TIMESTAMP
                WHERE spieler_name = ?
            ''', (kapitel_nr, kapitel_nr, spieler_name))
            conn.commit()
        else:
            # Falsche Antworten dürfen keine Daten verändern
            conn.rollback()
        
        conn.close()
        
        # Fehlversuche je Kapitel zählen - nach genug Versuchen wird die Lösung freigegeben
        fehlversuche = session.get('fehlversuche', {})
        kapitel_key = str(kapitel_nr)
        if ergebnis_korrekt:
            fehlversuche.pop(kapitel_key, None)
        else:
            fehlversuche[kapitel_key] = fehlversuche.get(kapitel_key, 0) + 1
        session['fehlversuche'] = fehlversuche
        anzahl_fehlversuche = fehlversuche.get(kapitel_key, 0)
        loesung_verfuegbar = DEV_MODE or anzahl_fehlversuche >= MAX_FEHLVERSUCHE
        
        if ergebnis_korrekt:
            meldung = 'Excellent! Lio kann weitermachen.'
        elif loesung_verfuegbar:
            meldung = 'Nicht ganz richtig. Du kannst dir jetzt die Lösung anzeigen lassen.'
        else:
            verbleibend = MAX_FEHLVERSUCHE - anzahl_fehlversuche
            meldung = f'Nicht ganz richtig. Versuche es nochmal. (Noch {verbleibend} Versuch{"e" if verbleibend != 1 else ""} bis zur Lösungshilfe)'
        
        return jsonify({
            'success': True,
            'correct': ergebnis_korrekt,
            'results': formatierte_ergebnisse,
            'columns': spalten,
            'fehlversuche': anzahl_fehlversuche,
            'loesung_verfuegbar': loesung_verfuegbar,
            'message': meldung
        })
        
    except sqlite3.Error as e:
        conn.close()
        return jsonify({
            'success': False,
            'error': f'SQL-Fehler: {str(e)}'
        })
    
    except Exception as e:
        conn.close()
        return jsonify({
            'success': False,
            'error': f'Unerwarteter Fehler: {str(e)}'
        })

@app.route('/get_loesung/<int:kapitel_nr>')
def get_loesung(kapitel_nr):
    """Zeige die Musterlösung - erst nach genug Fehlversuchen (im Dev-Modus sofort)"""
    anzahl_fehlversuche = session.get('fehlversuche', {}).get(str(kapitel_nr), 0)
    
    if not DEV_MODE and anzahl_fehlversuche < MAX_FEHLVERSUCHE:
        verbleibend = MAX_FEHLVERSUCHE - anzahl_fehlversuche
        return jsonify({
            'success': False,
            'error': f'Die Lösung wird erst nach {MAX_FEHLVERSUCHE} Fehlversuchen freigegeben. Noch {verbleibend} Versuch{"e" if verbleibend != 1 else ""}.'
        })
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT loesung FROM kapitel WHERE nummer = ?', (kapitel_nr,))
    kapitel_info = cursor.fetchone()
    conn.close()
    
    if kapitel_info:
        return jsonify({'success': True, 'loesung': kapitel_info['loesung']})
    return jsonify({'success': False, 'error': 'Kapitel nicht gefunden'})

@app.route('/admin/reset_spiel', methods=['POST'])
def admin_reset_spiel():
    """Setze das komplette Spiel zurück (nur im Entwicklermodus)"""
    if not DEV_MODE:
        return jsonify({'success': False, 'error': 'Reset ist nur im Entwicklermodus (ANDROMEDA_DEV=1) erlaubt.'}), 403
    
    init_database()
    session.clear()
    return jsonify({'success': True, 'message': 'Spiel wurde zurückgesetzt. Alle Spielstände und Tabellen sind wieder im Ausgangszustand.'})

@app.route('/get_help/<int:kapitel_nr>')
def get_help(kapitel_nr):
    """Hole Hilfe für ein Kapitel"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Hilfe nur für freigeschaltete Kapitel
    spieler = get_spieler_fortschritt(cursor)
    if kapitel_nr > max_erlaubtes_kapitel(spieler):
        conn.close()
        return jsonify({'success': False, 'error': 'Dieses Kapitel ist noch nicht freigeschaltet.'})
    
    cursor.execute('SELECT hilfe FROM kapitel WHERE nummer = ?', (kapitel_nr,))
    kapitel_info = cursor.fetchone()
    
    conn.close()
    
    if kapitel_info:
        return jsonify({'success': True, 'help': kapitel_info['hilfe']})
    else:
        return jsonify({'success': False, 'error': 'Kapitel nicht gefunden'})

@app.route('/fortschritt')
def fortschritt():
    """Zeige Spieler-Fortschritt"""
    spieler_name = session.get('spieler_name', 'Lio')
    
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM spieler_fortschritt WHERE spieler_name = ?', (spieler_name,))
    spieler = cursor.fetchone()
    
    cursor.execute('SELECT COUNT(*) as total FROM kapitel')
    total_kapitel = cursor.fetchone()['total']
    
    conn.close()
    
    if spieler:
        return render_template('andromeda_fortschritt.html', 
                             spieler=spieler, 
                             total_kapitel=total_kapitel,
                             dev_mode=DEV_MODE)
    else:
        return "Spieler nicht gefunden", 404

@app.route('/datenbank_explorer')
def datenbank_explorer():
    """Zeige alle verfügbaren Tabellen und deren Inhalte"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Hole alle Tabellennamen (außer Spiel-Meta-Tabellen)
    cursor.execute("""
        SELECT name FROM sqlite_master 
        WHERE type='table' 
        AND name NOT IN ('spieler_fortschritt', 'kapitel')
        AND name NOT LIKE 'sqlite_%'
        ORDER BY name
    """)
    
    tabellen = cursor.fetchall()
    tabellen_info = {}
    
    for tabelle in tabellen:
        tabellen_name = tabelle['name']
        
        # Hole Spalten-Info
        cursor.execute(f"PRAGMA table_info({tabellen_name})")
        spalten = cursor.fetchall()
        
        # Hole erste 10 Zeilen als Beispiel
        cursor.execute(f"SELECT * FROM {tabellen_name} LIMIT 10")
        daten = cursor.fetchall()
        
        tabellen_info[tabellen_name] = {
            'spalten': spalten,
            'daten': daten
        }
    
    conn.close()
    
    return render_template('andromeda_explorer.html', tabellen=tabellen_info)

if __name__ == '__main__':
    # Initialisiere Datenbank falls sie nicht existiert
    if not os.path.exists(DB_PATH):
        print("Erstelle Andromeda-Datenbank...")
        init_database()
    
    print("Starte SQL-Adventure: Mission Andromeda")
    if DEV_MODE:
        print("ENTWICKLERMODUS aktiv: alle Kapitel freigeschaltet, Loesungen einsehbar, Reset erlaubt")
    print("Oeffne http://localhost:5000 in deinem Browser")
    production = os.environ.get('FLASK_ENV', 'development') == 'production'
    host = os.environ.get('FLASK_RUN_HOST', '0.0.0.0' if production else '127.0.0.1')
    port = int(os.environ.get('PORT', '5000'))
    if production:
        # Produktionsbetrieb: stabiler WSGI-Server statt Flask-Dev-Server
        from waitress import serve
        serve(app, host=host, port=port)
    else:
        app.run(debug=True, host=host, port=port)
