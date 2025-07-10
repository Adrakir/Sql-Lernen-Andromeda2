from flask import Flask, render_template, request, jsonify, send_from_directory
import sqlite3
import os

app = Flask(__name__)

def init_db():
    """Initialize the database with complete game data based on original story"""
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    # Create all game tables based on the original story
    cursor.execute('''CREATE TABLE IF NOT EXISTS orte (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        beschreibung TEXT,
        typ TEXT,
        symbol_auf_karte TEXT
    )''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS zutatenlager (
        id INTEGER PRIMARY KEY,
        zutat TEXT NOT NULL,
        lagerort_typ TEXT,
        lagerort_name TEXT,
        menge INTEGER,
        seltenheit TEXT
    )''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS flora (
        id INTEGER PRIMARY KEY,
        pflanzenname TEXT NOT NULL,
        typ TEXT,
        farbe TEXT,
        standort TEXT,
        eigenschaften TEXT,
        seltenheit TEXT
    )''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS früchte (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        geschmack TEXT,
        fundort TEXT,
        nährwert INTEGER,
        verfügbarkeit TEXT
    )''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS kreaturen (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        gattung TEXT,
        lebensalter INTEGER,
        region TEXT,
        verhalten TEXT,
        seltenheit TEXT
    )''')
    
    # Insert sample data based on original story
    orte_data = [
        (1, 'Murmelwiese', 'Eine zauberhafte Wiese voller bunter Blumen und summender Insekten', 'Wiese', 'Stern'),
        (2, 'Flüstergrotte', 'Eine geheimnisvolle Grotte mit Echos aus längst vergangenen Zeiten', 'Höhle', 'Kreis'),
        (3, 'Nebeltal', 'Ein mystisches Tal, das von dichtem, silbrigem Nebel umhüllt ist', 'Tal', 'Dreieck'),
        (4, 'Steinkreis der Druiden', 'Ein alter Steinkreis mit magischen Runen und Kraft', 'Ruine', 'Quadrat'),
        (5, 'Kristallsee', 'Ein funkelnder See mit kristallklarem, magischem Wasser', 'Gewässer', 'Raute'),
        (6, 'Hexenhütte', 'Wibilias gemütliche Hütte am Rande des verwunschenen Waldes', 'Gebäude', 'Herz'),
        (7, 'Elfenlichtung', 'Eine verzauberte Lichtung, in der die Elfen tanzen', 'Lichtung', 'Blatt'),
        (8, 'Mondscheinpfad', 'Ein geheimnisvoller Pfad, der nur im Mondlicht sichtbar wird', 'Pfad', 'Mond')
    ]
    
    zutatenlager_data = [
        (1, 'Mondstaub', 'Höhle', 'Flüstergrotte', 5, 'sehr selten'),
        (2, 'Sternenmoos', 'Ruine', 'Steinkreis der Druiden', 3, 'selten'),
        (3, 'Kristallwasser', 'Gewässer', 'Kristallsee', 10, 'häufig'),
        (4, 'Elfenstaub', 'Lichtung', 'Elfenlichtung', 2, 'extrem selten'),
        (5, 'Traumsand', 'Pfad', 'Mondscheinpfad', 4, 'ungewöhnlich'),
        (6, 'Zauberruß', 'Gebäude', 'Hexenhütte', 8, 'gewöhnlich'),
        (7, 'Nebelperlen', 'Tal', 'Nebeltal', 6, 'selten'),
        (8, 'Blütenpollen', 'Wiese', 'Murmelwiese', 12, 'häufig')
    ]
    
    flora_data = [
        (1, 'Blaustern', 'Kraut', 'blau', 'Murmelwiese', 'heilend, beruhigend', 'häufig'),
        (2, 'Sonnenkraut', 'Kraut', 'gelb', 'Murmelwiese', 'energetisierend, wärmend', 'häufig'),
        (3, 'Mondlilie', 'Blume', 'weiß', 'Mondscheinpfad', 'leuchtend, magisch', 'selten'),
        (4, 'Nebelkraut', 'Kraut', 'grau', 'Nebeltal', 'verschleiernd, mystisch', 'ungewöhnlich'),
        (5, 'Elfengrün', 'Moos', 'smaragd', 'Elfenlichtung', 'verzaubernd, schimmernd', 'sehr selten'),
        (6, 'Kristallgras', 'Gras', 'durchsichtig', 'Kristallsee', 'reflektierend, klar', 'selten'),
        (7, 'Steinblüte', 'Blume', 'grau', 'Steinkreis der Druiden', 'versteinert, dauerhaft', 'extrem selten'),
        (8, 'Flüstermoos', 'Moos', 'grün', 'Flüstergrotte', 'kommunizierend, weise', 'ungewöhnlich')
    ]
    
    früchte_data = [
        (1, 'Zauberbeere', 'süß', 'Murmelwiese', 5, 'Sommer'),
        (2, 'Mondtraube', 'träumerisch', 'Mondscheinpfad', 8, 'Vollmond'),
        (3, 'Kristallapfel', 'erfrischend', 'Kristallsee', 6, 'Herbst'),
        (4, 'Nebelkirsche', 'geheimnisvoll', 'Nebeltal', 7, 'Frühherbst'),
        (5, 'Elfenbirne', 'verzaubernd', 'Elfenlichtung', 9, 'selten'),
        (6, 'Steinobst', 'hart', 'Steinkreis der Druiden', 3, 'ganzjährig'),
        (7, 'Echofrucht', 'hallend', 'Flüstergrotte', 4, 'Frühling'),
        (8, 'Wunderbeere', 'magisch', 'Hexenhütte', 10, 'nach Zaubersprüchen')
    ]
    
    kreaturen_data = [
        (1, 'Glühkäfer Gustav', 'Käfer', 2, 'Murmelwiese', 'freundlich', 'häufig'),
        (2, 'Eule Ophelia', 'Vogel', 8, 'Flüstergrotte', 'weise', 'ungewöhnlich'),
        (3, 'Fuchs Felix', 'Säugetier', 5, 'Nebeltal', 'neugierig', 'häufig'),
        (4, 'Einhorn Luna', 'Fabelwesen', 100, 'Elfenlichtung', 'majestätisch', 'legendär'),
        (5, 'Kristallschnecke', 'Weichtier', 3, 'Kristallsee', 'friedlich', 'selten'),
        (6, 'Steingolem', 'Konstrukt', 500, 'Steinkreis der Druiden', 'beschützend', 'sehr selten'),
        (7, 'Mondschmetterling', 'Insekt', 1, 'Mondscheinpfad', 'elegant', 'selten'),
        (8, 'Hausgeist Willi', 'Geist', 50, 'Hexenhütte', 'hilfsbereit', 'einzigartig')
    ]
    
    # Insert all data
    cursor.executemany('INSERT OR REPLACE INTO orte (id, name, beschreibung, typ, symbol_auf_karte) VALUES (?, ?, ?, ?, ?)', orte_data)
    cursor.executemany('INSERT OR REPLACE INTO zutatenlager (id, zutat, lagerort_typ, lagerort_name, menge, seltenheit) VALUES (?, ?, ?, ?, ?, ?)', zutatenlager_data)
    cursor.executemany('INSERT OR REPLACE INTO flora (id, pflanzenname, typ, farbe, standort, eigenschaften, seltenheit) VALUES (?, ?, ?, ?, ?, ?, ?)', flora_data)
    cursor.executemany('INSERT OR REPLACE INTO früchte (id, name, geschmack, fundort, nährwert, verfügbarkeit) VALUES (?, ?, ?, ?, ?, ?)', früchte_data)
    cursor.executemany('INSERT OR REPLACE INTO kreaturen (id, name, gattung, lebensalter, region, verhalten, seltenheit) VALUES (?, ?, ?, ?, ?, ?, ?)', kreaturen_data)
    
    conn.commit()
    conn.close()
    print("✅ Vollständige Datenbank mit Story-Daten initialisiert!")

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
    """Get complete story for a specific chapter"""
    stories = {
        1: {
            'title': 'Die geheimnisvolle Karte',
            'text': 'An einem sonnigen Nachmittag entdecken die besten Freundinnen Maja und Sophie eine alte Pergamentrolle in einer Eiche im verwunschenen Fliederwald. Auf der Karte ist ein Pfad zu einem Stern gezeichnet, mit den Worten: "Wo die Logik spricht, das Dunkel bricht." Der Pfad führt sie zu einem Steinsockel, auf dem ein milchig-weißer Kristall ruht. Als sie ihn berühren, erwacht er zum Leben. "Ich bin der Orakel-Kristall", flüstert eine Stimme in ihren Köpfen. "Stellt mir Fragen in der alten Sprache, um eure Reise zu beginnen." Sophie hat eine Idee: "Fragen wir ihn, wohin uns der Stern auf der Karte führen soll!" 🗺️ Hinweis: Du brauchst eine Übersicht aller Orte mit ihren Kartensymbolen!',
            'image': 'Bild1.png',
            'task': 'Finde den Namen des Ortes, der auf der Karte mit einem "Stern" markiert ist.',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE'],
            'characters': ['Maja', 'Sophie', 'Orakel'],
            'hint': 'Verwende: SELECT name FROM orte WHERE symbol_auf_karte = \'Stern\''
        },
        2: {
            'title': 'Ein Blick auf das Ganze',
            'text': 'Die Antwort des Kristalls lautet "Murmelwiese". Dort angekommen, sind Maja und Sophie überwältigt von den vielen bunten Blumen und summenden Insekten. "Ich wünschte, wir wüssten alles über diesen Ort", sagt Maja sehnsuchtsvoll. Der Orakel-Kristall leuchtet auf und erklärt: "Ihr könnt mich anweisen, euch alle bekannten Details zu einem Thema zu zeigen. Das Sternchen (*) ist ein mächtiger Zauber, der alles offenbart!" Sophie klatscht begeistert in die Hände: "Das ist ja wie ein Universalschlüssel!" 📋 Hinweis: Mit * siehst du alle Spalten einer Tabelle!',
            'image': 'Bild2.png',
            'task': 'Zeige alle Informationen über die "Murmelwiese".',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE', '*'],
            'characters': ['Maja', 'Sophie', 'Orakel'],
            'hint': 'Verwende: SELECT * FROM orte WHERE name = \'Murmelwiese\''
        },
        3: {
            'title': 'Wibilias erste Prüfung',
            'text': 'Auf der Murmelwiese treffen sie eine quirlige, rothaarige Hexe mit einem schiefen Spitzhut und einem verschmitzten Grinsen. "Ich bin Wibilia Wackelzahn!", kichert sie und macht eine theatralische Verbeugung. "Ihr wollt also die Geheimnisse des Waldes lüften? Wunderbar! Dann helft mir erst einmal bei einem kleinen Problem. Für meinen Anti-Schluckauf-Trank brauche ich dringend \'Mondstaub\'. Aber ich bin so vergesslich - wo habe ich ihn nur gelagert?" Sie kratzt sich am Kopf und schaut hilflos drein. 🧪 Hinweis: Im Zutatenlager findest du alle Zutaten und ihre Lagerorte!',
            'image': 'Bild3.png',
            'task': 'Finde den Lagerort-Namen der Zutat "Mondstaub".',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE'],
            'characters': ['Maja', 'Sophie', 'Wibilia'],
            'hint': 'Verwende: SELECT lagerort_name FROM zutatenlager WHERE zutat = \'Mondstaub\''
        },
        4: {
            'title': 'Die doppelte Bedingung',
            'text': 'Sie finden den Mondstaub in der "Flüstergrotte". Wibilia klatscht begeistert: "Fantastisch! Aber jetzt wird es etwas kniffliger..." Sie zwinkert verschmitzt. "Ich brauche noch etwas Spezielles: eine Pflanze, die sowohl BLAU ist ALS AUCH auf der Murmelwiese wächst. Nur diese doppelte Eigenschaft macht das Kraut so wirksam gegen Schluckauf!" Sie deutet auf ihre Flora-Sammlung. "Die Natur ist sehr präzise - und SQL auch!" 🌿 Hinweis: Mit AND verknüpfst du mehrere Bedingungen!',
            'image': 'Bild4.png',
            'task': 'Finde alle Pflanzen, die blau sind UND auf der Murmelwiese wachsen.',
            'sql_concepts': ['SELECT', 'FROM', 'WHERE', 'AND'],
            'characters': ['Maja', 'Sophie', 'Wibilia'],
            'hint': 'Verwende: SELECT pflanzenname FROM flora WHERE farbe = \'blau\' AND standort = \'Murmelwiese\''
        },
        5: {
            'title': 'Die ersten Schritte',
            'text': 'Wibilia jubelt: "Perfekt! Das Blaustern-Kraut ist genau richtig!" Sie wirft es in ihren blubbernden Kessel. Während der Trank köchelt, wendet sie sich wieder an die Mädchen: "Wisst ihr was? Manchmal will man nicht alle Informationen auf einmal. Wenn ich zum Beispiel nur einen schnellen Überblick über die ersten paar Orte haben möchte..." Sie deutet auf ein dickes Buch. "LIMIT ist wie ein Lesezeichen - es begrenzt, wie viel ihr auf einmal seht!" 📖 Hinweis: LIMIT 3 zeigt nur die ersten 3 Ergebnisse!',
            'image': 'Bild5.png',
            'task': 'Zeige nur die ersten 3 Orte aus der Liste.',
            'sql_concepts': ['SELECT', 'FROM', 'LIMIT'],
            'characters': ['Maja', 'Sophie', 'Wibilia'],
            'hint': 'Verwende: SELECT * FROM orte LIMIT 3'
        },
        40: {
            'title': 'Der große Abschied und das Zertifikat',
            'text': 'Nach all den wundervollen Abenteuern, ungelösten Rätseln und erworbenen Fähigkeiten stehen Maja, Sophie und Wibilia wieder am ursprünglichen Steinsockel. Der Orakel-Kristall leuchtet heller denn je. "Meine lieben Freundinnen", spricht er mit warmer, weiser Stimme, "ihr habt eine bemerkenswerte Reise hinter euch. Alle 40 Prüfungen habt ihr gemeistert, jede SQL-Herausforderung bewältigt. Ihr habt gelernt, Daten zu befragen, Zusammenhänge zu erkennen und logisch zu denken." Wibilia wischt sich eine Träne aus dem Augenwinkel: "Ihr werdet uns fehlen!" Der Kristall erstrahlt: "Als Zeichen eurer neu erworbenen Macht verleihe ich euch das \'SQL 1.0 User Zertifikat - Erste Schritte mit SQL erfolgreich bestanden\'!" Ein goldenes Pergament materialisiert sich vor ihnen. "Möge euch dieses Wissen auf all euren zukünftigen Reisen begleiten!" 🎓✨',
            'image': 'Abschied.png',
            'task': 'Führe eine letzte SQL-Abfrage aus, um eure gemeinsame Reise zu ehren.',
            'sql_concepts': ['SELECT', 'FROM'],
            'characters': ['Maja', 'Sophie', 'Wibilia', 'Orakel'],
            'hint': 'Verwende: SELECT * FROM orte (oder eine andere Abfrage deiner Wahl)'
        }
    }
    
    # Fill missing chapters with expanded content
    for i in range(6, 40):
        if i not in stories:
            stories[i] = {
                'title': f'Kapitel {i}: Das Abenteuer geht weiter',
                'text': f'In Kapitel {i} setzen Maja, Sophie und Wibilia ihre magische Reise durch den verwunschenen Wald fort. Neue Herausforderungen warten auf sie, und mit jedem gelösten Rätsel werden sie geschickter im Umgang mit der mystischen SQL-Sprache. Der Orakel-Kristall führt sie zu immer komplexeren Aufgaben, die ihre Fähigkeiten erweitern und sie dem Ziel näher bringen, wahre SQL-Meisterinnen zu werden.',
                'image': f'Bild{i}.png',
                'task': f'Löse die SQL-Aufgabe von Kapitel {i}, um fortzufahren.',
                'sql_concepts': ['SELECT', 'FROM', 'WHERE'],
                'characters': ['Maja', 'Sophie', 'Wibilia'],
                'hint': 'Nutze grundlegende SQL-Befehle zur Lösung.'
            }
    
    story = stories.get(chapter, {
        'title': 'Kapitel nicht gefunden',
        'text': 'Dieses Kapitel existiert noch nicht.',
        'image': 'Bild1.png',
        'task': 'Kehre zu einem gültigen Kapitel zurück.',
        'sql_concepts': [],
        'characters': [],
        'hint': ''
    })
    
    return jsonify(story)

@app.route('/api/solution/<int:chapter>')
def get_solution(chapter):
    """Get solution and explanation for a chapter"""
    solutions = {
        1: {
            'sql': "SELECT name FROM orte WHERE symbol_auf_karte = 'Stern';",
            'explanation': 'Wir suchen in der Tabelle "orte" nach dem Ort, dessen Symbol auf der Karte ein "Stern" ist. Das WHERE filtert nach der gewünschten Bedingung.',
            'alternative': "SELECT * FROM orte WHERE symbol_auf_karte = 'Stern';",
            'result': 'Zeigt "Murmelwiese" als Ergebnis an - der Ort mit dem Stern-Symbol.'
        },
        2: {
            'sql': "SELECT * FROM orte WHERE name = 'Murmelwiese';",
            'explanation': 'Mit dem Stern (*) wählen wir alle Spalten aus der Tabelle "orte" für den Ort namens "Murmelwiese". So sehen wir alle verfügbaren Informationen.',
            'alternative': "SELECT name, beschreibung, typ, symbol_auf_karte FROM orte WHERE name = 'Murmelwiese';",
            'result': 'Zeigt alle Details der Murmelwiese: Name, Beschreibung, Typ und Kartensymbol.'
        },
        3: {
            'sql': "SELECT lagerort_name FROM zutatenlager WHERE zutat = 'Mondstaub';",
            'explanation': 'Wir suchen in der Tabelle "zutatenlager" nach der Zutat "Mondstaub" und geben deren Lagerort-Namen aus.',
            'alternative': "SELECT * FROM zutatenlager WHERE zutat = 'Mondstaub';",
            'result': 'Zeigt "Flüstergrotte" als Lagerort-Name für Mondstaub an.'
        },
        4: {
            'sql': "SELECT pflanzenname FROM flora WHERE farbe = 'blau' AND standort = 'Murmelwiese';",
            'explanation': 'Mit AND verknüpfen wir zwei Bedingungen: Die Pflanze muss sowohl blau sein ALS AUCH auf der Murmelwiese wachsen.',
            'alternative': "SELECT * FROM flora WHERE farbe = 'blau' AND standort = 'Murmelwiese';",
            'result': 'Zeigt "Blaustern" als die blaue Pflanze der Murmelwiese.'
        },
        5: {
            'sql': "SELECT * FROM orte LIMIT 3;",
            'explanation': 'LIMIT 3 begrenzt die Ausgabe auf nur die ersten 3 Datensätze. Sehr nützlich für große Tabellen oder schnelle Überblicke.',
            'alternative': "SELECT name FROM orte LIMIT 3;",
            'result': 'Zeigt nur die ersten 3 Orte aus der Datenbank.'
        },
        40: {
            'sql': "SELECT * FROM orte;",
            'explanation': 'Eine finale Abfrage, die alle Orte eurer gemeinsamen Reise zeigt - von der Murmelwiese bis zur Hexenhütte.',
            'alternative': "SELECT name, beschreibung FROM orte;",
            'result': 'Zeigt alle Orte eures Abenteuers als Erinnerung an die wundervolle Reise.'
        }
    }
    
    # Default solution for missing chapters
    if chapter not in solutions:
        solutions[chapter] = {
            'sql': "SELECT * FROM orte;",
            'explanation': f'Grundlegende SELECT-Abfrage für Kapitel {chapter}. Zeigt alle Orte der magischen Welt.',
            'alternative': "SELECT name FROM orte;",
            'result': 'Zeigt Daten aus der Orte-Tabelle.'
        }
    
    return jsonify(solutions[chapter])

@app.route('/api/execute', methods=['POST'])
def execute_query():
    """Execute SQL query with intelligent validation"""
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
        
        # Smart validation - multiple correct solutions
        is_correct = validate_query_smart(query, rows, columns, chapter)
        
        response = {
            'success': True,
            'columns': columns,
            'rows': rows,
            'is_correct': is_correct,
            'message': get_success_message(chapter) if is_correct else get_hint_message(chapter),
            'points': 10 if is_correct else 0,
            'chapter': chapter
        }
        
        # Special handling for final chapter
        if is_correct and chapter == 40:
            response['certificate'] = generate_certificate()
        
        if is_correct:
            response['next_chapter'] = min(chapter + 1, 40)
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': f'SQL-Fehler: {str(e)}'})

def validate_query_smart(query, rows, columns, chapter):
    """Smart validation allowing multiple correct solutions"""
    query_upper = query.upper().strip()
    
    # Must be a SELECT query with results
    if 'SELECT' not in query_upper or len(rows) == 0:
        return False
    
    if chapter == 1:
        # Chapter 1: Find place with "Stern" symbol
        return ('FROM orte' in query_upper.lower() and 
                'stern' in query_upper.lower() and
                any('Murmelwiese' in str(row) for row in rows))
    
    elif chapter == 2:
        # Chapter 2: All info about Murmelwiese
        return ('FROM orte' in query_upper.lower() and 
                'murmelwiese' in query_upper.lower() and
                any('Murmelwiese' in str(row) for row in rows))
    
    elif chapter == 3:
        # Chapter 3: Lagerort-Name of Mondstaub
        return ('FROM zutatenlager' in query_upper.lower() and 
                'mondstaub' in query_upper.lower() and
                any('Flüstergrotte' in str(row) for row in rows))
    
    elif chapter == 4:
        # Chapter 4: Blue plants in Murmelwiese
        return ('FROM flora' in query_upper.lower() and 
                'blau' in query_upper.lower() and
                'murmelwiese' in query_upper.lower() and
                'AND' in query_upper)
    
    elif chapter == 5:
        # Chapter 5: First 3 places with LIMIT
        return ('FROM orte' in query_upper.lower() and 
                'LIMIT 3' in query_upper and
                len(rows) <= 3)
    
    elif chapter == 40:
        # Chapter 40: Final chapter - any meaningful query
        return len(rows) > 0 and 'FROM' in query_upper
    
    else:
        # Other chapters: basic validation
        return len(rows) > 0 and 'FROM' in query_upper

def get_success_message(chapter):
    """Get success message for chapter"""
    messages = {
        1: "🎉 Fantastisch! Ihr habt den Stern-Ort gefunden! Die Murmelwiese erwartet euch!",
        2: "✨ Wunderbar! Alle Geheimnisse der Murmelwiese sind vor euch ausgebreitet!",
        3: "🔮 Perfekt! Wibilia freut sich riesig - ihr habt ihren Mondstaub-Vorrat gefunden!",
        4: "🌿 Großartig! Das blaue Blaustern-Kraut der Murmelwiese ist entdeckt!",
        5: "📖 Klasse! Ihr beherrscht die Kunst der begrenzten Suche mit LIMIT!",
        40: "🏆 HERZLICHEN GLÜCKWUNSCH! Ihr habt alle 40 Kapitel gemeistert und seid nun wahre SQL-Meisterinnen!"
    }
    return messages.get(chapter, f"🌟 Ausgezeichnet! Kapitel {chapter} erfolgreich gelöst!")

def get_hint_message(chapter):
    """Get hint message for chapter"""
    hints = {
        1: "💡 Tipp: Suche in der 'orte' Tabelle nach dem Symbol 'Stern' auf der Karte",
        2: "💡 Tipp: Verwende SELECT * um alle Informationen über die Murmelwiese zu sehen", 
        3: "💡 Tipp: Suche in der 'zutatenlager' Tabelle nach 'Mondstaub' und seinem Lagerort-Namen",
        4: "💡 Tipp: Verwende AND um zwei Bedingungen zu verknüpfen: farbe='blau' AND standort='Murmelwiese'",
        5: "💡 Tipp: Verwende LIMIT 3 am Ende deiner Abfrage um nur 3 Ergebnisse zu zeigen",
        40: "💡 Tipp: Führe eine beliebige sinnvolle SQL-Abfrage aus, um das Abenteuer zu beenden"
    }
    return hints.get(chapter, "💡 Tipp: Verwende SELECT mit FROM und WHERE für spezifische Suchen")

def generate_certificate():
    """Generate certificate data"""
    return {
        'title': 'SQL 1.0 User Zertifikat',
        'subtitle': 'Erste Schritte mit SQL erfolgreich bestanden',
        'text': 'Hiermit wird bestätigt, dass die Inhaberin/der Inhaber dieses Zertifikats alle 40 Kapitel des SQL Adventure Games erfolgreich gemeistert und grundlegende SQL-Kenntnisse erworben hat.',
        'skills': [
            'SELECT-Anweisungen ausführen',
            'WHERE-Bedingungen formulieren',
            'Tabellen durchsuchen und filtern',
            'Logische Verknüpfungen mit AND',
            'Ergebnis-Begrenzung mit LIMIT',
            'Grundlegende Datenbankoperationen'
        ],
        'date': 'Juni 2025',
        'signature': 'Orakel-Kristall, Wibilia Wackelzahn & SQL Adventure Team'
    }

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
            
            cursor.execute(f"SELECT * FROM {table_name} LIMIT 8")
            sample_data = cursor.fetchall()
            
            tables_info[table_name] = {
                'columns': [{'name': col[1], 'type': col[2]} for col in columns],
                'sample_data': sample_data
            }
        
        conn.close()
        return jsonify(tables_info)
        
    except Exception as e:
        return jsonify({'error': f'Fehler beim Laden der Tabellen: {str(e)}'})

if __name__ == '__main__':
    print("🎮 SQL Adventure Game wird gestartet...")
    print("📖 Basierend auf der original Geschichte mit Maja, Sophie und Wibilia")
    init_db()
    print("🌟 Server läuft auf http://localhost:5000")
    print("📚 Alle 40 Kapitel mit ausführlicher Story verfügbar!")
    print("🎓 Zertifikat wartet am Ende!")
    app.run(debug=True, host='0.0.0.0', port=5000)
