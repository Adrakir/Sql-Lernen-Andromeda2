#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Mission Andromeda - Das Echo der Zeit
Ein interaktives SQL-Lernspiel für Schüler

Basierend auf der originalen Elara-Geschichte
von einem talentierten Autor.
"""

import logging
import sqlite3
from flask import Flask, render_template, request, jsonify, send_from_directory
import json
import re
import os

# Logging konfigurieren
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Flask-App initialisieren
app = Flask(__name__)
app.config['SECRET_KEY'] = 'andromeda-mission-2447'

# Globale Variablen
DATABASE = 'andromeda.db'
conn = None
cursor = None

def init_andromeda_datenbank():
    """Initialisiert die Andromeda-Datenbank mit allen Tabellen und Beispieldaten."""
    global conn, cursor
    
    print("📊 Initialisiere Andromeda-Datenbank...")
    
    conn = sqlite3.connect('andromeda.db')
    cursor = conn.cursor()
    
    # Crew-Tabelle für Personalmanagement
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS crew (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        rang TEXT,
        spezialisierung TEXT,
        erfahrung INTEGER,
        status TEXT DEFAULT 'aktiv',
        standort TEXT DEFAULT 'Pioneer'
    )''')
    
    # Systeme-Tabelle für Schiffsmanagement
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS systeme (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        status TEXT,
        energie_level INTEGER,
        prioritaet INTEGER
    )''')
    
    # Ressourcen-Tabelle für Überlebensmanagement
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS ressourcen (
        id INTEGER PRIMARY KEY,
        material TEXT NOT NULL,
        menge INTEGER,
        standort TEXT,
        qualitaet TEXT
    )''')
    
    # Planeten-Tabelle für Exploration
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS planeten (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        typ TEXT,
        atmosphaere TEXT,
        temperatur INTEGER,
        bewohnbar BOOLEAN
    )''')
    
    # Signale-Tabelle für Kommunikation
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS signale (
        id INTEGER PRIMARY KEY,
        quelle TEXT,
        frequenz REAL,
        staerke INTEGER,
        zeitstempel TEXT,
        entschlüsselt BOOLEAN DEFAULT 0
    )''')
    
    # Beispieldaten einfügen - Crew (nur wenn leer)
    cursor.execute("SELECT COUNT(*) FROM crew")
    if cursor.fetchone()[0] == 0:
        crew_daten = [
            (1, 'Elara Renner', 'Kadettin', 'Navigation & KI-Systeme', 2, 'aktiv', 'Pioneer'),
            (2, 'Captain Eva Rostova', 'Kapitänin', 'Kommando', 15, 'verletzt', 'Krankenstation'),
            (3, 'Dr. Marcus Chen', 'Chefmediziner', 'Medizin', 12, 'vermisst', 'unbekannt'),
            (4, 'Sarah Mills', 'Ingenieurin', 'Antriebssysteme', 8, 'aktiv', 'Maschinenraum'),
            (5, 'Kepler', 'Begleiter', 'Spürhund & Gefährte', 5, 'aktiv', 'bei Elara')
        ]
        
        cursor.executemany('''
        INSERT INTO crew (id, name, rang, spezialisierung, erfahrung, status, standort)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', crew_daten)

    # System-Daten (nur wenn leer)
    cursor.execute("SELECT COUNT(*) FROM systeme")
    if cursor.fetchone()[0] == 0:
        system_daten = [
            (1, 'Faltungs-Antrieb', 'zerstört', 0, 1),
            (2, 'Navigationssystem', 'offline', 15, 2),
            (3, 'Kommunikationsarray', 'gestört', 30, 3),
            (4, 'Lebenserhaltung', 'stabil', 85, 1),
            (5, 'Hauptenergie-Kern', 'kritisch', 45, 1),
            (6, 'Defensiv-Schilde', 'offline', 0, 2),
            (7, 'Langstrecken-Sensoren', 'teilweise aktiv', 60, 2)
        ]
        
        cursor.executemany('''
        INSERT INTO systeme (id, name, status, energie_level, prioritaet)
        VALUES (?, ?, ?, ?, ?)
        ''', system_daten)

    # Ressourcen-Daten
    cursor.execute("SELECT COUNT(*) FROM ressourcen")
    if cursor.fetchone()[0] == 0:
        ressourcen_daten = [
            (1, 'Titanlegierung', 45, 'Lagerraum A', 'hoch'),
            (2, 'Energiekristalle', 12, 'Maschinenraum', 'mittel'),
            (3, 'Nahrungskonzentrat', 89, 'Vorratsraum', 'gut'),
            (4, 'Sauerstoff-Filter', 6, 'Lebenserhaltung', 'kritisch'),
            (5, 'Quantenprozessoren', 3, 'Kommandozentrale', 'ausgezeichnet')
        ]
        
        cursor.executemany('''
        INSERT INTO ressourcen (id, material, menge, standort, qualitaet)
        VALUES (?, ?, ?, ?, ?)
        ''', ressourcen_daten)

    # Planeten-Daten
    cursor.execute("SELECT COUNT(*) FROM planeten")
    if cursor.fetchone()[0] == 0:
        planeten_daten = [
            (1, 'Andromeda-7', 'Gestein', 'Stickstoff-Sauerstoff', -2, 1),
            (2, 'Kepler-442b', 'Erdähnlich', 'Sauerstoff-reich', 18, 1),
            (3, 'Proxima Centauri b', 'Eisig', 'Methan-Spuren', -89, 0),
            (4, 'Wolf 1061c', 'Gasriese', 'Wasserstoff', -156, 0),
            (5, 'Tau Ceti e', 'Ozean', 'Wasserdampf', 45, 1)
        ]
        
        cursor.executemany('''
        INSERT INTO planeten (id, name, typ, atmosphaere, temperatur, bewohnbar)
        VALUES (?, ?, ?, ?, ?, ?)
        ''', planeten_daten)
    
    # Signal-Daten
    cursor.execute("SELECT COUNT(*) FROM signale")
    if cursor.fetchone()[0] == 0:
        signal_daten = [
            (1, 'Pioneer Notfallsignal', 121.5, 45, '2447-03-15 14:23', 1),
            (2, 'Unbekannte Alien-Quelle', 88.2, 78, '2447-03-16 09:12', 0),
            (3, 'Kristall-Resonanz-Echo', 156.7, 23, '2447-03-16 18:45', 0),
            (4, 'USS Kormoran Notfallruf', 203.4, 67, '2447-02-28 11:30', 1),
            (5, 'Planetare Interferenz', 95.8, 34, '2447-03-17 02:15', 0)
        ]
        
        cursor.executemany('''
        INSERT INTO signale (id, quelle, frequenz, staerke, zeitstempel, entschlüsselt)
        VALUES (?, ?, ?, ?, ?, ?)
        ''', signal_daten)
    
    conn.commit()
    conn.close()
    print("✅ Mission Andromeda Datenbank erfolgreich initialisiert!")

# Story-Daten für Mission Andromeda (basierend auf originaler Elara-Geschichte)
STORY_DATA = {
    1: {
        'title': 'Notlandung auf Andromeda-7',
        'story': 'Die Realität hatte nicht genug Platz für ihren Fehler. Was als glorreicher Testlauf begann, endete in Chaos. Die Pioneer wurde aus dem bekannten Raum gerissen und in eine wirbelnde Singularität geschleudert. Elara verlor das Bewusstsein. Als sie wieder zu sich kam, fühlte sie Sand. Salziger Dunst lag in der Luft, und irgendwo knisterte eine Sicherung.\n\nDie Pioneer lag schief, eingebettet in das Becken eines ausgetrockneten Salzmeeres. Der Himmel war fremd, doppelte Monde blickten herab. Ein violettes Leuchten durchzog die Atmosphäre.',
        'task': 'Elara muss den Zustand ihrer Crew überprüfen. Finde heraus, wer noch an Bord ist und in welchem Zustand sie sich befinden.',
        'hint': 'Verwende SELECT * FROM um alle Spalten einer Tabelle anzuzeigen',
        'image': 'Bild1.png',
        'expected_queries': ['SELECT * FROM crew', 'select * from crew']
    },
    2: {
        'title': 'Fremde Schatten',
        'story': 'Die Tage verstrichen wie Nebel durch das zerborstene Innere der Pioneer. Während Eva sich in der medizinischen Sektion langsam erholte, übernahm Elara immer mehr Aufgaben. Von der erhöhten Position auf der Kommandoveranda aus konnte sie weit in die Ebene blicken – eine zerklüftete Landschaft aus schwarzen Steinen, staubigen Ebenen und kristallinen Erhebungen, die in der Dämmerung zu leuchten schienen.',
        'task': 'Elara programmiert ihren Armreif, um ein Kartensystem aufzubauen. Sie muss die Schiffssysteme analysieren, die noch funktionsfähig sind.',
        'hint': 'Du kannst bestimmte Spalten auswählen mit SELECT spalte1, spalte2 FROM',
        'image': 'Bild2.png',
        'expected_queries': ['SELECT name, status FROM systeme WHERE energie_level > 0', 'SELECT * FROM systeme WHERE energie_level > 0']
    },
    3: {
        'title': 'Der Kristallwald',
        'story': 'Sie marschierten nach Westen. Der Boden wurde dunkler, härter. Nach etwa vier Kilometern begann sich die Landschaft zu verändern. Der Kristallwald lag wie ein gefrorener Regenbogen vor ihnen. Stacheln aus halbtransparentem Gestein ragten in seltsamen Mustern aus dem Boden, einige über zwanzig Meter hoch. Zwischen ihnen wuchsen pilzartige Formationen, die bei Berührung vibrierten.',
        'task': 'Elara entdeckt, dass sie Ressourcen für Reparaturen benötigt. Finde alle verfügbaren Materialien und zeige Menge und Standort an.',
        'hint': 'Du kannst mehrere Spalten durch Kommas getrennt auswählen',
        'image': 'Bild3.png',
        'expected_queries': ['SELECT material, menge, standort FROM ressourcen', 'SELECT * FROM ressourcen']
    },
    4: {
        'title': 'Ein Hinweis im Staub',
        'story': 'Das Wrackteil lag da wie ein Knochen eines uralten Tieres, halb verborgen unter kristallinem Sand und der Zeit. Ein Seriencode war eingraviert: "Modell 4-Zeta-89 der Nordkolonie-Flotte". U.S.S. Kormoran – Vermisst im Jahr 2447. Letzter bekannter Standort: Andromeda-Sektor. Sie ist auch hier abgestürzt.',
        'task': 'Elara sucht nach Signalen anderer Raumschiffe. Finde alle empfangenen Signale und deren Quellen.',
        'hint': 'Nutze SELECT um bestimmte Informationen aus einer Tabelle zu holen',
        'image': 'Bild4.png',
        'expected_queries': ['SELECT quelle, frequenz, staerke FROM signale', 'SELECT * FROM signale']
    },
    5: {
        'title': 'Die Stille vor dem Sturm',
        'story': 'Der Wind kam am sechsten Tag nach dem Fund. Es begann mit einem Summen in der metallenen Außenhaut der Pioneer. Dann folgte ein flaches Dröhnen. Etwas regte sich in der Atmosphäre von Andromeda-7. Rechteckige Schatten zogen sich über die oberen Luftschichten. Als würde der Himmel selbst gescannt.',
        'task': 'Ein elektromagnetischer Puls hat die Systeme gestört. Elara muss alle Systeme mit kritischem Status finden.',
        'hint': 'Verwende WHERE mit = für exakte Übereinstimmungen',
        'image': 'Bild5.png',
        'expected_queries': ['SELECT * FROM systeme WHERE status = "kritisch"', "SELECT * FROM systeme WHERE status = 'kritisch'"]
    },
    6: {
        'title': 'Das Auge im Sand',
        'story': 'Das Leuchten blieb. Die ganze Nacht über. Kein Wackeln. Kein Pulsieren mehr. Nur eine konstante, starre Präsenz. Wie ein elektronisches Auge, das durch die Dunkelheit hindurch sah. Am Morgen war das Licht verschwunden. Es hatte sich nicht zurückgezogen, nicht ausgeschaltet. Es war einfach… nicht mehr da.',
        'task': 'Elara findet eine Gravur unter dem Metalltrümmer: "Sie sind unter uns. Schweigend. Wartend." Sie muss alle entschlüsselten Signale untersuchen.',
        'hint': 'Für Wahrheitswerte verwende 1 für wahr und 0 für falsch',
        'image': 'Bild6.png',
        'expected_queries': ['SELECT * FROM signale WHERE entschlüsselt = 1']
    },
    7: {
        'title': 'Jägerin im Schatten',
        'story': 'Es war kein Erkundungsgang mehr. Es war eine Operation. Sie wusste nun, dass sie nicht allein waren – und dass das, was sie beobachteten, möglicherweise nicht nur beobachtete, sondern berechnete. Sie fand ein zweites Fragment mit einem stilisierten Auge-Symbol, eingerahmt von einer elliptischen Spirale.',
        'task': 'Elara entdeckt Korrelationen in den Signaldaten. Sortiere alle Signale nach ihrer Stärke, um Muster zu erkennen.',
        'hint': 'ORDER BY sortiert Ergebnisse. Verwende ASC für aufsteigend oder DESC für absteigend',
        'image': 'Bild7.png',
        'expected_queries': ['SELECT * FROM signale ORDER BY staerke', 'SELECT * FROM signale ORDER BY staerke ASC', 'SELECT * FROM signale ORDER BY staerke DESC']
    },
    8: {
        'title': 'Die Kammer der Stimmen',
        'story': 'Das Licht kroch wie flüssiges Quecksilber unter ihren Füßen entlang. Der Boden öffnete sich mit einem kaum hörbaren Klicken. Ein Spalt. Der Fels teilte sich wie Haut, entblößte einen schmalen Gang. Die Kammer war kühl, feucht, fremd. Die Wände pulsierten in einem Rhythmus von Systematik.',
        'task': 'In der unterirdischen Kammer muss Elara die Anzahl verschiedener Signalquellen zählen, um das Muster zu verstehen.',
        'hint': 'COUNT(*) zählt die Anzahl aller Zeilen in einer Tabelle',
        'image': 'Bild8.png',
        'expected_queries': ['SELECT COUNT(*) FROM signale']
    },
    9: {
        'title': 'Verschlüsselte Pfade',
        'story': 'Der Schnee war noch da, als Elara zurück zur Pioneer trat – Siliziumflocken, die nicht nur Licht reflektierten, sie verzögerten es. Die Archive waren nicht nur ein Ort. Sie waren ein Interface in die Struktur der Zeit selbst. Die Zyklischen hatten Bewusstsein digitalisiert und in Fragmente über Äonen hinweg verstreut.',
        'task': 'Elara findet eine Zeitmarkierung in den Daten. Finde alle Crew-Mitglieder, die noch aktiv sind.',
        'hint': 'Filtere mit WHERE nach bestimmten Werten in einer Spalte',
        'image': 'Bild9.png',
        'expected_queries': ['SELECT * FROM crew WHERE status = "aktiv"', "SELECT * FROM crew WHERE status = 'aktiv'"]
    },
    10: {
        'title': 'Jenseits des Fensters',
        'story': 'Sie erreichten den Scheitelpunkt eines Plateaus. Dort lag das Fenster – keine Tür, keine Konstruktion, sondern eine Zone. Die Luft war dort dicker, glänzender. Die Umgebung im Inneren des Fensters flimmerte – ein Wald, aber nicht der ihre. Eine andere Zeit. Ein anderes Jetzt. Und da – in der Ferne – das Wrack. Die USS Kormoran.',
        'task': 'Elara betritt das Temporalfenster und erreicht die Kormoran. Überprüfe alle Systeme mit der höchsten Priorität.',
        'hint': 'LIMIT begrenzt die Anzahl der Ergebnisse. DESC sortiert absteigend (höchste zuerst)',
        'image': 'Bild10.png',
        'expected_queries': ['SELECT * FROM systeme ORDER BY prioritaet DESC LIMIT 3', 'SELECT * FROM systeme WHERE prioritaet = 1']
    }
}

# Flask-Routen

# Route für die Startseite
@app.route('/andromeda')
def andromeda_index():
    return render_template('andromeda_index.html')

# Route für das Spiel-Interface
@app.route('/andromeda-spiel')
def andromeda_game():
    return render_template('andromeda_game.html')

# Statische Bilder für Andromeda
@app.route('/bilder3/<path:filename>')
def bilder3(filename):
    return send_from_directory('Bilder3', filename)

# API: Kapitel-Daten abrufen
@app.route('/api/andromeda/chapter/<int:chapter_id>')
def get_chapter(chapter_id):
    """Gibt die Daten für ein bestimmtes Kapitel zurück."""
    try:
        if chapter_id not in STORY_DATA:
            return jsonify({'error': f'Kapitel {chapter_id} nicht gefunden'})
        
        chapter = STORY_DATA[chapter_id].copy()
        # Entferne die erwarteten Lösungen aus der API-Antwort
        if 'expected_queries' in chapter:
            del chapter['expected_queries']
        
        return jsonify(chapter)
        
    except Exception as e:
        logger.error(f"Fehler beim Abrufen von Kapitel {chapter_id}: {e}")
        return jsonify({'error': 'Fehler beim Laden des Kapitels'})

# API: SQL-Abfrage ausführen
@app.route('/api/andromeda/execute', methods=['POST'])
def execute_sql():
    """Führt eine SQL-Abfrage aus und validiert sie."""
    try:
        data = request.get_json()
        query = data.get('query', '').strip()
        chapter = data.get('chapter', 1)
        
        if not query:
            return jsonify({'error': 'Keine SQL-Abfrage angegeben'})
        
        # SQL-Injection-Schutz (vereinfacht)
        dangerous_keywords = ['DROP', 'DELETE', 'INSERT', 'UPDATE', 'ALTER', 'CREATE']
        query_upper = query.upper()
        for keyword in dangerous_keywords:
            if keyword in query_upper:
                return jsonify({'error': f'Befehl "{keyword}" ist nicht erlaubt'})
        
        # Datenbankverbindung für Abfrage
        conn = sqlite3.connect(DATABASE)
        conn.row_factory = sqlite3.Row  # Ermöglicht den Zugriff auf Spalten nach Namen
        cursor = conn.cursor()
        
        # Abfrage ausführen
        cursor.execute(query)
        rows = cursor.fetchall()
        
        # Ergebnisse in Dictionary-Format konvertieren
        results = []
        for row in rows:
            results.append(dict(row))
        
        conn.close()
        
        # Validierung der Lösung
        success = False
        points = 0
        message = "Abfrage erfolgreich ausgeführt."
        
        if chapter in STORY_DATA:
            expected_queries = STORY_DATA[chapter].get('expected_queries', [])
            # Einfache Validierung - in echter Anwendung wäre das komplexer
            for expected in expected_queries:
                if query.lower().strip().replace('"', "'") == expected.lower().strip().replace('"', "'"):
                    success = True
                    points = 10
                    message = "Perfekt! Du hast die Aufgabe gelöst!"
                    break
        
        return jsonify({
            'data': results,
            'success': success,
            'points': points,
            'message': message,
            'query': query
        })
        
    except sqlite3.Error as e:
        return jsonify({'error': f'SQL-Fehler: {str(e)}'})
    except Exception as e:
        logger.error(f"Fehler bei SQL-Ausführung: {e}")
        return jsonify({'error': 'Unerwarteter Fehler bei der Abfrage'})

# API: Tabellen-Struktur abrufen
@app.route('/api/andromeda/table/<table_name>')
def get_table_structure(table_name):
    """Gibt die Struktur einer Tabelle zurück."""
    try:
        # Sichere Tabellennamen
        allowed_tables = ['crew', 'systeme', 'ressourcen', 'planeten', 'signale']
        
        if table_name not in allowed_tables:
            return jsonify({'error': f'Tabelle "{table_name}" nicht verfügbar'})
        
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        
        # Hole Spaltendefinitionen
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = []
        for row in cursor.fetchall():
            columns.append({
                'name': row[1],
                'type': row[2],
                'not_null': bool(row[3]),
                'default': row[4],
                'primary_key': bool(row[5])
            })
        
        # Hole Beispieldaten (erste 5 Zeilen)
        cursor.execute(f"SELECT * FROM {table_name} LIMIT 5")
        column_names = [description[0] for description in cursor.description]
        sample_data = []
        for row in cursor.fetchall():
            sample_data.append(dict(zip(column_names, row)))
        
        conn.close()
        
        return jsonify({
            'table_name': table_name,
            'columns': columns,
            'sample_data': sample_data
        })
        
    except Exception as e:
        logger.error(f"Fehler beim Abrufen der Tabellenstruktur: {e}")
        return jsonify({'error': 'Fehler beim Laden der Tabellenstruktur'})

# API: Spieldaten abrufen
@app.route('/api/andromeda/game-data')
def get_game_data():
    """Gibt allgemeine Spieldaten zurück."""
    try:
        return jsonify({
            'total_chapters': len(STORY_DATA),
            'version': '1.0.0',
            'available_tables': ['crew', 'systeme', 'ressourcen', 'planeten', 'signale']
        })
    except Exception as e:
        logger.error(f"Fehler beim Abrufen der Spieldaten: {e}")
        return jsonify({'error': 'Fehler beim Laden der Spieldaten'})

# Hauptprogramm
if __name__ == '__main__':
    print("🚀 Mission Andromeda - Das Echo der Zeit")
    print("=" * 50)
    print("Ein interaktives SQL-Lernspiel für Schulkinder")
    
    # Datenbank initialisieren
    init_andromeda_datenbank()
    
    print("\n🌟 Starte Mission Andromeda Server...")
    print("🔗 URL: http://localhost:5000")
    print("\n🛑 Zum Beenden: Strg+C drücken")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
