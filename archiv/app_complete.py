from flask import Flask, render_template, request, jsonify, send_from_directory
import sqlite3
import os

app = Flask(__name__)

def init_db():
    """Initialize the database with complete game data for all 40 chapters"""
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    # Create all game tables
    tables = [
        '''CREATE TABLE IF NOT EXISTS characters (id INTEGER PRIMARY KEY, name TEXT NOT NULL, age INTEGER, role TEXT, location TEXT)''',
        '''CREATE TABLE IF NOT EXISTS orte (id INTEGER PRIMARY KEY, name TEXT NOT NULL, symbol_auf_karte TEXT, beschreibung TEXT)''',
        '''CREATE TABLE IF NOT EXISTS zutatenlager (id INTEGER PRIMARY KEY, zutat TEXT NOT NULL, lagerort_typ TEXT, lagerort_name TEXT)''',
        '''CREATE TABLE IF NOT EXISTS flora (id INTEGER PRIMARY KEY, pflanzenname TEXT NOT NULL, typ TEXT, farbe TEXT, standort TEXT)''',
        '''CREATE TABLE IF NOT EXISTS früchte (id INTEGER PRIMARY KEY, name TEXT NOT NULL, geschmack TEXT)''',
        '''CREATE TABLE IF NOT EXISTS pfad_flora (id INTEGER PRIMARY KEY, pflanzenname TEXT NOT NULL)''',
        '''CREATE TABLE IF NOT EXISTS pilze (id INTEGER PRIMARY KEY, pilzname TEXT NOT NULL, höhe INTEGER, höhle TEXT)''',
        '''CREATE TABLE IF NOT EXISTS kreaturen (id INTEGER PRIMARY KEY, name TEXT NOT NULL, alter INTEGER, gattung TEXT, region TEXT)''',
        '''CREATE TABLE IF NOT EXISTS ruinen_kammern (id INTEGER PRIMARY KEY, kammer_name TEXT NOT NULL, geheimnis_entdeckt_am TEXT)''',
        '''CREATE TABLE IF NOT EXISTS blumen (id INTEGER PRIMARY KEY, name TEXT NOT NULL, farbe TEXT, standort TEXT)''',
        '''CREATE TABLE IF NOT EXISTS inventar (id INTEGER PRIMARY KEY, gegenstand TEXT NOT NULL, typ TEXT, energiepunkte INTEGER)''',
        '''CREATE TABLE IF NOT EXISTS edelsteine (id INTEGER PRIMARY KEY, name TEXT NOT NULL, größe_in_mm REAL, mine TEXT, magisch INTEGER DEFAULT 0)''',
        '''CREATE TABLE IF NOT EXISTS wächterstatuen (id INTEGER PRIMARY KEY, wächter_name TEXT NOT NULL, aktivierungs_zeitpunkt TEXT)''',
        '''CREATE TABLE IF NOT EXISTS wichtel_rennen (id INTEGER PRIMARY KEY, name TEXT NOT NULL, laufzeit REAL)''',
        '''CREATE TABLE IF NOT EXISTS bäume (id INTEGER PRIMARY KEY, baumname TEXT NOT NULL, alter INTEGER, hain TEXT)''',
        '''CREATE TABLE IF NOT EXISTS schatztruhe (id INTEGER PRIMARY KEY, gegenstand TEXT NOT NULL, besitzer TEXT, wert INTEGER)''',
        '''CREATE TABLE IF NOT EXISTS waldgeister (id INTEGER PRIMARY KEY, name TEXT NOT NULL, alter INTEGER, rat TEXT)''',
        '''CREATE TABLE IF NOT EXISTS wasserfälle (id INTEGER PRIMARY KEY, name TEXT NOT NULL, höhe_in_metern REAL, gebiet TEXT)'''
    ]
    
    for table_sql in tables:
        cursor.execute(table_sql)
    
    # Clear existing data
    table_names = ['characters', 'orte', 'zutatenlager', 'flora', 'früchte', 'pfad_flora', 'pilze', 'kreaturen', 'ruinen_kammern', 'blumen', 'inventar', 'edelsteine', 'wächterstatuen', 'wichtel_rennen', 'bäume', 'schatztruhe', 'waldgeister', 'wasserfälle']
    
    for table in table_names:
        cursor.execute(f'DELETE FROM {table}')
    
    # Insert comprehensive game data
    data_sets = {
        'characters': [(1, 'Maja', 12, 'Schülerin', 'Fliederwald'), (2, 'Sophie', 12, 'Schülerin', 'Fliederwald'), (3, 'Wibilia Wackelzahn', 89, 'Hexe', 'Murmelwiese')],
        'orte': [(1, 'Murmelwiese', 'Stern', 'Eine bunte Wiese voller Blumen'), (2, 'Flüstergrotte', 'Höhle', 'Eine geheimnisvolle Höhle'), (3, 'Steinkreis', 'Kristall', 'Uralter Steinkreis mit Orakel-Kristall'), (4, 'Fliederwald', 'Baum', 'Verwunschener Wald voller Geheimnisse'), (5, 'Nebeltal', 'Nebel', 'Ein mystisches Tal im Nebel')],
        'zutatenlager': [(1, 'Mondstaub', 'Höhle', 'Flüstergrotte'), (2, 'Sternenmoos', 'Baum', 'Uralte Eiche'), (3, 'Kristallwasser', 'Quelle', 'Silberquelle'), (4, 'Flüstergras', 'Wiese', 'Mondwiese')],
        'flora': [(1, 'Sonnenkraut', 'Kraut', 'blau', 'Sonnenlichtung'), (2, 'Waldbeere', 'Beere', 'rot', 'Fliederwald'), (3, 'Mondblume', 'Blume', 'weiß', 'Mondwiese'), (4, 'Giftefeu', 'Kraut', 'grün', 'Dunkle Ecke'), (5, 'Sternenmoos', 'Kraut', 'silber', 'Kristallhöhle'), (6, 'Flüstergras', 'Kraut', 'grün', 'Windwiese')],
        'früchte': [(1, 'Walderdbeere', 'süß'), (2, 'Sauerkirsche', 'sauer'), (3, 'Bitterapfel', 'bitter'), (4, 'Honigbeere', 'süß')],
        'pfad_flora': [(1, 'Dornstrauch'), (2, 'Giftefeu'), (3, 'Heilwurz'), (4, 'Friedenslilie'), (5, 'Stechpalme')],
        'pilze': [(1, 'Leuchtpilz', 12, 'Dunkelgrotte'), (2, 'Zwergpilz', 8, 'Dunkelgrotte'), (3, 'Riesenpilz', 18, 'Waldlichtung'), (4, 'Glimmerpilz', 14, 'Dunkelgrotte')],
        'kreaturen': [(1, 'Federgeist', 150, 'Geist', 'Nordwald'), (2, 'Federfuchs', 5, 'Fuchs', 'Südwald'), (3, 'Waldhase', 3, 'Hase', 'Nordwald'), (4, 'Steinwolf', 8, 'Wolf', 'Gebirge')],
        'ruinen_kammern': [(1, 'Schatzkammer', None), (2, 'Wächterkammer', '2023-01-15'), (3, 'Bibliothek', None), (4, 'Thronsaal', '2023-02-10')],
        'blumen': [(1, 'Sonnenblume', 'gelb', 'Sonnenlichtung'), (2, 'Kornblume', 'blau', 'Sonnenlichtung'), (3, 'Mohnblume', 'rot', 'Sonnenlichtung'), (4, 'Gänseblümchen', 'weiß', 'Wiese')],
        'inventar': [(1, 'Feuerkristall', 'Kristall', 250), (2, 'Wasserkristall', 'Kristall', 200), (3, 'Zauberstab', 'Waffe', 150), (4, 'Heilkraut', 'Kraut', 50)],
        'edelsteine': [(1, 'Rubin', 15.5, 'Kristallmine', 1), (2, 'Saphir', 12.0, 'Kristallmine', 1), (3, 'Diamant', 8.2, 'Kristallmine', 0), (4, 'Smaragd', 18.7, 'Waldmine', 1)],
        'wächterstatuen': [(1, 'Steingolem Bröckel', '2023-01-15 10:30:00'), (2, 'Kristallwächter Funkl', None), (3, 'Eisenwächter Stark', '2023-02-20 14:45:00'), (4, 'Mondwächter Luna', None)],
        'wichtel_rennen': [(1, 'Flitzwichtel Schnell', 12.5), (2, 'Hüpfwichtel Spring', 15.2), (3, 'Rennwichtel Blitz', 10.8), (4, 'Wanderwichtel Gemach', 25.7), (5, 'Spurtwichtel Ruck', 11.3)],
        'bäume': [(1, 'Uralte Eiche', 800, 'Uralter Hain'), (2, 'Weisheitsbaum', 650, 'Uralter Hain'), (3, 'Schattenulme', 400, 'Dunkler Hain'), (4, 'Mondbirke', 200, 'Uralter Hain'), (5, 'Sonnenbuche', 300, 'Lichter Hain')],
        'schatztruhe': [(1, 'Goldmünze', 'Wibilia', 50), (2, 'Zauberkristall', 'Wibilia', 200), (3, 'Silberring', 'Wibilia', 75), (4, 'Magische Perle', 'Wibilia', 150), (5, 'Edelstein', 'Drache Smaug', 300)],
        'waldgeister': [(1, 'Weiser Eichbert', 1200, 'Rat der Weisen'), (2, 'Weise Birka', 950, 'Rat der Weisen'), (3, 'Weiser Tannius', 1100, 'Rat der Weisen'), (4, 'Junge Haseline', 200, 'Jugendrat'), (5, 'Uralter Wurzelbert', 1500, 'Rat der Weisen')],
        'wasserfälle': [(1, 'Donnerfall', 45.5, 'Riesengebirge'), (2, 'Silberkaskade', 28.2, 'Riesengebirge'), (3, 'Nebelfall', 35.8, 'Nebelberge'), (4, 'Regenbogenfall', 52.1, 'Riesengebirge'), (5, 'Flüsterfall', 15.3, 'Waldberge')]
    }
    
    # Insert all data
    for table_name, data in data_sets.items():
        placeholders = ', '.join(['?' for _ in data[0]])
        cursor.executemany(f'INSERT INTO {table_name} VALUES ({placeholders})', data)
    
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index_new.html')

@app.route('/game')
def game():
    return render_template('game_new.html')

@app.route('/api/execute_sql', methods=['POST'])
def execute_sql():
    try:
        query = request.json.get('query', '').strip()
        chapter = request.json.get('chapter', 1)
        
        if not query:
            return jsonify({'error': 'Keine SQL-Abfrage eingegeben!'})
        
        # Validate SQL command (erweitert für alle 40 Kapitel)
        allowed_commands = ['SELECT', 'select', 'INSERT', 'insert', 'UPDATE', 'update', 'DELETE', 'delete']
        if chapter <= 37:  # Nur SELECT für die ersten 37 Kapitel
            allowed_commands = ['SELECT', 'select']
        
        if not any(query.upper().startswith(cmd.upper()) for cmd in allowed_commands):
            return jsonify({'error': 'Diese SQL-Operation ist in diesem Kapitel nicht erlaubt!'})
        
        conn = sqlite3.connect('adventure.db')
        cursor = conn.cursor()
        
        if query.upper().startswith(('INSERT', 'UPDATE', 'DELETE')):
            cursor.execute(query)
            conn.commit()
            return jsonify({
                'success': True,
                'message': 'SQL-Operation erfolgreich ausgeführt! 🎉',
                'is_correct': True,
                'next_chapter': chapter + 1 if chapter < 40 else None
            })
        else:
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
            'message': 'Sehr gut! 🎉' if is_correct else 'Das ist ein Anfang, aber nicht ganz richtig... 💭'
        }
        
        if is_correct:
            response['next_chapter'] = chapter + 1 if chapter < 40 else None
        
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
        13: lambda q, r: 'ORDER BY' in q and 'ASC' in q,
        14: lambda q, r: 'ORDER BY' in q and 'DESC' in q,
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
        5: {'title': 'Entweder ... oder!', 'text': 'Ein Irrlicht versperrt den Weg. "Ich habe Hunger!", fiept es. "Bringt mir eine süße oder saure Frucht!"', 'image': 'Bild5.png', 'task': 'Orakel, zeige uns alle Früchte, die "süß" ODER "sauer" schmecken.'},
        6: {'title': 'Die Suche nach besonderen Beeren', 'text': 'Wibilia schickt sie los, um spezifische Kräuter zu finden.', 'image': 'Bild6.png', 'task': 'Orakel, zeige die Standorte von "Sonnenkraut", "Sternenmoos" und "Flüstergras".'},
        7: {'title': 'Was wir nicht brauchen', 'text': 'Ein Pfad ist überwuchert. Sie müssen giftige Pflanzen identifizieren.', 'image': 'Bild7.png', 'task': 'Orakel, zeige Pflanzen, die NICHT "Heilwurz" oder "Friedenslilie" sind.'},
        8: {'title': 'Die Pilze des Nebeltals', 'text': 'Im Nebeltal wachsen magische Pilze verschiedener Größen.', 'image': 'Bild8.png', 'task': 'Orakel, zeige Pilze mit Höhe ZWISCHEN 10 UND 15 Zentimetern.'},
        9: {'title': 'Das Flüstern im Wind', 'text': 'Ein Windgeist stellt ein Rätsel über ein Tier mit "Feder" im Namen.', 'image': 'Bild9.png', 'task': 'Orakel, finde Kreaturen, deren Name mit "Feder" beginnt.'},
        10: {'title': 'Die vergessenen Ruinen', 'text': 'In den Ruinen gibt es Kammern mit unentdeckten Geheimnissen.', 'image': 'Bild10.png', 'task': 'Orakel, zeige Kammern ohne Entdeckungsdatum.'},
        11: {'title': 'Die aktiven Wächter', 'text': 'Ein Schutzzauber wird von Wächterstatuen aufrechterhalten. Maja und Sophie müssen wissen, welche Wächter bereits aktiv sind.', 'image': 'Bild11.png', 'task': 'Orakel, liste alle Wächter, deren aktivierungs_zeitpunkt NICHT leer ist.'},
        12: {'title': 'Die Vielfalt der Blumen', 'text': 'Wibilia braucht für einen Regenbogen-Trank eine Blume von jeder Farbe auf der Sonnenlichtung.', 'image': 'Bild12.png', 'task': 'Orakel, zeige uns alle einzigartigen Farben der Blumen auf der "Sonnenlichtung".'},
        13: {'title': 'Die schnellsten Wichtel', 'text': 'Nach einem Wichtel-Rennen sollen Maja und Sophie die Rangliste erstellen, vom schnellsten zum langsamsten.', 'image': 'Bild13.png', 'task': 'Orakel, sortiere alle Teilnehmer aufsteigend nach ihrer laufzeit.'},
        14: {'title': 'Die ältesten Bäume', 'text': 'Ein Baumgeist möchte seine ältesten Brüder ehren. Die ältesten sollen zuerst gezeigt werden.', 'image': 'Bild14.png', 'task': 'Orakel, sortiere die Bäume im "Uralten Hain" absteigend nach ihrem Alter.'},
        15: {'title': 'Nur die Top 3', 'text': 'Der Baumgeist kann sich nur die drei ältesten merken!', 'image': 'Bild15.png', 'task': 'Orakel, zeige nur die Top 3 der ältesten Bäume aus dem "Alten Hain".'},
        16: {'title': 'Die Inventur der Zaubersteine', 'text': 'Wibilia muss nachzählen, wie viele Gegenstände noch in ihrer Truhe sind.', 'image': 'Bild16.png', 'task': 'Orakel, zähle alle Gegenstände in Wibilias schatztruhe.'},
        17: {'title': 'Die Zählung der leuchtenden Pilze', 'text': 'Sie müssen wissen, wie viele Pilze eine messbare Höhe haben.', 'image': 'Bild17.png', 'task': 'Orakel, zähle die Pilze in der "Dunkelgrotte", die eine höhe haben.'},
        18: {'title': 'Die magische Energie', 'text': 'Ein Portal benötigt 1000 Einheiten Energie. Sie müssen ihre Kristalle summieren.', 'image': 'Bild18.png', 'task': 'Orakel, summiere die energiepunkte aller Kristalle im Inventar.'},
        19: {'title': 'Das Durchschnittsalter der Waldgeister', 'text': 'Aus Höflichkeit möchten sie das Durchschnittsalter der Ratsmitglieder wissen.', 'image': 'Bild19.png', 'task': 'Orakel, berechne das Durchschnittsalter des "Rat der Weisen".'},
        20: {'title': 'Der höchste Wasserfall', 'text': 'Der Eingang zum Feenreich liegt hinter dem höchsten Wasserfall.', 'image': 'Bild20.png', 'task': 'Orakel, finde die maximale höhe_in_metern im "Riesengebirge".'},
        21: {'title': 'Der kleinste Edelstein', 'text': 'Ein Kobold hat den winzigsten Edelstein gestohlen. Sie müssen seine Größe herausfinden.', 'image': 'Bild21.png', 'task': 'Orakel, finde die kleinste größe_in_mm in der "Kristallmine".'},
        22: {'title': 'Die Kreaturen nach Gattung', 'text': 'Wibilia hat den Überblick verloren und will wissen, wie viele Tiere jeder Gattung sie hat.', 'image': 'Bild22.png', 'task': 'Orakel, zähle die Anzahl der Kreaturen für jede gattung.'},
        23: {'title': 'Die ertragreichen Regionen', 'text': 'Die Mondblume blüht nur in Gebieten mit mehr als 2 magischen Quellen.', 'image': 'Bild23.png', 'task': 'Orakel, zeige Regionen mit MEHR ALS 2 Wasserfällen.'},
        24: {'title': 'Wer isst was?', 'text': 'Die Tiere fressen das falsche Futter. Eine Futterliste muss erstellt werden.', 'image': 'Bild24.png', 'task': 'Orakel, verbinde kreaturen mit ihren Eigenschaften über gemeinsame IDs.'},
        25: {'title': 'Alle Gnome und ihre Werkzeuge', 'text': 'Der Gnom-Vorarbeiter braucht eine komplette Inventurliste aller Gnome.', 'image': 'Bild25.png', 'task': 'Orakel, zeige alle kreaturen und ihre möglichen Eigenschaften (auch ohne Zuordnung).'},
        26: {'title': 'Alle Tränke und ihre Brauer', 'text': 'Ein altes Rezeptbuch soll mit bekannten Hexenmeistern abgeglichen werden.', 'image': 'Bild26.png', 'task': 'Orakel, zeige alle Verbindungen zwischen Tabellen, auch einseitige.'},
        27: {'title': 'Das große Festmahl', 'text': 'Für ein Waldfest müssen alle Gäste und Speisen erfasst werden.', 'image': 'Bild27.png', 'task': 'Orakel, zeige alle möglichen Kombinationen von kreaturen und ihren Eigenschaften.'},
        28: {'title': 'Die chaotische Magie', 'text': 'Jede Zutat wurde mit jedem Zauberspruch kombiniert. Das Chaos muss verstanden werden.', 'image': 'Bild28.png', 'task': 'Orakel, zeige alle möglichen Kombinationen von kreaturen und blumen.'},
        29: {'title': 'Die Verbindung über den Namen', 'text': 'Tabellen mit gleichen Spalten müssen verbunden werden.', 'image': 'Bild29.png', 'task': 'Orakel, verbinde Tabellen über gemeinsame Spaltennamen.'},
        30: {'title': 'Die explizite Verbindung', 'text': 'Tabellen mit unterschiedlichen Spaltennamen müssen verbunden werden.', 'image': 'Bild30.png', 'task': 'Orakel, verbinde kreaturen mit blumen über explizite Spalten-Zuordnung.'},
        31: {'title': 'Die überdurchschnittlich alten Kreaturen', 'text': 'Sie brauchen Rat von Kreaturen, die älter als der Durchschnitt sind.', 'image': 'Bild31.png', 'task': 'Orakel, finde Kreaturen älter als das Durchschnittsalter aller Kreaturen.'},
        32: {'title': 'Eine temporäre Sicht', 'text': 'Eine komplexe Analyse erfordert eine temporäre Sicht der Nordwaldbewohner.', 'image': 'Bild32.png', 'task': 'Orakel, erstelle eine temporäre Sicht und zeige die häufigste Gattung.'},
        33: {'title': 'Logik im Ergebnis', 'text': 'Pflanzen müssen je nach Gefährlichkeit kategorisiert werden.', 'image': 'Bild33.png', 'task': 'Orakel, kategorisiere Kreaturen nach Alter: "Jung" (unter 100) oder "Alt".'},
        34: {'title': 'Alle magischen Dinge', 'text': 'Eine einzige Liste aller magischen Gegenstände muss erstellt werden.', 'image': 'Bild34.png', 'task': 'Orakel, kombiniere Namen aus kreaturen und edelsteinen in einer Liste.'},
        35: {'title': 'Die komplette Inventur', 'text': 'Alle Gegenstände aus beiden Truhen müssen gezählt werden, auch Duplikate.', 'image': 'Bild35.png', 'task': 'Orakel, liste alle Namen aus kreaturen und edelsteinen auf (mit Duplikaten).'},
        36: {'title': 'Was haben sie gemeinsam?', 'text': 'Gnom und Fee streiten sich - welche Dinge kennen beide?', 'image': 'Bild36.png', 'task': 'Orakel, finde gemeinsame Elemente zwischen zwei Listen.'},
        37: {'title': 'Was ist einzigartig?', 'text': 'Wibilia will wissen, welche Zaubersprüche nur Gilius kennt.', 'image': 'Bild37.png', 'task': 'Orakel, finde Elemente, die nur in einer Liste existieren.'},
        38: {'title': 'Die Geburt einer neuen Blume', 'text': 'Maja und Sophie haben eine "Sternenlilie" gezüchtet. Sie muss registriert werden.', 'image': 'Bild38.png', 'task': 'Orakel, füge eine neue Blume ein: "Sternenlilie", "silber", "Mondwiese".'},
        39: {'title': 'Die Heilung des verfluchten Golems', 'text': 'Der Golem "Steingolem Bröckel" wurde geheilt und sein Status muss aktualisiert werden.', 'image': 'Bild39.png', 'task': 'Orakel, ändere das Alter des "Federgeist" auf 200.'},
        40: {'title': 'Das Löschen des Leidens', 'text': 'Die letzte mächtige Tat: Der Fluch wird für immer entfernt und der Wald gereinigt!', 'image': 'Bild40.png', 'task': 'Orakel, lösche die Kreatur "Steinwolf" aus der Datenbank.'}
    }
    
    return jsonify(stories.get(chapter, {'error': 'Kapitel nicht gefunden'}))

@app.route('/api/hint/<int:chapter>')
def get_hint(chapter):
    """Oracle hints for each chapter"""
    hints = {
        1: "🔮 Das Orakel flüstert: 'Suche in der Tabelle orte nach dem Symbol Stern...'",
        2: "🔮 Das Orakel rät: 'Verwende SELECT * um alle Informationen zu sehen...'",
        3: "🔮 Das Orakel deutet: 'In zutatenlager findest du, wo Mondstaub liegt...'",
        4: "🔮 Das Orakel erklärt: 'Verwende AND um zwei Bedingungen zu verknüpfen...'",
        5: "🔮 Das Orakel wispert: 'OR ermöglicht mehrere Alternativen...'",
        6: "🔮 Das Orakel zeigt: 'IN prüft mehrere Werte gleichzeitig...'",
        7: "🔮 Das Orakel warnt: 'NOT IN schließt bestimmte Werte aus...'",
        8: "🔮 Das Orakel beschreibt: 'BETWEEN definiert einen Wertebereich...'",
        9: "🔮 Das Orakel flüstert: 'LIKE findet Muster mit % als Platzhalter...'",
        10: "🔮 Das Orakel offenbart: 'IS NULL findet leere Felder...'",
        11: "🔮 Das Orakel erwacht: 'IS NOT NULL findet gefüllte Felder...'",
        12: "🔮 Das Orakel lehrt: 'DISTINCT entfernt Duplikate...'",
        13: "🔮 Das Orakel ordnet: 'ORDER BY sortiert, ASC = aufsteigend...'",
        14: "🔮 Das Orakel dreht: 'ORDER BY mit DESC = absteigend...'",
        15: "🔮 Das Orakel begrenzt: 'LIMIT beschränkt die Anzahl der Ergebnisse...'",
        16: "🔮 Das Orakel zählt: 'COUNT(*) zählt alle Zeilen...'",
        17: "🔮 Das Orakel rechnet: 'COUNT(spalte) zählt nur gefüllte Werte...'",
        18: "🔮 Das Orakel summiert: 'SUM(spalte) addiert alle Werte...'",
        19: "🔮 Das Orakel mittelt: 'AVG(spalte) berechnet den Durchschnitt...'",
        20: "🔮 Das Orakel sucht: 'MAX(spalte) findet den größten Wert...'",
        21: "🔮 Das Orakel minimiert: 'MIN(spalte) findet den kleinsten Wert...'",
        22: "🔮 Das Orakel gruppiert: 'GROUP BY teilt Daten in Gruppen...'",
        23: "🔮 Das Orakel filtert: 'HAVING filtert Gruppen nach Bedingungen...'",
        24: "🔮 Das Orakel verbindet: 'JOIN verknüpft Tabellen...'",
        25: "🔮 Das Orakel erweitert: 'LEFT JOIN zeigt alle aus der linken Tabelle...'",
        26: "🔮 Das Orakel spiegelt: 'RIGHT JOIN zeigt alle aus der rechten Tabelle...'",
        27: "🔮 Das Orakel vereint: 'FULL JOIN zeigt alle aus beiden Tabellen...'",
        28: "🔮 Das Orakel kreuzt: 'CROSS JOIN kombiniert jeden mit jedem...'",
        29: "🔮 Das Orakel nutzt: 'USING verbindet über gleiche Spaltennamen...'",
        30: "🔮 Das Orakel verknüpft: 'JOIN ... ON definiert explizite Bedingungen...'",
        31: "🔮 Das Orakel vergleicht: 'WHERE spalte > (SELECT AVG(spalte) ...)...'",
        32: "🔮 Das Orakel definiert: 'WITH name AS (SELECT ...) SELECT ...'",
        33: "🔮 Das Orakel entscheidet: 'CASE WHEN bedingung THEN wert ELSE wert END'",
        34: "🔮 Das Orakel vereint: 'UNION kombiniert Ergebnisse ohne Duplikate...'",
        35: "🔮 Das Orakel sammelt: 'UNION ALL kombiniert alle Ergebnisse...'",
        36: "🔮 Das Orakel schneidet: 'INTERSECT findet gemeinsame Elemente...'",
        37: "🔮 Das Orakel unterscheidet: 'EXCEPT findet unterschiedliche Elemente...'",
        38: "🔮 Das Orakel erschafft: 'INSERT INTO tabelle (spalten) VALUES (werte)'",
        39: "🔮 Das Orakel verändert: 'UPDATE tabelle SET spalte = wert WHERE ...'",
        40: "🔮 Das Orakel löscht: 'DELETE FROM tabelle WHERE bedingung' - Vorsicht!"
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
    print("📚 Alle 40 Kapitel sind bereit zum Spielen!")
    print("✨ Von SELECT bis DELETE - Das komplette SQL-Abenteuer!")
    app.run(debug=True, host='0.0.0.0', port=5000)
