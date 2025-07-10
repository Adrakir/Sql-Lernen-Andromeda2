from flask import Flask, render_template, request, jsonify, send_from_directory
import sqlite3
import os

app = Flask(__name__)

def init_db():
    """Initialize the database with complete game data for all 40 chapters"""
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    # Create all game tables for 40 chapters
    tables = [
        '''CREATE TABLE IF NOT EXISTS orte (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            beschreibung TEXT,
            typ TEXT,
            marker TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS charaktere (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            lebensalter INTEGER,
            rolle TEXT,
            farbe TEXT,
            ort_id INTEGER,
            FOREIGN KEY (ort_id) REFERENCES orte(id)
        )''',
        
        '''CREATE TABLE IF NOT EXISTS zutaten (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            typ TEXT,
            farbe TEXT,
            geschmack TEXT,
            lagerort TEXT,
            magie_kraft INTEGER,
            seltenheit TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS pflanzen (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            typ TEXT,
            farbe TEXT,
            duft TEXT,
            standort TEXT,
            bluetezeit TEXT,
            heilkraft INTEGER
        )''',
        
        '''CREATE TABLE IF NOT EXISTS tiere (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            gattung TEXT,
            lebensalter INTEGER,
            farbe TEXT,
            groesse TEXT,
            zuhause TEXT,
            temperament TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS zauber (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            typ TEXT,
            schwierigkeit INTEGER,
            dauer TEXT,
            wirkung TEXT,
            zauberer_id INTEGER,
            FOREIGN KEY (zauberer_id) REFERENCES charaktere(id)
        )''',
        
        '''CREATE TABLE IF NOT EXISTS geheimnisse (
            id INTEGER PRIMARY KEY,
            titel TEXT NOT NULL,
            beschreibung TEXT,
            ort TEXT,
            entdecker TEXT,
            datum TEXT,
            wichtigkeit INTEGER
        )''',
        
        '''CREATE TABLE IF NOT EXISTS schaetze (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            typ TEXT,
            wert INTEGER,
            fundort TEXT,
            besitzer TEXT,
            alter INTEGER,
            kraft TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS kreaturen (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            typ TEXT,
            groesse TEXT,
            farbe TEXT,
            heimat TEXT,
            nahrung TEXT,
            verhalten TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS leibspeisen (
            id INTEGER PRIMARY KEY,
            kreatur_id INTEGER,
            speise TEXT,
            menge TEXT,
            FOREIGN KEY (kreatur_id) REFERENCES kreaturen(id)
        )''',
        
        '''CREATE TABLE IF NOT EXISTS gnome (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            bart_farbe TEXT,
            groesse INTEGER,
            beruf TEXT,
            werkzeug TEXT,
            heim TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS werkzeuge (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            typ TEXT,
            material TEXT,
            besitzer_id INTEGER,
            zustand TEXT,
            FOREIGN KEY (besitzer_id) REFERENCES gnome(id)
        )''',
        
        '''CREATE TABLE IF NOT EXISTS rituale (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            beschreibung TEXT,
            schwierigkeit INTEGER,
            dauer TEXT,
            erfolgsrate REAL,
            zutaten_anzahl INTEGER
        )''',
        
        '''CREATE TABLE IF NOT EXISTS fabelwesen (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            typ TEXT,
            alter INTEGER,
            macht_level INTEGER,
            wohnort TEXT,
            eigenschaft TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS verwandlungen (
            id INTEGER PRIMARY KEY,
            ursprung TEXT,
            ziel TEXT,
            zauber_id INTEGER,
            dauer TEXT,
            reversibel INTEGER,
            FOREIGN KEY (zauber_id) REFERENCES zauber(id)
        )''',
        
        '''CREATE TABLE IF NOT EXISTS prophezeiungen (
            id INTEGER PRIMARY KEY,
            text TEXT NOT NULL,
            datum TEXT,
            prophet TEXT,
            erfuellt INTEGER DEFAULT 0,
            bedeutung TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS artefakte (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            macht TEXT,
            herkunft TEXT,
            zustand TEXT,
            besitzer TEXT,
            versteckt_in TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS ereignisse (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            datum TEXT,
            ort TEXT,
            teilnehmer TEXT,
            ausgang TEXT,
            wichtigkeit INTEGER
        )''',
        
        '''CREATE TABLE IF NOT EXISTS wissen (
            id INTEGER PRIMARY KEY,
            thema TEXT NOT NULL,
            inhalt TEXT,
            quelle TEXT,
            schwierigkeit INTEGER,
            nutzlichkeit INTEGER
        )''',
        
        '''CREATE TABLE IF NOT EXISTS allianzen (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            mitglieder TEXT,
            zweck TEXT,
            staerke INTEGER,
            gegruendet TEXT
        )'''
    ]
    
    # Create all tables
    for table in tables:
        cursor.execute(table)
    
    # Insert game data
    insert_game_data(cursor)
    
    conn.commit()
    conn.close()

def insert_game_data(cursor):
    """Insert all game data needed for the 40 chapters"""
    
    # Orte data
    orte_data = [
        (1, 'Murmelwiese', 'Eine zauberhafte Wiese voller bunter Blumen', 'Wiese', 'Stern'),
        (2, 'Flüstergrotte', 'Eine geheimnisvolle Grotte mit Echos', 'Höhle', 'Kreis'),
        (3, 'Kristallsee', 'Ein funkelnder See mit kristallklarem Wasser', 'See', 'Dreieck'),
        (4, 'Mondscheintal', 'Ein Tal, das im Mondlicht erstrahlt', 'Tal', 'Mond'),
        (5, 'Zauberturm', 'Ein hoher Turm voller Magie', 'Turm', 'Stern'),
        (6, 'Nebelwald', 'Ein geheimnisvoller Wald voller Nebel', 'Wald', 'Blatt'),
        (7, 'Regenbogenhügel', 'Hügel über denen oft Regenbogen stehen', 'Hügel', 'Bogen'),
        (8, 'Sternenhain', 'Ein Hain, der nachts von Sternen erleuchtet wird', 'Hain', 'Stern')
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO orte (id, name, beschreibung, typ, marker) VALUES (?, ?, ?, ?, ?)', orte_data)
    
    # Charaktere data
    charaktere_data = [
        (1, 'Maja', 12, 'Abenteurer', 'blonde Haare', 1),
        (2, 'Sophie', 11, 'Abenteurer', 'braune Zöpfe', 1),
        (3, 'Wibilia Wackelzahn', 147, 'Hexe', 'rote Haare', 2),
        (4, 'Orakelkristall', 1000, 'Orakel', 'kristallklar', 3),
        (5, 'Waldgeist', 500, 'Geist', 'grün', 6),
        (6, 'Feenkönigin', 300, 'Fee', 'golden', 7)
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO charaktere (id, name, lebensalter, rolle, farbe, ort_id) VALUES (?, ?, ?, ?, ?, ?)', charaktere_data)
    
    # Zutaten data
    zutaten_data = [
        (1, 'Mondstaub', 'Pulver', 'silber', 'neutral', 'Flüstergrotte', 10, 'sehr selten'),
        (2, 'Sternenblüte', 'Blüte', 'gold', 'süß', 'Sternenhain', 8, 'selten'),
        (3, 'Nebelwasser', 'Flüssigkeit', 'grau', 'fade', 'Nebelwald', 5, 'häufig'),
        (4, 'Kristallsplitter', 'Mineral', 'klar', 'neutral', 'Kristallsee', 9, 'selten'),
        (5, 'Regenbogentropfen', 'Flüssigkeit', 'bunt', 'süß', 'Regenbogenhügel', 7, 'mittel'),
        (6, 'Feuerstaub', 'Pulver', 'rot', 'scharf', 'Zauberturm', 6, 'mittel'),
        (7, 'Eisblume', 'Blüte', 'weiß', 'kühl', 'Mondscheintal', 4, 'häufig'),
        (8, 'Donnerstein', 'Stein', 'schwarz', 'bitter', 'Sternenhain', 8, 'selten')
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO zutaten (id, name, typ, farbe, geschmack, lagerort, magie_kraft, seltenheit) VALUES (?, ?, ?, ?, ?, ?, ?, ?)', zutaten_data)
    
    # Pflanzen data
    pflanzen_data = [
        (1, 'Blaustern', 'Kraut', 'blau', 'süßlich', 'Murmelwiese', 'Frühling', 3),
        (2, 'Goldklee', 'Klee', 'gelb', 'herb', 'Regenbogenhügel', 'Sommer', 2),
        (3, 'Silberblatt', 'Blatt', 'silber', 'neutral', 'Mondscheintal', 'Winter', 5),
        (4, 'Federblume', 'Blume', 'weiß', 'zart', 'Sternenhain', 'Herbst', 4),
        (5, 'Glutrose', 'Rose', 'rot', 'würzig', 'Zauberturm', 'Sommer', 6),
        (6, 'Nebelgras', 'Gras', 'grau', 'fade', 'Nebelwald', 'ganzjährig', 1),
        (7, 'Kristallmoos', 'Moos', 'durchsichtig', 'erfrischend', 'Kristallsee', 'Frühling', 3),
        (8, 'Donnerdistel', 'Distel', 'violett', 'scharf', 'Regenbogenhügel', 'Herbst', 4)
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO pflanzen (id, name, typ, farbe, duft, standort, bluetezeit, heilkraft) VALUES (?, ?, ?, ?, ?, ?, ?, ?)', pflanzen_data)
    
    # Tiere data
    tiere_data = [
        (1, 'Glitzerschmetterling', 'Schmetterling', 1, 'schimmernd', 'klein', 'Murmelwiese', 'friedlich'),
        (2, 'Mondkaninchen', 'Kaninchen', 3, 'silber', 'mittel', 'Mondscheintal', 'scheu'),
        (3, 'Nebelkatze', 'Katze', 5, 'grau', 'mittel', 'Nebelwald', 'geheimnisvoll'),
        (4, 'Sternenvogel', 'Vogel', 2, 'gold', 'klein', 'Sternenhain', 'melodisch'),
        (5, 'Kristallfisch', 'Fisch', 1, 'durchsichtig', 'klein', 'Kristallsee', 'ruhig'),
        (6, 'Regenbogenspinne', 'Spinne', 1, 'bunt', 'winzig', 'Regenbogenhügel', 'fleißig'),
        (7, 'Feuersalamander', 'Salamander', 4, 'rot', 'klein', 'Zauberturm', 'lebhaft'),
        (8, 'Geisterhase', 'Hase', 2, 'durchscheinend', 'mittel', 'Flüstergrotte', 'verspielt')
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO tiere (id, name, gattung, lebensalter, farbe, groesse, zuhause, temperament) VALUES (?, ?, ?, ?, ?, ?, ?, ?)', tiere_data)
    
    # Zauber data
    zauber_data = [
        (1, 'Verwandlungszauber', 'Verwandlung', 7, '1 Stunde', 'Verwandelt Gegenstände', 3),
        (2, 'Heilzauber', 'Heilung', 3, '5 Minuten', 'Heilt Wunden', 3),
        (3, 'Unsichtbarkeitszauber', 'Illusion', 5, '30 Minuten', 'Macht unsichtbar', 3),
        (4, 'Flugzauber', 'Bewegung', 6, '2 Stunden', 'Ermöglicht Fliegen', 3),
        (5, 'Sprechzauber', 'Kommunikation', 2, '1 Tag', 'Verstehen aller Sprachen', 3),
        (6, 'Schutzzauber', 'Schutz', 4, '8 Stunden', 'Schützt vor Gefahren', 3),
        (7, 'Zeitzauber', 'Zeit', 9, 'variabel', 'Beeinflusst Zeit', 3),
        (8, 'Elementzauber', 'Element', 8, '1 Stunde', 'Kontrolliert Elemente', 3)
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO zauber (id, name, typ, schwierigkeit, dauer, wirkung, zauberer_id) VALUES (?, ?, ?, ?, ?, ?, ?)', zauber_data)
    
    # Weitere Tabellen mit Daten füllen...
    
    # Geheimnisse data
    geheimnisse_data = [
        (1, 'Das verborgene Portal', 'Ein geheimes Portal im Zauberturm', 'Zauberturm', 'Wibilia', '2023-01-15', 9),
        (2, 'Der singende Kristall', 'Ein Kristall der Melodien spielt', 'Kristallsee', 'Maja', '2023-02-20', 7),
        (3, 'Die Zeitschleife', 'Eine Schleife die Zeit wiederholt', 'Mondscheintal', 'Sophie', '2023-03-10', 10),
        (4, 'Das Sternengeheimnis', 'Die wahre Bedeutung der Sterne', 'Sternenhain', 'Orakelkristall', '2023-04-05', 8),
        (5, 'Der Nebelcode', 'Ein Code versteckt im Nebel', 'Nebelwald', 'Waldgeist', '2023-05-12', 6)
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO geheimnisse (id, titel, beschreibung, ort, entdecker, datum, wichtigkeit) VALUES (?, ?, ?, ?, ?, ?, ?)', geheimnisse_data)
    
    # Schaetze data
    schaetze_data = [
        (1, 'Goldene Kugel', 'Kugel', 1000, 'Murmelwiese', 'Maja', 100, 'Glück'),
        (2, 'Silberner Ring', 'Ring', 500, 'Kristallsee', 'Sophie', 50, 'Schutz'),
        (3, 'Magischer Stab', 'Stab', 2000, 'Zauberturm', 'Wibilia', 200, 'Macht'),
        (4, 'Kristallanhänger', 'Anhänger', 800, 'Sternenhain', 'unbekannt', 150, 'Weisheit'),
        (5, 'Verzauberte Münze', 'Münze', 300, 'Regenbogenhügel', 'Feenkönigin', 80, 'Verwandlung'),
        (6, 'Drachenei', 'Ei', 5000, 'Nebelwald', 'Waldgeist', 1000, 'Urkraft'),
        (7, 'Phoenixfeder', 'Feder', 1500, 'Mondscheintal', 'unbekannt', 500, 'Erneuerung'),
        (8, 'Orakelstein', 'Stein', 3000, 'Flüstergrotte', 'Orakelkristall', 800, 'Prophezeiung')
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO schaetze (id, name, typ, wert, fundort, besitzer, alter, kraft) VALUES (?, ?, ?, ?, ?, ?, ?, ?)', schaetze_data)
    
    # Kreaturen data
    kreaturen_data = [
        (1, 'Walddrache', 'Drache', 'groß', 'grün', 'Nebelwald', 'Fleisch', 'territorial'),
        (2, 'Wassernixe', 'Nixe', 'mittel', 'blau', 'Kristallsee', 'Fisch', 'verspielt'),
        (3, 'Bergriese', 'Riese', 'riesig', 'grau', 'Regenbogenhügel', 'Steine', 'ruhig'),
        (4, 'Luftgeist', 'Geist', 'klein', 'durchsichtig', 'Sternenhain', 'Energie', 'unberechenbar'),
        (5, 'Feuerdrache', 'Drache', 'groß', 'rot', 'Zauberturm', 'Gold', 'stolz'),
        (6, 'Mondwolf', 'Wolf', 'mittel', 'silber', 'Mondscheintal', 'Fleisch', 'loyal'),
        (7, 'Nebelspinne', 'Spinne', 'klein', 'grau', 'Nebelwald', 'Insekten', 'geduldig'),
        (8, 'Kristallbär', 'Bär', 'groß', 'durchsichtig', 'Kristallsee', 'Beeren', 'friedlich')
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO kreaturen (id, name, typ, groesse, farbe, heimat, nahrung, verhalten) VALUES (?, ?, ?, ?, ?, ?, ?, ?)', kreaturen_data)
    
    # Leibspeisen data
    leibspeisen_data = [
        (1, 1, 'Hirschfleisch', 'viel'),
        (2, 2, 'Goldener Karpfen', 'wenig'),
        (3, 3, 'Edelsteine', 'viel'),
        (4, 4, 'Sternenlicht', 'wenig'),
        (5, 5, 'Goldmünzen', 'mittel'),
        (6, 6, 'Mondbeeren', 'mittel'),
        (7, 7, 'Nebelkäfer', 'viel'),
        (8, 8, 'Kristallbeeren', 'wenig')
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO leibspeisen (id, kreatur_id, speise, menge) VALUES (?, ?, ?, ?)', leibspeisen_data)
    
    # Gnome data
    gnome_data = [
        (1, 'Grimm Eisenbart', 'schwarz', 120, 'Schmied', 'Hammer', 'Eisenhöhle'),
        (2, 'Gloin Goldgräber', 'gold', 110, 'Bergmann', 'Spitzhacke', 'Goldmine'),
        (3, 'Dwalin Steinbrecher', 'grau', 130, 'Steinmetz', 'Meißel', 'Steinbruch'),
        (4, 'Balin Weisbart', 'weiß', 140, 'Gelehrter', 'Buch', 'Bibliothek'),
        (5, 'Thorin Königsbart', 'braun', 135, 'König', 'Krone', 'Palast'),
        (6, 'Fili Schnellhand', 'rot', 105, 'Handwerker', 'Säge', 'Werkstatt'),
        (7, 'Kili Scharfauge', 'braun', 100, 'Späher', 'Fernrohr', 'Wachturm'),
        (8, 'Ori Schreiber', 'blond', 95, 'Schreiber', 'Feder', 'Schreibstube')
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO gnome (id, name, bart_farbe, groesse, beruf, werkzeug, heim) VALUES (?, ?, ?, ?, ?, ?, ?)', gnome_data)
    
    # Werkzeuge data
    werkzeuge_data = [
        (1, 'Mjolnir', 'Hammer', 'Eisen', 1, 'ausgezeichnet'),
        (2, 'Goldspitze', 'Spitzhacke', 'Gold', 2, 'gut'),
        (3, 'Steinbrecher', 'Meißel', 'Stahl', 3, 'sehr gut'),
        (4, 'Weisheitsbuch', 'Buch', 'Pergament', 4, 'antik'),
        (5, 'Königskrone', 'Krone', 'Gold', 5, 'prächtig'),
        (6, 'Zaubersäge', 'Säge', 'Mithril', 6, 'magisch'),
        (7, 'Adlerauge', 'Fernrohr', 'Kristall', 7, 'perfekt'),
        (8, 'Runenfeder', 'Feder', 'Phoenix', 8, 'legendär')
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO werkzeuge (id, name, typ, material, besitzer_id, zustand) VALUES (?, ?, ?, ?, ?, ?)', werkzeuge_data)
    
    # Und weitere Tabellen...
    
    # Rituale data
    rituale_data = [
        (1, 'Mondscheinritual', 'Ritual bei Vollmond', 5, '3 Stunden', 0.8, 5),
        (2, 'Sternenbeschwörung', 'Anrufung der Sterne', 8, '2 Stunden', 0.6, 8),
        (3, 'Nebelzauber', 'Erschaffung von Nebel', 3, '30 Minuten', 0.9, 3),
        (4, 'Kristallreinigung', 'Reinigung von Kristallen', 4, '1 Stunde', 0.95, 2),
        (5, 'Regenbogenbrücke', 'Erschaffung einer Brücke', 7, '4 Stunden', 0.7, 7),
        (6, 'Feuertanz', 'Ritual mit Feuer', 6, '2 Stunden', 0.75, 4),
        (7, 'Zeitreise', 'Reise durch die Zeit', 10, '6 Stunden', 0.3, 10),
        (8, 'Heilungskreis', 'Kollektive Heilung', 5, '1 Stunde', 0.85, 6)
    ]
    
    cursor.executemany('INSERT OR REPLACE INTO rituale (id, name, beschreibung, schwierigkeit, dauer, erfolgsrate, zutaten_anzahl) VALUES (?, ?, ?, ?, ?, ?, ?)', rituale_data)

@app.route('/')
def index():
    return render_template('index_simple.html')

@app.route('/game')
def game():
    return render_template('game_simple.html')

@app.route('/bilder/<filename>')
def serve_image(filename):
    """Serve images from the Bilder directory"""
    return send_from_directory('Bilder', filename)

@app.route('/api/execute', methods=['POST'])
def execute_sql():
    """Execute SQL query and return results"""
    data = request.json
    query = data.get('query', '')
    chapter = data.get('chapter', 1)
    
    if not query:
        return jsonify({'error': 'Keine SQL-Abfrage erhalten'})
    
    try:
        conn = sqlite3.connect('adventure.db')
        cursor = conn.cursor()
        
        # Execute the query
        cursor.execute(query)
        
        # Get column names
        columns = [description[0] for description in cursor.description] if cursor.description else []
        
        # Get results
        rows = cursor.fetchall()
        
        conn.close()
        
        # Check if solution is correct
        is_correct = check_solution(query, chapter, rows)
        
        response = {
            'success': True,
            'columns': columns,
            'rows': rows,
            'is_correct': is_correct,
            'message': 'Sehr gut! 🎉' if is_correct else 'Das ist ein Anfang, aber nicht ganz richtig... 💭'
        }
        
        if is_correct:
            response['next_chapter'] = chapter + 1
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': f'Fehler bei der SQL-Abfrage: {str(e)}'})

def check_solution(query, chapter, rows):
    """Check if the SQL solution is correct for the current chapter"""
    query_upper = query.upper().strip()
    
    solutions = {
        1: lambda q, r: 'ORTE' in q and 'STERN' in q and len(r) > 0,
        2: lambda q, r: 'SELECT *' in q and 'MURMELWIESE' in q.upper(),
        3: lambda q, r: 'MONDSTAUB' in q.upper() and len(r) > 0,
        4: lambda q, r: 'AND' in q and 'KRAUT' in q.upper() and 'BLAU' in q.upper(),
        5: lambda q, r: 'OR' in q and ('SÜß' in q.upper() or 'SAUER' in q.upper()),
        6: lambda q, r: 'IN' in q and len(r) > 0,
        7: lambda q, r: 'NOT IN' in q and len(r) > 0,
        8: lambda q, r: 'BETWEEN' in q and len(r) > 0,
        9: lambda q, r: 'LIKE' in q and 'FEDER%' in q.upper(),
        10: lambda q, r: 'IS NULL' in q and len(r) >= 0,
        11: lambda q, r: 'IS NOT NULL' in q and len(r) > 0,
        12: lambda q, r: 'DISTINCT' in q and len(r) > 0,
        13: lambda q, r: 'ORDER BY' in q and 'ASC' in q.upper(),
        14: lambda q, r: 'ORDER BY' in q and 'DESC' in q.upper(),
        15: lambda q, r: 'LIMIT' in q and len(r) <= 3,
        16: lambda q, r: 'COUNT(*)' in q and len(r) == 1,
        17: lambda q, r: 'COUNT(' in q and len(r) == 1,
        18: lambda q, r: 'SUM(' in q and len(r) == 1,
        19: lambda q, r: 'AVG(' in q and len(r) == 1,
        20: lambda q, r: 'MAX(' in q and len(r) == 1,
        21: lambda q, r: 'MIN(' in q and len(r) == 1,
        22: lambda q, r: 'GROUP BY' in q and len(r) > 1,
        23: lambda q, r: 'HAVING' in q and 'COUNT' in q,
        24: lambda q, r: 'JOIN' in q and len(r) > 0,
        25: lambda q, r: 'LEFT JOIN' in q and len(r) > 0,
        26: lambda q, r: 'RIGHT JOIN' in q and len(r) > 0,
        27: lambda q, r: 'FULL' in q and 'JOIN' in q,
        28: lambda q, r: 'CROSS JOIN' in q or ('JOIN' in q and len(r) > 5),
        29: lambda q, r: 'USING' in q and len(r) > 0,
        30: lambda q, r: 'JOIN' in q and 'ON' in q and len(r) > 0,
        31: lambda q, r: 'SELECT' in q and 'WHERE' in q and 'AVG(' in q,
        32: lambda q, r: 'WITH' in q and len(r) > 0,
        33: lambda q, r: 'CASE' in q and 'WHEN' in q and len(r) > 0,
        34: lambda q, r: 'UNION' in q and len(r) > 0,
        35: lambda q, r: 'UNION ALL' in q and len(r) > 0,
        36: lambda q, r: 'INTERSECT' in q and len(r) >= 0,
        37: lambda q, r: 'EXCEPT' in q and len(r) >= 0,
        38: lambda q, r: 'INSERT' in q and 'VALUES' in q,
        39: lambda q, r: 'UPDATE' in q and 'SET' in q,
        40: lambda q, r: 'DELETE' in q and 'WHERE' in q
    }
    
    return solutions.get(chapter, lambda q, r: False)(query_upper, rows)

@app.route('/api/story/<int:chapter>')
def get_story(chapter):
    stories = {
        1: {'title': 'Die geheimnisvolle Karte', 'text': 'An einem sonnigen Nachmittag entdecken die besten Freundinnen Maja und Sophie eine alte Pergamentrolle in einer Eiche im verwunschenen Fliederwald. Sophie, mit ihren braunen Zöpfen, betrachtet die Karte aufmerksam.', 'image': 'Bild1.png', 'task': 'Orakel, zeige uns den Namen des Ortes, der auf der Karte mit einem "Stern" markiert ist.'},
        2: {'title': 'Ein Blick auf das Ganze', 'text': 'Die Antwort des Kristalls lautet "Murmelwiese". Dort angekommen, sind Maja und Sophie überwältigt von den vielen bunten Blumen und summenden Insekten.', 'image': 'Bild2.png', 'task': 'Orakel, zeige uns alle Informationen über die Murmelwiese.'},
        3: {'title': 'Wibilias erste Prüfung', 'text': 'Auf der Murmelwiese treffen sie eine quirlige, rothaarige Hexe. "Ich bin Wibilia Wackelzahn!", kichert sie.', 'image': 'Bild3.png', 'task': 'Orakel, finde den Namen des Lagerorts für die Zutat "Mondstaub".'},
        4: {'title': 'Die doppelte Bedingung', 'text': 'Sie finden den Mondstaub in der "Flüstergrotte". Wibilia ist beeindruckt. "Aber jetzt wird es kniffliger!"', 'image': 'Bild4.png', 'task': 'Orakel, finde den Namen der Pflanze, die ein "Kraut" ist UND die Farbe "blau" hat.'},
        5: {'title': 'Wibilias Geschmackstest', 'text': 'Nach der Suche nach dem Blaustern, kichert Wibilia: "Sehr gut! Aber ich brauche noch mehr Zutaten."', 'image': 'Bild5.png', 'task': 'Orakel, finde alle Zutaten, die entweder "süß" oder "sauer" schmecken.'},
        6: {'title': 'Die Auswahl', 'text': 'Wibilia nickt zufrieden. "Perfekt! Aber wir müssen vorsichtig sein bei der Auswahl..."', 'image': 'Bild6.png', 'task': 'Orakel, finde alle Pflanzen, deren Standort in der Liste ("Murmelwiese", "Sternenhain", "Regenbogenhügel") liegt.'},
        7: {'title': 'Was nicht passt', 'text': 'Sophie schaut nachdenklich. "Wibilia, welche Pflanzen sollten wir meiden?"', 'image': 'Bild7.png', 'task': 'Orakel, zeige uns alle Pflanzen, die NICHT in der Liste ("Murmelwiese", "Sternenhain") wachsen.'},
        8: {'title': 'Die Altersgrenze', 'text': 'Maja fragt interessiert: "Welche Tiere sind im richtigen Alter für unsere Aufgabe?"', 'image': 'Bild8.png', 'task': 'Orakel, finde alle Tiere, deren Alter zwischen 2 und 4 Jahren liegt.'},
        9: {'title': 'Das Muster', 'text': 'Wibilia lächelt geheimnisvoll. "Jetzt brauchen wir etwas Besonderes..."', 'image': 'Bild9.png', 'task': 'Orakel, finde alle Pflanzen, deren Name mit "Feder" beginnt.'},
        10: {'title': 'Das Fehlende', 'text': 'Sophie bemerkt: "Manche Dinge sind nicht vollständig beschrieben..."', 'image': 'Bild10.png', 'task': 'Orakel, finde alle Zutaten, die keinen Geschmack haben (NULL).'},
        11: {'title': 'Das Vorhandene', 'text': 'Maja ergänzt: "Aber wir wollen nur die mit bekannten Eigenschaften!"', 'image': 'Bild11.png', 'task': 'Orakel, finde alle Zutaten, die einen Geschmack haben (NOT NULL).'},
        12: {'title': 'Die Vielfalt', 'text': 'Wibilia erklärt: "Manchmal müssen wir Doppeltes vermeiden..."', 'image': 'Bild12.png', 'task': 'Orakel, zeige uns alle verschiedenen Farben der Pflanzen (ohne Wiederholungen).'},
        13: {'title': 'Die Ordnung', 'text': 'Sophie möchte Struktur: "Können wir das alphabetisch sortieren?"', 'image': 'Bild13.png', 'task': 'Orakel, zeige alle Tiernamen, sortiert von A bis Z.'},
        14: {'title': 'Die umgekehrte Ordnung', 'text': 'Maja hat eine andere Idee: "Oder von Z bis A?"', 'image': 'Bild14.png', 'task': 'Orakel, zeige alle Zaubernamen, sortiert von Z bis A.'},
        15: {'title': 'Die Begrenzung', 'text': 'Wibilia warnt: "Aber zu viele Informationen können verwirren..."', 'image': 'Bild15.png', 'task': 'Orakel, zeige nur die ersten 3 Charaktere.'},
        16: {'title': 'Die Zählung', 'text': 'Sophie ist neugierig: "Wie viele Orte gibt es insgesamt?"', 'image': 'Bild16.png', 'task': 'Orakel, zähle alle Orte in der Datenbank.'},
        17: {'title': 'Spezielle Zählung', 'text': 'Maja möchte genauer wissen: "Wie viele Zauber gibt es?"', 'image': 'Bild17.png', 'task': 'Orakel, zähle alle Zauber (COUNT mit Spaltenname).'},
        18: {'title': 'Die Summe', 'text': 'Wibilia rechnet: "Welche Gesamtkraft haben unsere Zutaten?"', 'image': 'Bild18.png', 'task': 'Orakel, berechne die Summe aller Magie-Kraft-Werte der Zutaten.'},
        19: {'title': 'Der Durchschnitt', 'text': 'Sophie fragt: "Wie alt sind die Charaktere im Durchschnitt?"', 'image': 'Bild19.png', 'task': 'Orakel, berechne das Durchschnittsalter aller Charaktere.'},
        20: {'title': 'Das Maximum', 'text': 'Maja will wissen: "Welches ist der wertvollste Schatz?"', 'image': 'Bild20.png', 'task': 'Orakel, finde den höchsten Wert unter allen Schätzen.'},
        21: {'title': 'Das Minimum', 'text': 'Sophie interessiert sich für: "Welches ist die niedrigste Heilkraft?"', 'image': 'Bild21.png', 'task': 'Orakel, finde die niedrigste Heilkraft aller Pflanzen.'},
        22: {'title': 'Die Gruppierung', 'text': 'Wibilia erklärt: "Manchmal müssen wir Dinge nach Gruppen ordnen..."', 'image': 'Bild22.png', 'task': 'Orakel, gruppiere alle Tiere nach ihrer Gattung und zähle sie.'},
        23: {'title': 'Die Bedingung für Gruppen', 'text': 'Maja fragt: "Welche Gruppen haben mehr als einen Eintrag?"', 'image': 'Bild23.png', 'task': 'Orakel, zeige nur die Zaubertypen, die mehr als einen Zauber haben.'},
        24: {'title': 'Die Verbindung', 'text': 'Sophie möchte mehr wissen: "Können wir Informationen aus verschiedenen Tabellen kombinieren?"', 'image': 'Bild24.png', 'task': 'Orakel, verbinde Kreaturen mit ihren Leibspeisen.'},
        25: {'title': 'Die linke Verbindung', 'text': 'Wibilia zeigt eine Variante: "Manchmal wollen wir alle Einträge der ersten Tabelle..."', 'image': 'Bild25.png', 'task': 'Orakel, zeige alle Gnome und ihre Werkzeuge (auch die ohne Werkzeug).'},
        26: {'title': 'Die rechte Verbindung', 'text': 'Maja versteht: "Oder alle Einträge der zweiten Tabelle..."', 'image': 'Bild26.png', 'task': 'Orakel, zeige alle Werkzeuge und ihre Gnome (auch die ohne Gnom).'},
        27: {'title': 'Die vollständige Verbindung', 'text': 'Sophie möchte alles sehen: "Können wir alle Einträge aus beiden Tabellen bekommen?"', 'image': 'Bild27.png', 'task': 'Orakel, zeige alle Gnome und Werkzeuge mit vollständiger Verbindung.'},
        28: {'title': 'Die Kreuzverbindung', 'text': 'Wibilia warnt: "Manchmal entstehen sehr viele Kombinationen..."', 'image': 'Bild28.png', 'task': 'Orakel, erstelle alle möglichen Kombinationen von Charakteren und Orten.'},
        29: {'title': 'Die USING-Klausel', 'text': 'Sophie entdeckt: "Es gibt eine elegante Art zu verbinden..."', 'image': 'Bild29.png', 'task': 'Orakel, verbinde zwei Tabellen mit USING-Klausel.'},
        30: {'title': 'Die ON-Bedingung', 'text': 'Maja lernt: "Oder wir definieren die Verbindung selbst..."', 'image': 'Bild30.png', 'task': 'Orakel, verbinde Tabellen mit einer ON-Bedingung.'},
        31: {'title': 'Die Unterabfrage', 'text': 'Wibilia zeigt Fortgeschrittenes: "Manchmal brauchen wir eine Abfrage in der Abfrage..."', 'image': 'Bild31.png', 'task': 'Orakel, finde alle Charaktere, die älter als das Durchschnittsalter sind.'},
        32: {'title': 'Der WITH-Befehl', 'text': 'Sophie lernt: "Wir können auch temporäre Tabellen erstellen..."', 'image': 'Bild32.png', 'task': 'Orakel, verwende WITH um eine temporäre Tabelle zu erstellen.'},
        33: {'title': 'Die CASE-Anweisung', 'text': 'Maja entdeckt: "Wir können auch Bedingungen in der Ausgabe verwenden..."', 'image': 'Bild33.png', 'task': 'Orakel, verwende CASE um Zauber nach Schwierigkeit zu kategorisieren.'},
        34: {'title': 'Die UNION', 'text': 'Wibilia zeigt: "Manchmal müssen wir Ergebnisse zusammenfügen..."', 'image': 'Bild34.png', 'task': 'Orakel, kombiniere zwei Abfragen mit UNION.'},
        35: {'title': 'Die UNION ALL', 'text': 'Sophie versteht: "Oder alle Ergebnisse, auch doppelte..."', 'image': 'Bild35.png', 'task': 'Orakel, kombiniere zwei Abfragen mit UNION ALL.'},
        36: {'title': 'Die INTERSECT', 'text': 'Maja findet: "Manchmal wollen wir nur gemeinsame Ergebnisse..."', 'image': 'Bild36.png', 'task': 'Orakel, finde gemeinsame Einträge mit INTERSECT.'},
        37: {'title': 'Die EXCEPT', 'text': 'Wibilia erklärt: "Oder wir wollen Unterschiede finden..."', 'image': 'Bild37.png', 'task': 'Orakel, finde Unterschiede mit EXCEPT.'},
        38: {'title': 'Das Hinzufügen', 'text': 'Sophie möchte Daten hinzufügen: "Können wir neue Einträge erstellen?"', 'image': 'Bild38.png', 'task': 'Orakel, füge einen neuen Eintrag hinzu mit INSERT.'},
        39: {'title': 'Das Ändern', 'text': 'Maja möchte Daten ändern: "Können wir bestehende Einträge ändern?"', 'image': 'Bild39.png', 'task': 'Orakel, ändere einen Eintrag mit UPDATE.'},
        40: {'title': 'Das große Finale', 'text': 'Wibilia lächelt stolz: "Ihr habt es geschafft! Zum Abschluss müssen wir aufräumen..."', 'image': 'Bild40.png', 'task': 'Orakel, entferne einen Eintrag mit DELETE.'}
    }
    
    story = stories.get(chapter, {'title': 'Unbekanntes Kapitel', 'text': 'Dieses Kapitel existiert nicht.', 'image': 'Bild1.png', 'task': 'Keine Aufgabe verfügbar.'})
    return jsonify(story)

@app.route('/api/hint/<int:chapter>')
def get_hint(chapter):
    hints = {
        1: 'Verwende SELECT und WHERE. Suche in der Tabelle "orte" nach dem Ort mit marker="Stern".',
        2: 'Verwende SELECT * FROM orte WHERE name="Murmelwiese".',
        3: 'Suche in der Tabelle "zutaten" nach dem Lagerort der Zutat mit name="Mondstaub".',
        4: 'Verwende SELECT name FROM pflanzen WHERE typ="Kraut" AND farbe="blau".',
        5: 'Verwende SELECT name FROM zutaten WHERE geschmack="süß" OR geschmack="sauer".',
        6: 'Verwende SELECT * FROM pflanzen WHERE standort IN ("Murmelwiese", "Sternenhain", "Regenbogenhügel").',
        7: 'Verwende SELECT * FROM pflanzen WHERE standort NOT IN ("Murmelwiese", "Sternenhain").',
        8: 'Verwende SELECT * FROM tiere WHERE lebensalter BETWEEN 2 AND 4.',
        9: 'Verwende SELECT * FROM pflanzen WHERE name LIKE "Feder%".',
        10: 'Verwende SELECT * FROM zutaten WHERE geschmack IS NULL.',
        11: 'Verwende SELECT * FROM zutaten WHERE geschmack IS NOT NULL.',
        12: 'Verwende SELECT DISTINCT farbe FROM pflanzen.',
        13: 'Verwende SELECT name FROM tiere ORDER BY name ASC.',
        14: 'Verwende SELECT name FROM zauber ORDER BY name DESC.',
        15: 'Verwende SELECT * FROM charaktere LIMIT 3.',
        16: 'Verwende SELECT COUNT(*) FROM orte.',
        17: 'Verwende SELECT COUNT(name) FROM zauber.',
        18: 'Verwende SELECT SUM(magie_kraft) FROM zutaten.',
        19: 'Verwende SELECT AVG(lebensalter) FROM charaktere.',
        20: 'Verwende SELECT MAX(wert) FROM schaetze.',
        21: 'Verwende SELECT MIN(heilkraft) FROM pflanzen.',
        22: 'Verwende SELECT gattung, COUNT(*) FROM tiere GROUP BY gattung.',
        23: 'Verwende SELECT typ, COUNT(*) FROM zauber GROUP BY typ HAVING COUNT(*) > 1.',
        24: 'Verwende SELECT k.name, l.speise FROM kreaturen k JOIN leibspeisen l ON k.id = l.kreatur_id.',
        25: 'Verwende SELECT g.name, w.name FROM gnome g LEFT JOIN werkzeuge w ON g.id = w.besitzer_id.',
        26: 'Verwende SELECT w.name, g.name FROM werkzeuge w RIGHT JOIN gnome g ON w.besitzer_id = g.id.',
        27: 'Verwende SELECT g.name, w.name FROM gnome g FULL OUTER JOIN werkzeuge w ON g.id = w.besitzer_id.',
        28: 'Verwende SELECT c.name, o.name FROM charaktere c CROSS JOIN orte o.',
        29: 'Verwende USING in einem JOIN-Statement.',
        30: 'Verwende JOIN mit ON-Bedingung.',
        31: 'Verwende eine Unterabfrage mit AVG().',
        32: 'Verwende WITH um eine temporäre Tabelle zu definieren.',
        33: 'Verwende CASE WHEN schwierigkeit < 5 THEN "Einfach" ELSE "Schwer" END.',
        34: 'Verwende UNION um zwei SELECT-Statements zu kombinieren.',
        35: 'Verwende UNION ALL um alle Ergebnisse zu kombinieren.',
        36: 'Verwende INTERSECT um gemeinsame Ergebnisse zu finden.',
        37: 'Verwende EXCEPT um Unterschiede zu finden.',
        38: 'Verwende INSERT INTO tabelle (spalte1, spalte2) VALUES (wert1, wert2).',
        39: 'Verwende UPDATE tabelle SET spalte=wert WHERE bedingung.',
        40: 'Verwende DELETE FROM tabelle WHERE bedingung.'
    }
    
    hint = hints.get(chapter, 'Kein Hinweis verfügbar.')
    return jsonify({'hint': hint})

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
