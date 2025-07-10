#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
SQL Adventure Game - Saubere, funktionsfähige Version
Ein interaktives Spiel zum Lernen von SQL für Kinder
"""

import sqlite3
import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Konfiguration
DATABASE_PATH = 'adventure.db'

def init_database():
    """Initialisiert die Datenbank mit allen benötigten Tabellen und Daten"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Tabellen erstellen
    cursor.execute('''DROP TABLE IF EXISTS orte''')
    cursor.execute('''
        CREATE TABLE orte (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            beschreibung TEXT,
            typ TEXT,
            marker TEXT,
            symbol_auf_karte TEXT
        )
    ''')
    
    cursor.execute('''DROP TABLE IF EXISTS zutaten''')
    cursor.execute('''
        CREATE TABLE zutaten (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            lagerort TEXT,
            typ TEXT,
            seltenheit TEXT
        )
    ''')
    
    cursor.execute('''DROP TABLE IF EXISTS pflanzen''')
    cursor.execute('''
        CREATE TABLE pflanzen (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            farbe TEXT,
            standort TEXT,
            typ TEXT,
            eigenschaft TEXT
        )
    ''')
    
    cursor.execute('''DROP TABLE IF EXISTS kreaturen''')
    cursor.execute('''
        CREATE TABLE kreaturen (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            lebensraum TEXT,
            groesse TEXT,
            typ TEXT
        )
    ''')
    
    cursor.execute('''DROP TABLE IF EXISTS früchte''')
    cursor.execute('''
        CREATE TABLE früchte (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            geschmack TEXT,
            farbe TEXT,
            fundort TEXT
        )
    ''')
    
    cursor.execute('''DROP TABLE IF EXISTS pilze''')
    cursor.execute('''
        CREATE TABLE pilze (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            höhe INTEGER,
            farbe TEXT,
            standort TEXT
        )
    ''')
    
    cursor.execute('''DROP TABLE IF EXISTS kammern''')
    cursor.execute('''
        CREATE TABLE kammern (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            beschreibung TEXT,
            geheimnis_entdeckt_am DATE
        )
    ''')
    
    # Beispieldaten einfügen
    orte_data = [
        ('Flüstergrotte', 'Eine geheimnisvolle Höhle', 'Höhle', 'Kreis', 'kreis'),
        ('Murmelwiese', 'Eine Wiese voller bunter Blumen', 'Wiese', 'Stern', 'stern'),
        ('Dunkler Wald', 'Ein unheimlicher Waldabschnitt', 'Wald', 'Dreieck', 'dreieck'),
        ('Kristallsee', 'Ein klarer, magischer See', 'Gewässer', 'Raute', 'raute'),
        ('Nebeltal', 'Ein mystisches Tal voller Nebel', 'Tal', 'Quadrat', 'quadrat')
    ]
    
    cursor.executemany('INSERT INTO orte (name, beschreibung, typ, marker, symbol_auf_karte) VALUES (?, ?, ?, ?, ?)', orte_data)
    
    zutaten_data = [
        ('Mondstaub', 'Flüstergrotte', 'Pulver', 'selten'),
        ('Sternensand', 'Kristallsee', 'Sand', 'häufig'),
        ('Schattenessenz', 'Dunkler Wald', 'Flüssigkeit', 'sehr selten'),
        ('Blütenpollen', 'Murmelwiese', 'Pulver', 'häufig')
    ]
    
    cursor.executemany('INSERT INTO zutaten (name, lagerort, typ, seltenheit) VALUES (?, ?, ?, ?)', zutaten_data)
    
    pflanzen_data = [
        ('Blaustern-Kraut', 'blau', 'Murmelwiese', 'Kraut', 'heilend'),
        ('Sonnenkraut', 'gelb', 'Murmelwiese', 'Kraut', 'wärmend'),
        ('Sternenmoos', 'silber', 'Flüstergrotte', 'Moos', 'leuchtend'),
        ('Flüstergras', 'grün', 'Nebeltal', 'Gras', 'beruhigend'),
        ('Heilwurz', 'braun', 'Dunkler Wald', 'Wurzel', 'heilend'),
        ('Friedenslilie', 'weiß', 'Kristallsee', 'Blume', 'beruhigend'),
        ('Giftdorn', 'schwarz', 'Dunkler Wald', 'Strauch', 'giftig')
    ]
    
    cursor.executemany('INSERT INTO pflanzen (name, farbe, standort, typ, eigenschaft) VALUES (?, ?, ?, ?, ?)', pflanzen_data)
    
    kreaturen_data = [
        ('Federdrache', 'Murmelwiese', 'groß', 'Drache'),
        ('Federfee', 'Kristallsee', 'klein', 'Fee'),
        ('Waldgeist', 'Dunkler Wald', 'mittel', 'Geist'),
        ('Nebelwolf', 'Nebeltal', 'groß', 'Wolf'),
        ('Kristallfisch', 'Kristallsee', 'klein', 'Fisch')
    ]
    
    cursor.executemany('INSERT INTO kreaturen (name, lebensraum, groesse, typ) VALUES (?, ?, ?, ?)', kreaturen_data)
    
    früchte_data = [
        ('Waldbeere', 'süß', 'rot', 'Dunkler Wald'),
        ('Sauerkirsche', 'sauer', 'rot', 'Murmelwiese'),
        ('Honigapfel', 'süß', 'gelb', 'Murmelwiese'),
        ('Zitronenfrucht', 'sauer', 'gelb', 'Kristallsee'),
        ('Bittermantel', 'bitter', 'braun', 'Nebeltal')
    ]
    
    cursor.executemany('INSERT INTO früchte (name, geschmack, farbe, fundort) VALUES (?, ?, ?, ?)', früchte_data)
    
    pilze_data = [
        ('Zwergenpilz', 8, 'braun', 'Nebeltal'),
        ('Mittelpilz', 12, 'gelb', 'Nebeltal'),
        ('Riesenpilz', 18, 'rot', 'Dunkler Wald'),
        ('Mondpilz', 14, 'weiß', 'Nebeltal'),
        ('Glühpilz', 11, 'orange', 'Flüstergrotte')
    ]
    
    cursor.executemany('INSERT INTO pilze (name, höhe, farbe, standort) VALUES (?, ?, ?, ?)', pilze_data)
    
    kammern_data = [
        ('Eingangshalle', 'Der erste Raum der Ruine', '2023-01-15'),
        ('Schatzkammer', 'Ein Raum voller Geheimnisse', None),
        ('Ritualkammer', 'Mysteriöse Zeichen an den Wänden', None),
        ('Bibliothek', 'Alte Bücher und Schriftrollen', '2023-02-10'),
        ('Geheimkammer', 'Versteckt hinter einer Wand', None)
    ]
    
    cursor.executemany('INSERT INTO kammern (name, beschreibung, geheimnis_entdeckt_am) VALUES (?, ?, ?)', kammern_data)
    
    conn.commit()
    conn.close()
    print("Datenbank erfolgreich initialisiert!")

@app.route('/')
def index():
    """Startseite des Spiels"""
    return render_template('index_creative.html')

@app.route('/game')
def game():
    """Spielseite"""
    return render_template('game.html')

@app.route('/api/story/<int:chapter>')
def get_story(chapter):
    """Story für ein bestimmtes Kapitel"""
    stories = {
        1: {
            'title': 'Die geheimnisvolle Karte',
            'text': 'An einem sonnigen Nachmittag entdecken die besten Freundinnen Maja und Sophie eine alte Pergamentrolle in einer Eiche im verwunschenen Fliederwald. Auf der Karte ist ein Pfad zu einem Stern gezeichnet, mit den Worten: "Wo die Logik spricht, das Dunkel bricht." Der Pfad führt sie zu einem Steinsockel, auf dem ein milchig-weißer Kristall ruht. Als sie ihn berühren, erwacht er zum Leben. "Ich bin der Orakel-Kristall", flüstert eine Stimme in ihren Köpfen. "Stellt mir Fragen in der alten Sprache, um eure Reise zu beginnen." Sophie hat eine Idee: "Fragen wir ihn, wohin uns der Stern auf der Karte führen soll!" **HINWEIS: Du brauchst eine Karte der Region mit allen Orten und ihren Markierungen.**',
            'image': 'Bild1.png',
            'task': 'Orakel, zeige uns den Namen des Ortes, der auf der Karte mit einem "Stern" markiert ist.',
            'characters': ['Maja', 'Sophie', 'Orakelkristall'],
            'sql_icons': ['SELECT', 'WHERE']
        },
        2: {
            'title': 'Ein Blick auf das Ganze',
            'text': 'Die Antwort des Kristalls lautet "Murmelwiese". Dort angekommen, sind Maja und Sophie überwältigt von den vielen bunten Blumen und summenden Insekten. "Ich wünschte, wir wüssten alles über diesen Ort", sagt Maja. Der Orakel-Kristall leuchtet auf und erklärt: "Ihr könnt mich anweisen, euch alle bekannten Details zu einem Thema zu zeigen." **HINWEIS: Du brauchst eine detaillierte Übersicht der Murmelwiese mit allen ihren Eigenschaften.**',
            'image': 'Bild2.png',
            'task': 'Orakel, zeige uns alle Informationen, die du über die "Murmelwiese" hast.',
            'characters': ['Maja', 'Sophie', 'Orakelkristall'],
            'sql_icons': ['SELECT', 'WHERE']
        },
        3: {
            'title': 'Wibilias erste Prüfung',
            'text': 'Auf der Murmelwiese treffen sie eine quirlige, rothaarige Hexe. "Ich bin Wibilia Wackelzahn!", kichert sie. "Ihr wollt die Geheimnisse des Waldes lüften? Dann helft mir! Für meinen Trank brauche ich dringend \'Mondstaub\'. Findet heraus, in welcher Höhle ich ihn gelagert habe!" **HINWEIS: Du brauchst ein Inventar aller Zutaten mit ihren Lagerorten.**',
            'image': 'Bild3.png',
            'task': 'Orakel, finde den Lagerort der Zutat "Mondstaub".',
            'characters': ['Maja', 'Sophie', 'Wibilia'],
            'sql_icons': ['SELECT', 'WHERE']
        },
        4: {
            'title': 'Die doppelte Bedingung',
            'text': 'Sie finden den Mondstaub in der "Flüstergrotte". Wibilia ist beeindruckt. "Nicht schlecht! Aber jetzt wird es kniffliger. Ich brauche noch etwas: ein Kraut, das blau ist UND in der Murmelwiese wächst. Nur das blaue Sonnenkraut hilft gegen Schluckauf!" **HINWEIS: Du brauchst eine Pflanzenkarte mit Farben und Standorten.**',
            'image': 'Bild4.png',
            'task': 'Orakel, finde alle blauen Pflanzen, die in der "Murmelwiese" wachsen.',
            'characters': ['Maja', 'Sophie', 'Wibilia'],
            'sql_icons': ['SELECT', 'WHERE', 'AND']
        },
        5: {
            'title': 'Die ersten Schritte',
            'text': 'Wibilia jubelt: "Perfekt! Das Blaustern-Kraut ist genau richtig!" Sie beginnt zu brauen. Während sie wartet, wendet sie sich an die Mädchen: "Wisst ihr was? Es gibt so viele Orte hier im Wald. Manchmal will ich nur die ersten paar sehen, um einen Überblick zu bekommen." **HINWEIS: Du lernst, wie man nur eine bestimmte Anzahl von Ergebnissen anzeigt.**',
            'image': 'Bild5.png',
            'task': 'Orakel, zeige uns nur die ersten 3 Orte aus deiner Liste.',
            'characters': ['Maja', 'Sophie', 'Wibilia'],
            'sql_icons': ['SELECT', 'LIMIT']
        }
    }
    
    story = stories.get(chapter, {
        'title': 'Unbekanntes Kapitel',
        'text': 'Dieses Kapitel existiert noch nicht. Maja und Sophie sind gespannt auf weitere Abenteuer!',
        'image': 'Bild1.png',
        'task': 'Keine Aufgabe verfügbar.',
        'characters': ['Maja', 'Sophie'],
        'sql_icons': ['SQL']
    })
    
    return jsonify(story)

@app.route('/api/solution/<int:chapter>')
def get_solution(chapter):
    """Komplette Lösung für ein bestimmtes Kapitel"""
    solutions = {
        1: {
            'sql': 'SELECT name FROM orte WHERE marker = \'Stern\';',
            'explanation': 'SELECT name - Wir wollen nur den Namen des Ortes\nFROM orte - Aus der Tabelle "orte"\nWHERE marker = \'Stern\' - Wo der Marker gleich "Stern" ist',
            'alternative': 'SELECT * FROM orte WHERE marker = \'Stern\';',
            'result': 'Das sollte "Murmelwiese" als Ergebnis liefern, da das der Ort ist, der mit einem Stern markiert ist.'
        },
        2: {
            'sql': 'SELECT * FROM orte WHERE name = \'Murmelwiese\';',
            'explanation': 'SELECT * - Alle Spalten auswählen\nFROM orte - Aus der Tabelle "orte"\nWHERE name = \'Murmelwiese\' - Wo der Name gleich "Murmelwiese" ist',
            'alternative': 'SELECT name, beschreibung FROM orte WHERE name = \'Murmelwiese\';',
            'result': 'Das zeigt alle Details der Murmelwiese an: Name, Beschreibung, Typ und Marker.'
        },
        3: {
            'sql': 'SELECT lagerort FROM zutaten WHERE name = \'Mondstaub\';',
            'explanation': 'SELECT lagerort - Wir wollen nur den Lagerort\nFROM zutaten - Aus der Tabelle "zutaten"\nWHERE name = \'Mondstaub\' - Wo der Name gleich "Mondstaub" ist',
            'alternative': 'SELECT * FROM zutaten WHERE name = \'Mondstaub\';',
            'result': 'Das sollte "Flüstergrotte" als Lagerort von Mondstaub anzeigen.'
        },
        4: {
            'sql': 'SELECT name FROM pflanzen WHERE farbe = \'blau\' AND standort = \'Murmelwiese\';',
            'explanation': 'SELECT name - Wir wollen nur den Namen der Pflanze\nFROM pflanzen - Aus der Tabelle "pflanzen"\nWHERE farbe = \'blau\' AND standort = \'Murmelwiese\' - Wo beide Bedingungen erfüllt sind',
            'alternative': 'SELECT * FROM pflanzen WHERE farbe = \'blau\' AND standort = \'Murmelwiese\';',
            'result': 'Das sollte Pflanzen wie "Blaustern-Kraut" anzeigen.'
        },
        5: {
            'sql': 'SELECT name FROM orte LIMIT 3;',
            'explanation': 'SELECT name - Wir wollen nur die Namen\nFROM orte - Aus der Tabelle "orte"\nLIMIT 3 - Beschränkt die Ausgabe auf die ersten 3 Ergebnisse',
            'alternative': 'SELECT * FROM orte LIMIT 3;',
            'result': 'Das zeigt die ersten drei Orte in der Tabelle an.'
        }
    }
    
    solution = solutions.get(chapter, {
        'sql': 'Noch keine Lösung verfügbar.',
        'explanation': 'Dieses Kapitel ist noch nicht implementiert.',
        'alternative': '',
        'result': ''
    })
    
    return jsonify(solution)

@app.route('/api/hint/<int:chapter>')
def get_hint(chapter):
    """Hinweis für ein bestimmtes Kapitel"""
    hints = {
        1: 'Verwende SELECT und WHERE. Suche in der Tabelle "orte" nach dem Ort mit marker="Stern".',
        2: 'Verwende SELECT * FROM orte WHERE name="Murmelwiese".',
        3: 'Verwende SELECT lagerort FROM zutaten WHERE name="Mondstaub".',
        4: 'Verwende SELECT name FROM pflanzen WHERE farbe="blau" AND standort="Murmelwiese".',
        5: 'Verwende SELECT name FROM orte LIMIT 3.'
    }
    
    hint = hints.get(chapter, 'Kein Hinweis verfügbar.')
    return jsonify({'hint': hint})

@app.route('/api/execute', methods=['POST'])
def execute_sql():
    """SQL-Abfrage ausführen"""
    data = request.json
    query = data.get('query', '')
    chapter = data.get('chapter', 1)
    
    if not query:
        return jsonify({'error': 'Keine SQL-Abfrage angegeben'})
    
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        # Nur SELECT-Abfragen erlauben
        if not query.strip().upper().startswith('SELECT'):
            return jsonify({'error': 'Nur SELECT-Abfragen sind erlaubt'})
        
        cursor.execute(query)
        results = cursor.fetchall()
        columns = [description[0] for description in cursor.description]
        
        # Validierung der Lösung
        is_correct = validate_solution(query, chapter, results)
        
        conn.close()
        
        return jsonify({
            'results': results,
            'columns': columns,
            'is_correct': is_correct,
            'query': query
        })
    
    except Exception as e:
        return jsonify({'error': str(e)})

def validate_solution(query, chapter, results):
    """Validiert, ob die SQL-Lösung korrekt ist"""
    query_normalized = query.strip().upper()
    
    validation_rules = {
        1: {
            'expected_result': [('Murmelwiese',)],
            'required_keywords': ['SELECT', 'FROM', 'WHERE', 'MARKER', 'STERN']
        },
        2: {
            'expected_result': [('Murmelwiese', 'Eine Wiese voller bunter Blumen', 'Wiese', 'Stern', 'stern')],
            'required_keywords': ['SELECT', 'FROM', 'WHERE', 'MURMELWIESE']
        },
        3: {
            'expected_result': [('Flüstergrotte',)],
            'required_keywords': ['SELECT', 'FROM', 'WHERE', 'MONDSTAUB']
        },
        4: {
            'expected_result': [('Blaustern-Kraut',)],
            'required_keywords': ['SELECT', 'FROM', 'WHERE', 'BLAU', 'MURMELWIESE', 'AND']
        },
        5: {
            'expected_count': 3,
            'required_keywords': ['SELECT', 'FROM', 'LIMIT', '3']
        }
    }
    
    rule = validation_rules.get(chapter, {})
    
    # Keyword-Überprüfung
    required_keywords = rule.get('required_keywords', [])
    for keyword in required_keywords:
        if keyword not in query_normalized:
            print(f"Debug: Fehlendes Keyword '{keyword}' in Query '{query_normalized}'")
            return False
    
    # Ergebnis-Überprüfung
    if 'expected_result' in rule:
        if results != rule['expected_result']:
            print(f"Debug: Unerwartetes Ergebnis. Erwartet: {rule['expected_result']}, Erhalten: {results}")
            return False
    
    if 'expected_count' in rule:
        if len(results) != rule['expected_count']:
            print(f"Debug: Falsche Anzahl Ergebnisse. Erwartet: {rule['expected_count']}, Erhalten: {len(results)}")
            return False
    
    return True

@app.route('/api/tables')
def get_tables():
    """Alle Tabellen und deren Struktur anzeigen"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        # Alle Tabellennamen abrufen
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        table_names = [row[0] for row in cursor.fetchall()]
        
        tables_info = {}
        
        for table_name in table_names:
            # Tabellenstruktur abrufen
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            
            # Beispieldaten abrufen (erste 5 Zeilen)
            cursor.execute(f"SELECT * FROM {table_name} LIMIT 5")
            sample_data = cursor.fetchall()
            
            tables_info[table_name] = {
                'columns': [{'name': col[1], 'type': col[2]} for col in columns],
                'sample_data': sample_data
            }
        
        conn.close()
        return jsonify(tables_info)
    
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    # Datenbank initialisieren
    if not os.path.exists(DATABASE_PATH):
        init_database()
    
    app.run(debug=True, host='0.0.0.0', port=5000)
