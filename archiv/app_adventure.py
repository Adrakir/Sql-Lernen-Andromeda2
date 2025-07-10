from flask import Flask, render_template, request, jsonify, send_from_directory
import sqlite3
import os

app = Flask(__name__)

def init_db():
    """Initialize the database with complete game data"""
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    # Create all game tables
    tables = [
        '''CREATE TABLE IF NOT EXISTS characters (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER,
            role TEXT,
            location TEXT,
            description TEXT
        )''',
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
            farbe TEXT
        )''',
        '''CREATE TABLE IF NOT EXISTS früchte (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            geschmack TEXT
        )'''
    ]
    
    for table_sql in tables:
        cursor.execute(table_sql)
    
    # Clear existing data
    for table in ['characters', 'orte', 'zutatenlager', 'flora', 'früchte']:
        cursor.execute(f'DELETE FROM {table}')
      # Insert game data
    characters = [
        (1, 'Maja', 12, 'Schülerin', 'Fliederwald'),
        (2, 'Sophie', 12, 'Schülerin', 'Fliederwald'),
        (3, 'Wibilia Wackelzahn', 89, 'Hexe', 'Murmelwiese')
    ]
    
    orte_data = [
        (1, 'Murmelwiese', 'Stern', 'Eine bunte Wiese voller Blumen'),
        (2, 'Flüstergrotte', 'Höhle', 'Eine geheimnisvolle Höhle'),
        (3, 'Steinkreis', 'Kristall', 'Alter Steinkreis mit Orakel-Kristall'),
        (4, 'Fliederwald', 'Baum', 'Verwunschener Wald voller Geheimnisse')
    ]
    
    zutatenlager_data = [
        (1, 'Mondstaub', 'Höhle', 'Flüstergrotte'),
        (2, 'Sternenmoos', 'Baum', 'Uralte Eiche'),
        (3, 'Kristallwasser', 'Quelle', 'Silberquelle')
    ]
    
    flora_data = [
        (1, 'Sonnenkraut', 'Kraut', 'blau'),
        (2, 'Waldbeere', 'Beere', 'rot'),
        (3, 'Mondblume', 'Blume', 'weiß'),
        (4, 'Giftefeu', 'Kraut', 'grün')
    ]
    
    früchte_data = [
        (1, 'Walderdbeere', 'süß'),
        (2, 'Sauerkirsche', 'sauer'),
        (3, 'Bitterapfel', 'bitter'),
        (4, 'Honigbeere', 'süß')
    ]
    
    cursor.executemany('INSERT INTO characters VALUES (?, ?, ?, ?, ?)', characters)
    cursor.executemany('INSERT INTO orte VALUES (?, ?, ?, ?)', orte_data)
    cursor.executemany('INSERT INTO zutatenlager VALUES (?, ?, ?, ?)', zutatenlager_data)
    cursor.executemany('INSERT INTO flora VALUES (?, ?, ?, ?)', flora_data)
    cursor.executemany('INSERT INTO früchte VALUES (?, ?, ?)', früchte_data)
    
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/game')
def game():
    return render_template('game.html')

@app.route('/grundlagen')
def grundlagen():
    return render_template('grundlagen.html')

@app.route('/api/execute_sql', methods=['POST'])
def execute_sql():
    try:
        query = request.json.get('query', '').strip()
        chapter = request.json.get('chapter', 1)
        
        if not query:
            return jsonify({'error': 'Keine SQL-Abfrage eingegeben!'})
        
        # Validate SQL command
        allowed_commands = ['SELECT', 'select']
        if not any(query.upper().startswith(cmd.upper()) for cmd in allowed_commands):
            return jsonify({'error': 'Nur SELECT-Abfragen sind in diesem Spiel erlaubt!'})
        
        conn = sqlite3.connect('adventure.db')
        cursor = conn.cursor()
        cursor.execute(query)
        
        columns = [description[0] for description in cursor.description]
        rows = cursor.fetchall()
        
        conn.close()
        
        # Check if solution is correct for current chapter
        is_correct = check_solution(query, chapter, rows)
        
        response = {
            'success': True,
            'columns': columns,
            'rows': rows,
            'is_correct': is_correct,
            'message': 'Sehr gut!' if is_correct else 'Das ist ein Anfang, aber nicht ganz richtig...'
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
        5: lambda q, r: 'OR' in q and ('SÜß' in q.upper() or 'SAUER' in q.upper())
    }
    
    return solutions.get(chapter, lambda q, r: False)(query_upper, rows)

@app.route('/api/story/<int:chapter>')
def get_story(chapter):
    stories = {
        1: {
            'title': 'Die geheimnisvolle Karte',
            'text': 'An einem sonnigen Nachmittag entdecken die besten Freundinnen Maja und Sophie eine alte Pergamentrolle in einer Eiche im verwunschenen Fliederwald. Sophie, mit ihren braunen Zöpfen, betrachtet die Karte aufmerksam. "Schau Maja, hier ist ein Pfad zu einem Stern gezeichnet!"',
            'image': 'Bild1.png',
            'task': 'Orakel, zeige uns den Namen des Ortes, der auf der Karte mit einem "Stern" markiert ist.',
            'hint': 'Verwende SELECT name FROM orte WHERE...',
            'solution': 'SELECT name FROM orte WHERE symbol_auf_karte = \'Stern\';'
        },
        2: {
            'title': 'Ein Blick auf das Ganze',
            'text': 'Die Antwort des Kristalls lautet "Murmelwiese". Dort angekommen, sind Maja und Sophie überwältigt von den vielen bunten Blumen und summenden Insekten. "Ich wünschte, wir wüssten alles über diesen Ort", sagt Maja.',
            'image': 'Bild2.png',
            'task': 'Orakel, zeige uns alle Informationen über die Murmelwiese.',
            'hint': 'Verwende SELECT * um alle Spalten zu zeigen',
            'solution': 'SELECT * FROM orte WHERE name = \'Murmelwiese\';'
        },
        3: {
            'title': 'Wibilias erste Prüfung',
            'text': 'Auf der Murmelwiese treffen sie eine quirlige, rothaarige Hexe. "Ich bin Wibilia Wackelzahn!", kichert sie. "Für meinen Trank brauche ich dringend Mondstaub. Findet heraus, in welcher Höhle ich ihn gelagert habe!"',
            'image': 'Bild3.png',
            'task': 'Orakel, finde den Namen des Lagerorts für die Zutat "Mondstaub".',
            'hint': 'Suche in der Tabelle zutatenlager nach der Zutat Mondstaub',
            'solution': 'SELECT lagerort_name FROM zutatenlager WHERE zutat = \'Mondstaub\';'
        },
        4: {
            'title': 'Die doppelte Bedingung',
            'text': 'Sie finden den Mondstaub in der "Flüstergrotte". Wibilia ist beeindruckt. "Nicht schlecht! Aber jetzt wird es kniffliger. Ich brauche noch etwas: ein Kraut, das blau ist. Nur das blaue Sonnenkraut hilft gegen Schluckauf!"',
            'image': 'Bild4.png',
            'task': 'Orakel, finde den Namen der Pflanze, die ein "Kraut" ist UND die Farbe "blau" hat.',
            'hint': 'Verwende AND um zwei Bedingungen zu verknüpfen',
            'solution': 'SELECT pflanzenname FROM flora WHERE typ = \'Kraut\' AND farbe = \'blau\';'
        },
        5: {
            'title': 'Entweder ... oder!',
            'text': 'Ein Irrlicht versperrt den Weg. "Ich habe Hunger!", fiept es. "Bringt mir eine Frucht vom Waldboden. Es ist mir egal, ob sie süß oder sauer schmeckt, Hauptsache, sie ist lecker!"',
            'image': 'Bild5.png',
            'task': 'Orakel, zeige uns die Namen aller Früchte, deren Geschmack "süß" ODER "sauer" ist.',
            'hint': 'Verwende OR um mehrere Möglichkeiten zu erlauben',
            'solution': 'SELECT name FROM früchte WHERE geschmack = \'süß\' OR geschmack = \'sauer\';'
        },
        6: {
            'title': 'Die Suche nach besonderen Beeren',
            'text': 'Wibilia schickt sie los, um eine Liste spezifischer, seltener Kräuter für einen Wachstumstrank zu finden. "Ich brauche genau diese drei Kräuter", erklärt sie.',
            'image': 'Bild6.png',
            'task': 'Orakel, zeige uns die Standorte der Kräuter "Sonnenkraut", "Sternenmoos" und "Flüstergras".',
            'hint': 'Verwende IN um mehrere Werte zu suchen',
            'solution': 'SELECT standort FROM flora WHERE pflanzenname IN (\'Sonnenkraut\', \'Sternenmoos\', \'Flüstergras\');'
        },
        7: {
            'title': 'Was wir nicht brauchen',
            'text': 'Ein Pfad ist von giftigen und harmlosen Pflanzen überwuchert. Sie müssen die giftigen identifizieren, indem sie alle Pflanzen anzeigen, die NICHT zu den bekannten harmlosen Arten gehören.',
            'image': 'Bild7.png',
            'task': 'Orakel, liste alle Pflanzen auf diesem Pfad, deren Namen NICHT "Heilwurz" oder "Friedenslilie" sind.',
            'hint': 'Verwende NOT IN um bestimmte Werte auszuschließen',
            'solution': 'SELECT pflanzenname FROM pfad_flora WHERE pflanzenname NOT IN (\'Heilwurz\', \'Friedenslilie\');'
        },
        8: {
            'title': 'Die Pilze des Nebeltals',
            'text': 'Im Nebeltal wachsen magische Pilze, aber nur die mittelhohen haben die richtige Wirkung für Wibilias Zauber.',
            'image': 'Bild8.png',
            'task': 'Orakel, zeige uns alle Pilze, deren Höhe ZWISCHEN 10 UND 15 Zentimetern liegt.',
            'hint': 'Verwende BETWEEN um einen Wertebereich zu definieren',
            'solution': 'SELECT pilzname FROM pilze WHERE höhe BETWEEN 10 AND 15;'
        },
        9: {
            'title': 'Das Flüstern im Wind',
            'text': 'Ein Rätsel eines Windgeistes besagt: "Mein bester Freund ist ein Tier, dessen Name mit \'Feder\' beginnt."',
            'image': 'Bild9.png',
            'task': 'Orakel, finde alle Kreaturen, deren Name mit "Feder" beginnt.',
            'hint': 'Verwende LIKE mit % für Muster-Suche',
            'solution': 'SELECT name FROM kreaturen WHERE name LIKE \'Feder%\';'
        },
        10: {
            'title': 'Die vergessenen Ruinen',
            'text': 'Sie erkunden eine Ruine und wollen wissen, welche Kammern noch unentdeckte Geheimnisse bergen.',
            'image': 'Bild10.png',
            'task': 'Orakel, zeige uns alle Kammern der Ruine, deren Spalte geheimnis_entdeckt_am leer ist.',
            'hint': 'Verwende IS NULL um leere Werte zu finden',
            'solution': 'SELECT kammer_name FROM ruinen_kammern WHERE geheimnis_entdeckt_am IS NULL;'
        }
        # ... weitere Kapitel bis 40 würden hier folgen
    }
    
    return jsonify(stories.get(chapter, {'error': 'Kapitel nicht gefunden'}))

@app.route('/api/hint/<int:chapter>')
def get_hint(chapter):
    """Oracle hints for each chapter"""
    hints = {
        1: "🔮 Das Orakel flüstert: 'Suche in der Tabelle orte nach dem Symbol Stern...'",
        2: "🔮 Das Orakel rät: 'Verwende SELECT * um alle Informationen zu sehen...'",
        3: "🔮 Das Orakel deutet: 'In zutatenlager findest du, wo Mondstaub liegt...'"
    }
    
    return jsonify({'hint': hints.get(chapter, "🔮 Das Orakel schweigt...")})

@app.route('/bilder/<filename>')
def serve_image(filename):
    """Serve images from Bilder folder"""
    return send_from_directory('Bilder', filename)

if __name__ == '__main__':
    init_db()
    print("🌟 SQL-Adventure: Maja & Sophie startet...")
    print("🎮 Server läuft auf http://localhost:5000")
    print("🔮 Das Orakel erwacht...")
    app.run(debug=True, host='0.0.0.0', port=5000)
