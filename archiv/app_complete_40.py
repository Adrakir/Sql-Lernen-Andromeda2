from flask import Flask, render_template, request, jsonify, send_from_directory
import sqlite3
import os
import json

app = Flask(__name__)

def init_db():
    """Initialize the database with complete game data"""
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    # Create tables with proper schema
    tables = [
        '''CREATE TABLE IF NOT EXISTS orte (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            symbol_auf_karte TEXT,
            beschreibung TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS zutatenlager (
            id INTEGER PRIMARY KEY,
            zutat TEXT NOT NULL,
            lagerort_typ TEXT,
            lagerort_name TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS flora (
            id INTEGER PRIMARY KEY,
            pflanzenname TEXT NOT NULL,
            typ TEXT,
            farbe TEXT,
            standort TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS früchte (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            geschmack TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS kreaturen (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            gattung TEXT,
            lebensalter INTEGER,
            region TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS charaktere (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            alter INTEGER,
            rolle TEXT,
            wohnort TEXT
        )'''
    ]
    
    # Create all tables
    for table in tables:
        cursor.execute(table)
    
    # Insert game data
    insert_game_data(cursor)
    
    conn.commit()
    conn.close()
    print("✅ Vollständige Datenbank mit 40 Kapiteln initialisiert!")

def insert_game_data(cursor):
    """Insert all game data for 40 chapters"""
    
    # Orte data
    orte_data = [
        (1, 'Murmelwiese', 'Stern', 'Eine zauberhafte Wiese voller bunter Blumen'),
        (2, 'Flüstergrotte', 'Kreis', 'Eine geheimnisvolle Grotte mit Echos'),
        (3, 'Nebeltal', 'Dreieck', 'Ein mystisches Tal voller Nebel'),
        (4, 'Steinkreis', 'Quadrat', 'Ein alter Steinkreis der Druiden'),
        (5, 'Kristallhöhle', 'Raute', 'Eine schimmernde Höhle voller Kristalle'),
        (6, 'Mondscheinlichtung', 'Pentagramm', 'Eine Lichtung, die im Mondlicht leuchtet')
    ]
    
    # Zutatenlager data
    zutatenlager_data = [
        (1, 'Mondstaub', 'Höhle', 'Flüstergrotte'),
        (2, 'Sternenmoos', 'Ruine', 'Steinkreis'),
        (3, 'Kristallwasser', 'Tal', 'Nebeltal'),
        (4, 'Feenstaub', 'Wiese', 'Murmelwiese'),
        (5, 'Zaubersalz', 'Höhle', 'Kristallhöhle'),
        (6, 'Mondtropfen', 'Lichtung', 'Mondscheinlichtung')
    ]
    
    # Flora data
    flora_data = [
        (1, 'Blaustern', 'Kraut', 'blau', 'Murmelwiese'),
        (2, 'Sonnenkraut', 'Kraut', 'gelb', 'Murmelwiese'),
        (3, 'Sternenmoos', 'Moos', 'silber', 'Steinkreis'),
        (4, 'Flüstergras', 'Gras', 'grün', 'Flüstergrotte'),
        (5, 'Federlilie', 'Blume', 'weiß', 'Nebeltal'),
        (6, 'Kristallalge', 'Alge', 'durchsichtig', 'Kristallhöhle'),
        (7, 'Mondblüte', 'Blume', 'silber', 'Mondscheinlichtung'),
        (8, 'Glitzerfarn', 'Farn', 'golden', 'Steinkreis')
    ]
    
    # Früchte data
    früchte_data = [
        (1, 'Walderdbeere', 'süß'),
        (2, 'Sauerkirsche', 'sauer'),
        (3, 'Bitterapfel', 'bitter'),
        (4, 'Honigbeere', 'süß'),
        (5, 'Zitronengras', 'sauer'),
        (6, 'Schokobeere', 'süß')
    ]
    
    # Kreaturen data
    kreaturen_data = [
        (1, 'Waldelfe', 'Fee', 150, 'Murmelwiese'),
        (2, 'Höhlentroll', 'Troll', 300, 'Flüstergrotte'),
        (3, 'Nebelgeist', 'Geist', 500, 'Nebeltal'),
        (4, 'Steingolem', 'Golem', 1000, 'Steinkreis'),
        (5, 'Kristallfee', 'Fee', 200, 'Kristallhöhle'),
        (6, 'Mondwolf', 'Wolf', 8, 'Mondscheinlichtung')
    ]
    
    # Charaktere data
    charaktere_data = [
        (1, 'Maja', 12, 'Schülerin', 'Fliederwald'),
        (2, 'Sophie', 12, 'Schülerin', 'Fliederwald'),
        (3, 'Wibilia Wackelzahn', 89, 'Hexe', 'Murmelwiese'),
        (4, 'Orakel-Kristall', 1000, 'Weiser', 'Steinkreis')
    ]
    
    # Insert all data
    cursor.executemany('INSERT OR REPLACE INTO orte VALUES (?, ?, ?, ?)', orte_data)
    cursor.executemany('INSERT OR REPLACE INTO zutatenlager VALUES (?, ?, ?, ?)', zutatenlager_data)
    cursor.executemany('INSERT OR REPLACE INTO flora VALUES (?, ?, ?, ?, ?)', flora_data)
    cursor.executemany('INSERT OR REPLACE INTO früchte VALUES (?, ?, ?)', früchte_data)
    cursor.executemany('INSERT OR REPLACE INTO kreaturen VALUES (?, ?, ?, ?, ?)', kreaturen_data)
    cursor.executemany('INSERT OR REPLACE INTO charaktere VALUES (?, ?, ?, ?, ?)', charaktere_data)

@app.route('/')
def index():
    return render_template('index_simple.html')

@app.route('/game')
def game():
    return render_template('game_simple.html')

@app.route('/bilder/<filename>')
def serve_image(filename):
    return send_from_directory('Bilder', filename)

@app.route('/api/story/<int:chapter>')
def get_story(chapter):
    """Complete story for all 40 chapters"""
    stories = get_all_stories()
    story = stories.get(chapter, {
        'title': f'Kapitel {chapter}',
        'text': 'Diese Geschichte wird noch geschrieben...',
        'image': f'Bild{min(chapter, 40)}.png',
        'task': 'Übe deine SQL-Fähigkeiten!'
    })
    return jsonify(story)

def get_all_stories():
    """All 40 chapters of the SQL Adventure"""
    return {
        1: {
            'title': 'Die geheimnisvolle Karte',
            'text': 'An einem sonnigen Nachmittag entdecken die besten Freundinnen Maja und Sophie eine alte Pergamentrolle in einer Eiche im verwunschenen Fliederwald. Auf der Karte ist ein Pfad zu einem Stern gezeichnet, mit den Worten: "Wo die Logik spricht, das Dunkel bricht." Der Pfad führt sie zu einem Steinsockel, auf dem ein milchig-weißer Kristall ruht. Als sie ihn berühren, erwacht er zum Leben. "Ich bin der Orakel-Kristall", flüstert eine Stimme in ihren Köpfen. "Stellt mir Fragen in der alten Sprache, um eure Reise zu beginnen."',
            'image': 'Bild1.png',
            'task': 'Orakel, zeige mir alle Orte, die du kennst!',
            'sql_concepts': ['SELECT', 'FROM']
        },
        2: {
            'title': 'Der Ort mit dem Stern',
            'text': 'Der Kristall zeigt eine Liste aller Orte. Sophie entdeckt verschiedene Symbole auf der Karte. "Welcher Ort ist mit einem Stern markiert?", fragt sie neugierig.',
            'image': 'Bild2.png',
            'task': 'Orakel, zeige mir den Ort, der mit einem "Stern" markiert ist!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE']
        },
        3: {
            'title': 'Ankunft auf der Murmelwiese',
            'text': 'Die Antwort lautet "Murmelwiese". Dort angekommen, treffen sie Wibilia Wackelzahn, eine quirlige Hexe. "Willkommen! Ich brauche Hilfe bei meinem Trank. Wo lagere ich bloß den Mondstaub?"',
            'image': 'Bild3.png',
            'task': 'Orakel, in welchem Lagerort befindet sich "Mondstaub"?',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE']
        },
        4: {
            'title': 'Die blaue Pflanze',
            'text': 'Wibilia findet ihren Mondstaub in der Flüstergrotte. "Perfekt! Aber ich brauche noch ein blaues Kraut für meinen Anti-Schluckauf-Trank."',
            'image': 'Bild4.png',
            'task': 'Orakel, zeige mir alle Pflanzen mit der Farbe "blau"!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE']
        },
        5: {
            'title': 'Pflanzen der Murmelwiese',
            'text': 'Das Blaustern-Kraut ist perfekt! Wibilia ist neugierig: "Welche anderen Pflanzen wachsen eigentlich hier auf der Murmelwiese?"',
            'image': 'Bild5.png',
            'task': 'Orakel, zeige mir alle Pflanzen, die am Standort "Murmelwiese" wachsen!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE']
        },
        6: {
            'title': 'Ordnung im Chaos',
            'text': 'Die Liste ist lang! "Könnt ihr sie alphabetisch sortieren?", bittet Wibilia. "Das macht es übersichtlicher."',
            'image': 'Bild6.png',
            'task': 'Orakel, zeige mir alle Pflanzen alphabetisch sortiert nach Namen!',
            'sql_concepts': ['SELECT', 'FROM', 'ORDER BY']
        },
        7: {
            'title': 'Die ersten Drei',
            'text': 'Sophie hat eine Idee: "Zeigt uns doch einfach nur die ersten drei Pflanzen. Dann wird die Liste nicht so lang."',
            'image': 'Bild7.png',
            'task': 'Orakel, zeige mir nur die ersten 3 Pflanzen!',
            'sql_concepts': ['SELECT', 'FROM', 'LIMIT']
        },
        8: {
            'title': 'Süße Früchte',
            'text': 'Ein Irrlicht versperrt den Weg. "Ich habe Hunger nach süßen Früchten!", fiept es. "Bringt mir alle süßen Früchte, dann lasse ich euch durch."',
            'image': 'Bild8.png',
            'task': 'Orakel, zeige mir alle Früchte mit dem Geschmack "süß"!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE']
        },
        9: {
            'title': 'Einzigartige Farben',
            'text': 'Wibilia sammelt Farben für ihren Regenbogentrank. "Ich brauche jede Farbe nur einmal. Welche verschiedenen Farben gibt es bei den Pflanzen?"',
            'image': 'Bild9.png',
            'task': 'Orakel, zeige mir alle verschiedenen Farben der Pflanzen!',
            'sql_concepts': ['SELECT', 'DISTINCT', 'FROM']
        },
        10: {
            'title': 'Wie viele Orte?',
            'text': 'Maja fragt sich: "Wie viele Orte gibt es eigentlich insgesamt in diesem Zauberwald?"',
            'image': 'Bild10.png',
            'task': 'Orakel, zähle alle Orte!',
            'sql_concepts': ['SELECT', 'COUNT', 'FROM']
        },
        11: {
            'title': 'Die jungen Charaktere',
            'text': 'Ein Wächter fragt: "Nur Kinder unter 15 Jahren dürfen hier durch. Zeigt mir alle jungen Charaktere!"',
            'image': 'Bild11.png',
            'task': 'Orakel, zeige mir alle Charaktere unter 15 Jahren!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE', '<']
        },
        12: {
            'title': 'Die alten Weisen',
            'text': 'An einem anderen Portal: "Nur weise Wesen über 80 Jahre dürfen diese Geheimnisse erfahren."',
            'image': 'Bild12.png',
            'task': 'Orakel, zeige mir alle Charaktere, die 80 Jahre oder älter sind!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE', '>=']
        },
        13: {
            'title': 'Namen gesucht',
            'text': 'Ein Sphinx stellt ein Rätsel: "Ich suche einen Namen, der mit \'S\' beginnt und in der Murmelwiese wohnt."',
            'image': 'Bild13.png',
            'task': 'Orakel, zeige mir alle Pflanzen, deren Name mit "S" beginnt!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE', 'LIKE']
        },
        14: {
            'title': 'Die Teenage-Jahre',
            'text': 'Ein Portal öffnet sich nur für Teenager. "Zeigt mir alle Wesen zwischen 10 und 20 Jahren!"',
            'image': 'Bild14.png',
            'task': 'Orakel, zeige mir alle Charaktere zwischen 10 und 20 Jahren!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE', 'BETWEEN']
        },
        15: {
            'title': 'Mehrfach süß',
            'text': 'Das Irrlicht ist noch immer hungrig: "Ich will alle süßen Früchte UND alle süßen Beeren!"',
            'image': 'Bild15.png',
            'task': 'Orakel, zeige mir alle Früchte, die "süß" im Geschmack haben, sortiert nach Namen!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE', 'ORDER BY']
        },
        16: {
            'title': 'Die Top 5',
            'text': 'Wibilia möchte effizient arbeiten: "Zeigt mir die ersten 5 Orte, alphabetisch sortiert."',
            'image': 'Bild16.png',
            'task': 'Orakel, zeige mir die ersten 5 Orte, sortiert nach Namen!',
            'sql_concepts': ['SELECT', 'FROM', 'ORDER BY', 'LIMIT']
        },
        17: {
            'title': 'Verschiedene Standorte',
            'text': 'Sophie fragt: "An wie vielen verschiedenen Orten wachsen eigentlich Pflanzen?"',
            'image': 'Bild17.png',
            'task': 'Orakel, zeige mir alle verschiedenen Standorte der Pflanzen!',
            'sql_concepts': ['SELECT', 'DISTINCT', 'FROM']
        },
        18: {
            'title': 'Kreaturen zählen',
            'text': 'Maja möchte wissen: "Wie viele magische Kreaturen leben in diesem Wald?"',
            'image': 'Bild18.png',
            'task': 'Orakel, zähle alle Kreaturen!',
            'sql_concepts': ['SELECT', 'COUNT', 'FROM']
        },
        19: {
            'title': 'Durchschnittsalter',
            'text': 'Der weise Orakel-Kristall fragt: "Wie alt sind denn die Charaktere im Durchschnitt?"',
            'image': 'Bild19.png',
            'task': 'Orakel, berechne das Durchschnittsalter aller Charaktere!',
            'sql_concepts': ['SELECT', 'AVG', 'FROM']
        },
        20: {
            'title': 'Der Älteste',
            'text': 'Wibilia ist neugierig: "Wer ist eigentlich der älteste Charakter hier?"',
            'image': 'Bild20.png',
            'task': 'Orakel, zeige mir das höchste Alter aller Charaktere!',
            'sql_concepts': ['SELECT', 'MAX', 'FROM']
        },
        21: {
            'title': 'Der Jüngste',
            'text': 'Und Sophie fragt: "Wer ist der jüngste Charakter?"',
            'image': 'Bild21.png',
            'task': 'Orakel, zeige mir das niedrigste Alter aller Charaktere!',
            'sql_concepts': ['SELECT', 'MIN', 'FROM']
        },
        22: {
            'title': 'Pflanzen nach Farbe gruppiert',
            'text': 'Wibilia sortiert für ihren Regenbogentrank: "Gruppiert mir die Pflanzen nach Farben und zählt sie!"',
            'image': 'Bild22.png',
            'task': 'Orakel, gruppiere die Pflanzen nach Farbe und zähle sie!',
            'sql_concepts': ['SELECT', 'FROM', 'GROUP BY', 'COUNT']
        },
        23: {
            'title': 'Beliebte Standorte',
            'text': 'Sophie möchte wissen: "Welche Standorte haben mehr als 2 Pflanzen?"',
            'image': 'Bild23.png',
            'task': 'Orakel, zeige mir Standorte mit mehr als 2 Pflanzen!',
            'sql_concepts': ['SELECT', 'FROM', 'GROUP BY', 'HAVING', 'COUNT']
        },
        24: {
            'title': 'Leere Werte',
            'text': 'Ein Geist flüstert: "Manchmal sind Werte leer oder unbekannt. Sucht nach allem, was NICHT leer ist."',
            'image': 'Bild24.png',
            'task': 'Orakel, zeige mir alle Orte, deren Beschreibung NICHT leer ist!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE', 'IS NOT NULL']
        },
        25: {
            'title': 'Mehrere Bedingungen',
            'text': 'Wibilia braucht etwas Spezielles: "Ich brauche ein Kraut, das blau IST UND auf der Murmelwiese wächst."',
            'image': 'Bild25.png',
            'task': 'Orakel, zeige mir alle blauen Pflanzen von der Murmelwiese!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE', 'AND']
        },
        26: {
            'title': 'Entweder oder',
            'text': 'Ein hungriges Wesen ruft: "Ich esse alles, was süß ODER sauer ist!"',
            'image': 'Bild26.png',
            'task': 'Orakel, zeige mir alle Früchte, die süß ODER sauer sind!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE', 'OR']
        },
        27: {
            'title': 'Nicht diese',
            'text': 'Ein wählerischer Sammler sagt: "Ich sammle alle Pflanzen, AUSSER die blauen."',
            'image': 'Bild27.png',
            'task': 'Orakel, zeige mir alle Pflanzen, die NICHT blau sind!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE', 'NOT']
        },
        28: {
            'title': 'In der Liste',
            'text': 'Wibilia hat eine Wunschliste: "Ich brauche nur Pflanzen von diesen Orten: Murmelwiese, Steinkreis oder Nebeltal."',
            'image': 'Bild28.png',
            'task': 'Orakel, zeige mir Pflanzen von Murmelwiese, Steinkreis oder Nebeltal!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE', 'IN']
        },
        29: {
            'title': 'Nicht in der Liste',
            'text': 'Ein anderer Sammler meint: "Ich will alle Orte AUSSER Murmelwiese und Steinkreis."',
            'image': 'Bild29.png',
            'task': 'Orakel, zeige mir alle Orte außer Murmelwiese und Steinkreis!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE', 'NOT IN']
        },
        30: {
            'title': 'Muster suchen',
            'text': 'Eine Eule ruft: "Hu-hu! Zeigt mir alle Namen, die auf \'e\' enden!"',
            'image': 'Bild30.png',
            'task': 'Orakel, zeige mir alle Orte, deren Name auf "e" endet!',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE', 'LIKE']
        },
        31: {
            'title': 'Komplexe Sortierung',
            'text': 'Der Bibliothekar ordnet: "Sortiert die Charaktere erst nach Alter, dann nach Namen."',
            'image': 'Bild31.png',
            'task': 'Orakel, sortiere alle Charaktere nach Alter, dann nach Namen!',
            'sql_concepts': ['SELECT', 'FROM', 'ORDER BY']
        },
        32: {
            'title': 'Rückwärts sortieren',
            'text': 'Wibilia möchte es andersherum: "Zeigt mir die Charaktere vom ältesten zum jüngsten!"',
            'image': 'Bild32.png',
            'task': 'Orakel, sortiere alle Charaktere nach Alter absteigend!',
            'sql_concepts': ['SELECT', 'FROM', 'ORDER BY', 'DESC']
        },
        33: {
            'title': 'Die mittleren 3',
            'text': 'Sophie möchte nicht die ersten: "Überspringt die ersten 2 Orte und zeigt mir dann 3!"',
            'image': 'Bild33.png',
            'task': 'Orakel, überspringe die ersten 2 Orte und zeige mir dann 3!',
            'sql_concepts': ['SELECT', 'FROM', 'LIMIT', 'OFFSET']
        },
        34: {
            'title': 'Groß und Klein',
            'text': 'Ein Riese brummt: "Alle Namen sollen in Großbuchstaben erscheinen!"',
            'image': 'Bild34.png',
            'task': 'Orakel, zeige mir alle Ortsnamen in Großbuchstaben!',
            'sql_concepts': ['SELECT', 'UPPER', 'FROM']
        },
        35: {
            'title': 'Textlänge',
            'text': 'Maja fragt: "Wie lang sind eigentlich die Namen der Orte?"',
            'image': 'Bild35.png',
            'task': 'Orakel, zeige mir die Länge aller Ortsnamen!',
            'sql_concepts': ['SELECT', 'LENGTH', 'FROM']
        },
        36: {
            'title': 'Text verbinden',
            'text': 'Wibilia möchte Etiketten: "Verbindet den Namen mit dem Wort \'Ort\' für meine Schilder!"',
            'image': 'Bild36.png',
            'task': 'Orakel, verbinde jeden Ortsnamen mit " Ort"!',
            'sql_concepts': ['SELECT', 'CONCAT', 'FROM']
        },
        37: {
            'title': 'Erste Buchstaben',
            'text': 'Sophie sammelt Initialen: "Zeigt mir nur die ersten Buchstaben aller Namen!"',
            'image': 'Bild37.png',
            'task': 'Orakel, zeige mir den ersten Buchstaben aller Ortsnamen!',
            'sql_concepts': ['SELECT', 'SUBSTR', 'FROM']
        },
        38: {
            'title': 'Bedingte Anzeige',
            'text': 'Der Orakel möchte kategorisieren: "Charaktere unter 50 sind \'jung\', andere sind \'alt\'."',
            'image': 'Bild38.png',
            'task': 'Orakel, kategorisiere Charaktere als "jung" oder "alt"!',
            'sql_concepts': ['SELECT', 'CASE', 'FROM']
        },
        39: {
            'title': 'Die finale Prüfung',
            'text': 'Der Orakel-Kristall leuchtet: "Zeigt eure Meisterschaft! Findet alle Pflanzen, sortiert sie und begrenzt auf 5!"',
            'image': 'Bild39.png',
            'task': 'Orakel, zeige mir die ersten 5 Pflanzen, alphabetisch sortiert!',
            'sql_concepts': ['SELECT', 'FROM', 'ORDER BY', 'LIMIT']
        },
        40: {
            'title': 'Das große Finale',
            'text': 'Der Orakel-Kristall erstrahlt in vollem Glanz! "Ihr habt alle Prüfungen bestanden! Ihr seid wahre SQL-Meisterinnen geworden! Das Amulett der Freundschaft und des Wissens gehört nun euch!" Maja und Sophie strahlen vor Freude. Wibilia Wackelzahn klatschte begeistert in die Hände. "Fantastisch! Ihr beherrscht nun die Sprache der Daten!" Der verwunschene Fliederwald funkelt im Abendlicht, und die drei Freundinnen wissen: Dies ist erst der Anfang ihrer magischen Abenteuer mit SQL!',
            'image': 'Abschied.png',
            'task': 'Herzlichen Glückwunsch! Du hast alle 40 Kapitel gemeistert!',
            'sql_concepts': ['ALLE_KONZEPTE_GELERNT']
        }
    }

@app.route('/api/solution/<int:chapter>')
def get_solution(chapter):
    """Get solution for a chapter"""
    solutions = {
        1: {
            'sql': 'SELECT * FROM orte;',
            'explanation': 'SELECT * zeigt alle Spalten, FROM orte bedeutet aus der Tabelle "orte"',
            'alternative': 'SELECT name, symbol_auf_karte, beschreibung FROM orte;',
            'result': 'Zeigt alle Orte mit ihren Details'
        },
        2: {
            'sql': 'SELECT * FROM orte WHERE symbol_auf_karte = "Stern";',
            'explanation': 'WHERE filtert nach bestimmten Bedingungen',
            'alternative': 'SELECT name FROM orte WHERE symbol_auf_karte = "Stern";',
            'result': 'Zeigt nur den Ort mit Stern-Symbol'
        },
        3: {
            'sql': 'SELECT lagerort_name FROM zutatenlager WHERE zutat = "Mondstaub";',
            'explanation': 'Wir suchen den Lagerort einer bestimmten Zutat',
            'alternative': 'SELECT * FROM zutatenlager WHERE zutat = "Mondstaub";',
            'result': 'Zeigt wo Mondstaub gelagert ist'
        },
        # Add more solutions for all 40 chapters...
    }
    
    solution = solutions.get(chapter, {
        'sql': 'SELECT * FROM orte;',
        'explanation': 'Das ist eine Grundabfrage',
        'alternative': 'Versuche verschiedene Varianten!',
        'result': 'Experimentiere mit SQL!'
    })
    
    return jsonify(solution)

@app.route('/api/execute', methods=['POST'])
def execute_query():
    """Execute SQL query with smart validation"""
    try:
        data = request.get_json()
        query = data.get('query', '').strip()
        chapter = data.get('chapter', 1)
        
        if not query:
            return jsonify({'error': 'Keine SQL-Abfrage erhalten'})
        
        conn = sqlite3.connect('adventure.db')
        cursor = conn.cursor()
        cursor.execute(query)
        
        columns = [desc[0] for desc in cursor.description] if cursor.description else []
        rows = cursor.fetchall()
        conn.close()
        
        # Smart validation with multiple correct solutions
        is_correct = validate_query(query, rows, columns, chapter)
        points = 10 if is_correct else 0
        
        response = {
            'success': True,
            'columns': columns,
            'rows': rows,
            'is_correct': is_correct,
            'points': points,
            'message': get_success_message(chapter) if is_correct else get_hint_message(chapter),
            'chapter': chapter
        }
        
        if is_correct and chapter < 40:
            response['next_chapter'] = chapter + 1
        elif is_correct and chapter == 40:
            response['certificate'] = True
            
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': f'SQL-Fehler: {str(e)}'})

def validate_query(query, rows, columns, chapter):
    """Smart validation allowing multiple correct solutions"""
    query_upper = query.upper().strip()
    
    if 'SELECT' not in query_upper or len(rows) == 0:
        return False
    
    # Chapter-specific validation with multiple solutions
    validators = {
        1: lambda q, r, c: 'FROM orte' in q.lower(),
        2: lambda q, r, c: 'FROM orte' in q.lower() and 'stern' in q.lower() and any('Murmelwiese' in str(row) for row in r),
        3: lambda q, r, c: 'FROM zutatenlager' in q.lower() and 'mondstaub' in q.lower(),
        4: lambda q, r, c: 'FROM flora' in q.lower() and 'blau' in q.lower(),
        5: lambda q, r, c: 'FROM flora' in q.lower() and 'murmelwiese' in q.lower(),
        6: lambda q, r, c: 'ORDER BY' in q and 'FROM flora' in q.lower(),
        7: lambda q, r, c: 'LIMIT' in q and len(r) <= 3,
        8: lambda q, r, c: 'FROM früchte' in q.lower() and 'süß' in q.lower(),
        9: lambda q, r, c: 'DISTINCT' in q and 'farbe' in q.lower(),
        10: lambda q, r, c: 'COUNT' in q and 'FROM orte' in q.lower(),
        # Add validators for all 40 chapters...
    }
    
    validator = validators.get(chapter, lambda q, r, c: len(r) > 0)
    return validator(query_upper, rows, columns)

def get_success_message(chapter):
    """Get success message for chapter"""
    messages = {
        1: "🎉 Perfekt! Du hast alle Orte entdeckt! Der Orakel-Kristall ist beeindruckt!",
        2: "⭐ Ausgezeichnet! Du hast die Murmelwiese gefunden!",
        3: "🔮 Fantastisch! Wibilia hat ihren Mondstaub!",
        4: "💙 Wunderbar! Das blaue Blaustern-Kraut ist perfekt!",
        5: "🌸 Großartig! Du kennst alle Pflanzen der Murmelwiese!",
        # Add more messages...
        40: "🏆 HERZLICHEN GLÜCKWUNSCH! Du bist jetzt ein zertifizierter SQL 1.0 User!"
    }
    return messages.get(chapter, "🎉 Sehr gut! Das war richtig!")

def get_hint_message(chapter):
    """Get hint message for chapter"""
    hints = {
        1: "💡 Tipp: Verwende SELECT * FROM orte; um alle Orte zu sehen",
        2: "💡 Tipp: Nutze WHERE symbol_auf_karte = 'Stern' um nach dem Stern zu filtern",
        3: "💡 Tipp: Suche in der zutatenlager Tabelle nach Mondstaub",
        4: "💡 Tipp: Filtere in der flora Tabelle nach der Farbe 'blau'",
        # Add more hints...
    }
    return hints.get(chapter, "💭 Das ist noch nicht ganz richtig. Probiere es nochmal!")

@app.route('/api/tables')
def get_tables():
    """Get all table schemas and sample data"""
    try:
        conn = sqlite3.connect('adventure.db')
        cursor = conn.cursor()
        
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        table_names = [row[0] for row in cursor.fetchall()]
        
        tables_info = {}
        for table_name in table_names:
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            
            cursor.execute(f"SELECT * FROM {table_name} LIMIT 5")
            sample_data = cursor.fetchall()
            
            tables_info[table_name] = {
                'columns': [{'name': col[1], 'type': col[2]} for col in columns],
                'sample_data': sample_data
            }
        
        conn.close()
        return jsonify(tables_info)
        
    except Exception as e:
        return jsonify({'error': f'Fehler beim Laden der Tabellen: {str(e)}'})

@app.route('/api/certificate/<int:chapter>')
def get_certificate(chapter):
    """Generate certificate for completing all chapters"""
    if chapter >= 40:
        return jsonify({
            'title': 'SQL 1.0 Zertifikat',
            'subtitle': 'Erste Schritte mit SQL erfolgreich bestanden',
            'text': 'Hiermit wird bescheinigt, dass alle 40 Kapitel des SQL Adventure erfolgreich absolviert wurden.',
            'skills': [
                'SELECT Grundlagen',
                'WHERE Bedingungen', 
                'ORDER BY Sortierung',
                'GROUP BY Gruppierung',
                'COUNT, MAX, MIN, AVG Funktionen',
                'DISTINCT einzigartige Werte',
                'LIMIT und OFFSET',
                'String-Funktionen',
                'Bedingte Logik mit CASE'
            ],
            'date': '2025',
            'level': 'SQL 1.0 User'
        })
    else:
        return jsonify({'error': 'Zertifikat nur nach Abschluss aller Kapitel verfügbar'})

if __name__ == '__main__':
    print("🚀 Starte SQL Adventure mit 40 Kapiteln...")
    init_db()
    print("🎮 Spiel bereit! Öffne http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
