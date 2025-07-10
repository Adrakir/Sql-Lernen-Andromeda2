from flask import Flask, render_template, request, jsonify, send_from_directory
import sqlite3
import os

app = Flask(__name__)

def init_db():
    """Erweiterte Datenbank-Initialisierung basierend auf der Story"""
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    # Orte Tabelle
    cursor.execute('''CREATE TABLE IF NOT EXISTS orte (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        beschreibung TEXT,
        typ TEXT,
        marker TEXT
    )''')
    
    # Zutaten Tabelle
    cursor.execute('''CREATE TABLE IF NOT EXISTS zutaten (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        typ TEXT,
        farbe TEXT,
        geschmack TEXT,
        lagerort TEXT,
        seltenheit TEXT
    )''')
    
    # Pflanzen Tabelle
    cursor.execute('''CREATE TABLE IF NOT EXISTS pflanzen (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        typ TEXT,
        farbe TEXT,
        standort TEXT,
        eigenschaften TEXT
    )''')
    
    # Früchte Tabelle
    cursor.execute('''CREATE TABLE IF NOT EXISTS früchte (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        geschmack TEXT,
        fundort TEXT,
        nährwert INTEGER
    )''')
    
    # Testdaten einfügen (mit typ Spalte für orte)
    orte_data = [
        (1, 'Murmelwiese', 'Eine zauberhafte Wiese voller bunter Blumen', 'Wiese', 'Stern'),
        (2, 'Flüstergrotte', 'Eine geheimnisvolle Grotte mit Echos', 'Höhle', 'Kreis'),
        (3, 'Nebeltal', 'Ein mystisches Tal voller Nebel', 'Tal', 'Dreieck'),
        (4, 'Steinkreis', 'Ein alter Steinkreis der Druiden', 'Ruine', 'Quadrat')
    ]
    
    zutaten_data = [
        (1, 'Mondstaub', 'Pulver', 'silber', 'neutral', 'Flüstergrotte', 'sehr selten'),
        (2, 'Sternenmoos', 'Moos', 'gold', 'bitter', 'Steinkreis', 'selten'),
        (3, 'Kristallwasser', 'Flüssigkeit', 'klar', 'erfrischend', 'Nebeltal', 'häufig')
    ]
    
    pflanzen_data = [
        (1, 'Blaustern', 'Kraut', 'blau', 'Murmelwiese', 'heilend'),
        (2, 'Sonnenkraut', 'Kraut', 'gelb', 'Murmelwiese', 'energetisierend'),
        (3, 'Sternenmoos', 'Moos', 'silber', 'Steinkreis', 'magisch'),
        (4, 'Flüstergras', 'Gras', 'grün', 'Flüstergrotte', 'kommunikativ'),
        (5, 'Federlilie', 'Blume', 'weiß', 'Nebeltal', 'schwebend')
    ]
    
    früchte_data = [
        (1, 'Walderdbeere', 'süß', 'Murmelwiese', 5),
        (2, 'Sauerkirsche', 'sauer', 'Nebeltal', 3),
        (3, 'Bitterapfel', 'bitter', 'Steinkreis', 4),
        (4, 'Honigbeere', 'süß', 'Flüstergrotte', 6)
    ]
    
    # Daten einfügen (mit typ für orte)
    cursor.executemany('INSERT OR REPLACE INTO orte (id, name, beschreibung, typ, marker) VALUES (?, ?, ?, ?, ?)', orte_data)
    cursor.executemany('INSERT OR REPLACE INTO zutaten (id, name, typ, farbe, geschmack, lagerort, seltenheit) VALUES (?, ?, ?, ?, ?, ?, ?)', zutaten_data)
    cursor.executemany('INSERT OR REPLACE INTO pflanzen (id, name, typ, farbe, standort, eigenschaften) VALUES (?, ?, ?, ?, ?, ?)', pflanzen_data)
    cursor.executemany('INSERT OR REPLACE INTO früchte (id, name, geschmack, fundort, nährwert) VALUES (?, ?, ?, ?, ?)', früchte_data)
    
    conn.commit()
    conn.close()
    print("Erweiterte Datenbank mit Story-Daten initialisiert!")

@app.route('/')
def index():
    print("Index-Route aufgerufen")
    return render_template('index_simple.html')

@app.route('/game')
def game():
    print("Game-Route aufgerufen")
    return render_template('game_simple.html')

@app.route('/bilder/<filename>')
def serve_image(filename):
    """Bilder aus dem Bilder-Ordner bereitstellen"""
    return send_from_directory('Bilder', filename)

@app.route('/api/story/<int:chapter>')
def get_story(chapter):
    """Story für ein bestimmtes Kapitel"""
    stories = {
        1: {
            'title': 'Die geheimnisvolle Karte',
            'text': 'An einem sonnigen Nachmittag entdecken die besten Freundinnen Maja und Sophie eine alte Pergamentrolle in einer Eiche im verwunschenen Fliederwald. Auf der Karte ist ein Pfad zu einem Stern gezeichnet, mit den Worten: "Wo die Logik spricht, das Dunkel bricht." Der Pfad führt sie zu einem Steinsockel, auf dem ein milchig-weißer Kristall ruht. Als sie ihn berühren, erwacht er zum Leben. "Ich bin der Orakel-Kristall", flüstert eine Stimme in ihren Köpfen. "Stellt mir Fragen in der alten Sprache, um eure Reise zu beginnen." Sophie hat eine Idee: "Fragen wir ihn, wohin uns der Stern auf der Karte führen soll!" **HINWEIS: Du brauchst eine Karte der Region mit allen Orten und ihren Markierungen.**',
            'image': 'Bild1.png',
            'task': 'Orakel, zeige uns den Namen des Ortes, der auf der Karte mit einem "Stern" markiert ist.',
            'missing_images': ['Eine alte Pergamentkarte mit mystischen Symbolen und einem deutlich markierten Stern', 'Ein leuchtender Orakel-Kristall auf einem Steinsockel', 'Maja und Sophie beim Berühren des Kristalls']
        },
        2: {
            'title': 'Ein Blick auf das Ganze',
            'text': 'Die Antwort des Kristalls lautet "Murmelwiese". Dort angekommen, sind Maja und Sophie überwältigt von den vielen bunten Blumen und summenden Insekten. "Ich wünschte, wir wüssten alles über diesen Ort", sagt Maja. Der Orakel-Kristall leuchtet auf und erklärt: "Ihr könnt mich anweisen, euch alle bekannten Details zu einem Thema zu zeigen." **HINWEIS: Du brauchst eine detaillierte Übersicht der Murmelwiese mit allen ihren Eigenschaften.**',
            'image': 'Bild2.png',
            'task': 'Orakel, zeige uns alle Informationen, die du über die "Murmelwiese" hast.',
            'missing_images': ['Eine wunderschöne Murmelwiese voller bunter Blumen', 'Maja und Sophie staunend auf der Wiese', 'Eine Detailkarte der Murmelwiese mit Beschreibungen']
        },
        3: {
            'title': 'Wibilias erste Prüfung',
            'text': 'Auf der Murmelwiese treffen sie eine quirlige, rothaarige Hexe. "Ich bin Wibilia Wackelzahn!", kichert sie. "Ihr wollt die Geheimnisse des Waldes lüften? Dann helft mir! Für meinen Trank brauche ich dringend \'Mondstaub\'. Findet heraus, in welcher Höhle ich ihn gelagert habe!" **HINWEIS: Du brauchst ein Inventar aller Zutaten mit ihren Lagerorten.**',
            'image': 'Bild3.png',
            'task': 'Orakel, finde den Lagerort der Zutat "Mondstaub".',
            'missing_images': ['Wibilia Wackelzahn mit wilden roten Haaren und Hexenhut', 'Ein Zutaten-Inventar mit mystischen Symbolen', 'Verschiedene Höhlen mit Lagersymbolen']
        },
        4: {
            'title': 'Die doppelte Bedingung',
            'text': 'Sie finden den Mondstaub in der "Flüstergrotte". Wibilia ist beeindruckt. "Nicht schlecht! Aber jetzt wird es kniffliger. Ich brauche noch etwas: ein Kraut, das blau ist UND in der Murmelwiese wächst. Nur das blaue Sonnenkraut hilft gegen Schluckauf!" **HINWEIS: Du brauchst eine Pflanzenkarte mit Farben und Standorten.**',
            'image': 'Bild4.png',
            'task': 'Orakel, finde alle blauen Pflanzen, die in der "Murmelwiese" wachsen.',
            'missing_images': ['Eine botanische Karte der Murmelwiese', 'Blaue Pflanzen in der Murmelwiese', 'Wibilia beim Brauen mit dem blauen Kraut']
        },        5: {
            'title': 'Die ersten Schritte',
            'text': 'Wibilia jubelt: "Perfekt! Das Blaustern-Kraut ist genau richtig!" Sie beginnt zu brauen. Während sie wartet, wendet sie sich an die Mädchen: "Wisst ihr was? Es gibt so viele Orte hier im Wald. Manchmal will ich nur die ersten paar sehen, um einen Überblick zu bekommen." **HINWEIS: Du lernst, wie man nur eine bestimmte Anzahl von Ergebnissen anzeigt.**',
            'image': 'Bild5.png',
            'task': 'Orakel, zeige uns nur die ersten 3 Orte aus deiner Liste.',
            'missing_images': ['Wibilia beim Brauen mit dampfendem Kessel', 'Eine kurze Liste der ersten Orte', 'Magische Dampfschwaden mit Symbolen der ersten Orte']
        },        6: {
            'title': 'Entweder ... oder!',
            'text': 'Ein Irrlicht versperrt den Weg. "Ich habe Hunger!", fiept es. "Bringt mir eine Frucht vom Waldboden. Es ist mir egal, ob sie \'süß\' oder \'sauer\' schmeckt, Hauptsache, sie ist lecker!"',
            'image': 'Bild6.png',
            'task': 'Orakel, zeige uns die Namen aller Früchte, deren Geschmack "süß" ODER "sauer" ist.'
        },
        7: {
            'title': 'Die Suche nach besonderen Beeren',
            'text': 'Wibilia schickt sie los, um eine Liste spezifischer, seltener Kräuter für einen Wachstumstrank zu finden. "Ich brauche ganz bestimmte Kräuter", erklärt sie und zeigt ihnen eine Liste.',
            'image': 'Bild7.png',
            'task': 'Orakel, zeige uns die Standorte der Kräuter "Sonnenkraut", "Sternenmoos" und "Flüstergras".'
        },
        8: {
            'title': 'Was wir nicht brauchen',
            'text': 'Ein Pfad ist von giftigen und harmlosen Pflanzen überwuchert. Sie müssen die giftigen identifizieren, indem sie alle Pflanzen anzeigen, die NICHT zu den bekannten harmlosen Arten gehören.',
            'image': 'Bild8.png',
            'task': 'Orakel, liste alle Pflanzen auf diesem Pfad, deren Namen NICHT "Heilwurz" oder "Friedenslilie" sind.'
        },
        9: {
            'title': 'Die Pilze des Nebeltals',
            'text': 'Im Nebeltal wachsen magische Pilze, aber nur die mittelhohen haben die richtige Wirkung. Maja kniet mit einem kleinen Lineal nieder, um einen Pilz sorgfältig zu messen.',
            'image': 'Bild9.png',
            'task': 'Orakel, zeige uns alle Pilze, deren Höhe ZWISCHEN 10 AND 15 Zentimetern liegt.'
        },
        10: {
            'title': 'Das Flüstern im Wind',
            'text': 'Ein Rätsel eines Windgeistes besagt: "Mein bester Freund ist ein Tier, dessen Name mit \'Feder\' beginnt." Versteckt hinter einem Busch beobachten Maja und Sophie voller Ehrfurcht eine wunderschöne und seltene Kreatur.',
            'image': 'Bild10.png',
            'task': 'Orakel, finde alle Kreaturen, deren Name mit "Feder" beginnt.'
        },
        11: {
            'title': 'Die vergessenen Ruinen',
            'text': 'Sie erkunden eine Ruine und wollen wissen, welche Kammern noch unentdeckte Geheimnisse bergen. Nur in den noch unerforschten Kammern könnten Schätze warten.',
            'image': 'Bild11.png',
            'task': 'Orakel, zeige uns alle Kammern der Ruine, deren Spalte geheimnis_entdeckt_am leer ist.'
        }
    }
    
    story = stories.get(chapter, {
        'title': 'Unbekanntes Kapitel',
        'text': 'Dieses Kapitel existiert noch nicht. Maja und Sophie sind gespannt auf weitere Abenteuer!',
        'image': 'Bild1.png',
        'task': 'Keine Aufgabe verfügbar.'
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
        },        3: {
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
        },
        6: {
            'sql': 'SELECT name FROM früchte WHERE geschmack = \'süß\' OR geschmack = \'sauer\';',
            'explanation': 'SELECT name - Wir wollen nur die Namen\nFROM früchte - Aus der Tabelle "früchte"\nWHERE geschmack = \'süß\' OR geschmack = \'sauer\' - Wo der Geschmack süß ODER sauer ist',
            'alternative': 'SELECT * FROM früchte WHERE geschmack IN (\'süß\', \'sauer\');',
            'result': 'Das zeigt alle süßen oder sauren Früchte an.'
        },
        7: {
            'sql': 'SELECT standort FROM pflanzen WHERE name IN (\'Sonnenkraut\', \'Sternenmoos\', \'Flüstergras\');',
            'explanation': 'SELECT standort - Wir wollen nur die Standorte\nFROM pflanzen - Aus der Tabelle "pflanzen"\nWHERE name IN (...) - Wo der Name in der Liste der gesuchten Kräuter steht',
            'alternative': 'SELECT name, standort FROM pflanzen WHERE name IN (\'Sonnenkraut\', \'Sternenmoos\', \'Flüstergras\');',
            'result': 'Das zeigt die Standorte der gesuchten Kräuter an.'
        },
        8: {
            'sql': 'SELECT name FROM pflanzen WHERE name NOT IN (\'Heilwurz\', \'Friedenslilie\');',
            'explanation': 'SELECT name - Wir wollen nur die Namen\nFROM pflanzen - Aus der Tabelle "pflanzen"\nWHERE name NOT IN (...) - Wo der Name NICHT in der Liste der harmlosen Pflanzen steht',
            'alternative': 'SELECT * FROM pflanzen WHERE name != \'Heilwurz\' AND name != \'Friedenslilie\';',
            'result': 'Das zeigt alle Pflanzen außer den harmlosen an.'
        },
        9: {
            'sql': 'SELECT name FROM pilze WHERE höhe BETWEEN 10 AND 15;',
            'explanation': 'SELECT name - Wir wollen nur die Namen\nFROM pilze - Aus der Tabelle "pilze"\nWHERE höhe BETWEEN 10 AND 15 - Wo die Höhe zwischen 10 und 15 liegt',
            'alternative': 'SELECT * FROM pilze WHERE höhe >= 10 AND höhe <= 15;',
            'result': 'Das zeigt alle mittelhohen Pilze zwischen 10 und 15 cm an.'
        },
        10: {
            'sql': 'SELECT name FROM kreaturen WHERE name LIKE \'Feder%\';',
            'explanation': 'SELECT name - Wir wollen nur die Namen\nFROM kreaturen - Aus der Tabelle "kreaturen"\nWHERE name LIKE \'Feder%\' - Wo der Name mit "Feder" beginnt (% steht für beliebige Zeichen)',
            'alternative': 'SELECT * FROM kreaturen WHERE name LIKE \'Feder%\';',
            'result': 'Das zeigt alle Kreaturen, deren Name mit "Feder" beginnt.'
        },
        11: {
            'sql': 'SELECT name FROM kammern WHERE geheimnis_entdeckt_am IS NULL;',
            'explanation': 'SELECT name - Wir wollen nur die Namen\nFROM kammern - Aus der Tabelle "kammern"\nWHERE geheimnis_entdeckt_am IS NULL - Wo das Feld leer (NULL) ist',
            'alternative': 'SELECT * FROM kammern WHERE geheimnis_entdeckt_am IS NULL;',
            'result': 'Das zeigt alle noch unerforschten Kammern an.'
        }
            'explanation': 'SELECT lagerort - Wir wollen den Lagerort wissen\nFROM zutaten - Aus der Tabelle "zutaten"\nWHERE name = \'Mondstaub\' - Wo die Zutat "Mondstaub" ist',
            'alternative': 'SELECT * FROM zutaten WHERE name = \'Mondstaub\';',
            'result': 'Das sollte "Flüstergrotte" als Lagerort zeigen.'
        },
        4: {
            'sql': 'SELECT name FROM pflanzen WHERE typ = \'Kraut\' AND farbe = \'blau\';',
            'explanation': 'SELECT name - Wir wollen den Namen der Pflanze\nFROM pflanzen - Aus der Tabelle "pflanzen"\nWHERE typ = \'Kraut\' AND farbe = \'blau\' - Die beiden Bedingungen mit AND verknüpft',
            'alternative': 'SELECT * FROM pflanzen WHERE typ = \'Kraut\' AND farbe = \'blau\';',
            'result': 'Das sollte "Blaustern" oder ähnliche blaue Kräuter finden.'
        },
        5: {
            'sql': 'SELECT name FROM früchte WHERE geschmack = \'süß\' OR geschmack = \'sauer\';',
            'explanation': 'SELECT name - Wir wollen die Namen der Früchte\nFROM früchte - Aus der Tabelle "früchte"\nWHERE geschmack = \'süß\' OR geschmack = \'sauer\' - Eine der beiden Bedingungen mit OR',
            'alternative': 'SELECT * FROM früchte WHERE geschmack IN (\'süß\', \'sauer\');',
            'result': 'Das zeigt alle Früchte, die entweder süß oder sauer schmecken.'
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
        2: 'Verwende SELECT * FROM orte WHERE name="Murmelwiese".'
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
        return jsonify({'error': 'Keine SQL-Abfrage erhalten'})
    
    try:
        conn = sqlite3.connect('adventure.db')
        cursor = conn.cursor()
        cursor.execute(query)
        
        columns = [desc[0] for desc in cursor.description] if cursor.description else []
        rows = cursor.fetchall()
        
        conn.close()
          # Kapitel-spezifische Validierung
        is_correct = validate_query_for_chapter(query, rows, columns, chapter)
        
        response = {
            'success': True,
            'columns': columns,
            'rows': rows,
            'is_correct': is_correct,
            'message': get_feedback_message(is_correct, chapter)
        }
        
        if is_correct:
            response['next_chapter'] = chapter + 1
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': f'Fehler: {str(e)}'})

@app.route('/api/tables')
def get_tables():
    """Get all table schemas and sample data"""
    try:
        conn = sqlite3.connect('adventure.db')
        cursor = conn.cursor()
        
        # Get all table names
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        table_names = [row[0] for row in cursor.fetchall()]
        
        tables_info = {}
        
        for table_name in table_names:
            # Get table schema
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            
            # Get sample data (first 5 rows)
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

@app.route('/api/missing-images/<int:chapter>')
def get_missing_images(chapter):
    """Gibt Prompts für fehlende Bilder für ein Kapitel zurück"""
    missing_images = {
        1: [
            "Eine alte Pergamentkarte mit mystischen Symbolen und einem deutlich markierten Stern",
            "Ein leuchtender Orakel-Kristall auf einem Steinsockel",
            "Maja und Sophie beim Berühren des Kristalls",
            "Eine detaillierte Übersichtskarte aller Orte mit ihren Markierungen (Stern, Kreis, Dreieck, Quadrat)"
        ],
        2: [
            "Eine wunderschöne Murmelwiese voller bunter Blumen",
            "Maja und Sophie staunend auf der Wiese", 
            "Eine Detailkarte der Murmelwiese mit allen Eigenschaften",
            "Ein Datenblatt mit allen Informationen über die Murmelwiese"
        ],
        3: [
            "Wibilia Wackelzahn mit wilden roten Haaren und Hexenhut",
            "Ein Zutaten-Inventar mit mystischen Symbolen",
            "Verschiedene Höhlen mit Lagersymbolen",
            "Eine Übersichtskarte aller Zutaten und ihrer Lagerorte"
        ],
        4: [
            "Eine botanische Karte der Murmelwiese",
            "Blaue Pflanzen in der Murmelwiese",
            "Wibilia beim Brauen mit dem blauen Kraut",
            "Ein Pflanzen-Katalog mit Farben und Standorten"
        ],
        5: [
            "Wibilia beim Brauen mit dampfendem Kessel",
            "Eine kurze Liste der ersten Orte",
            "Magische Dampfschwaden mit Symbolen der ersten Orte",
            "Ein Scroll mit den ersten 3 Orten aus der Datenbank"
        ]
    }
    
    return jsonify({
        'chapter': chapter,
        'missing_images': missing_images.get(chapter, []),
        'description': f'Benötigte Bilder für Kapitel {chapter}'
    })

def validate_query_for_chapter(query, rows, columns, chapter):
    """Validiert die Lösung basierend auf dem aktuellen Kapitel"""
    query_upper = query.upper().strip()
    
    # Basis-Validierung: Muss ein SELECT sein und Ergebnisse liefern
    if 'SELECT' not in query_upper or len(rows) == 0:
        return False    # Kapitel-spezifische Validierung
    if chapter == 1:
        # Kapitel 1: Ort mit Stern-Marker finden (sollte "Murmelwiese" zurückgeben)
        return ('FROM orte' in query_upper.lower() and 
                'stern' in query_upper.lower() and 
                len(rows) > 0 and
                any('Murmelwiese' in str(row) for row in rows))
    elif chapter == 2:
        # Kapitel 2: Alle Informationen über Murmelwiese
        return ('FROM orte' in query_upper.lower() and 
                'murmelwiese' in query_upper.lower() and 
                'WHERE' in query_upper)
    elif chapter == 3:
        # Kapitel 3: Mondstaub Lagerort finden
        return ('FROM zutaten' in query_upper.lower() and 
                'mondstaub' in query_upper.lower() and 
                'WHERE' in query_upper)
    elif chapter == 4:
        # Kapitel 4: Blaues Kraut finden
        return ('FROM pflanzen' in query_upper.lower() and 
                'blau' in query_upper.lower() and 
                'WHERE' in query_upper)
    elif chapter == 5:
        # Kapitel 5: Bestimmte Anzahl mit LIMIT
        return 'LIMIT' in query_upper
    elif chapter == 6:
        # Kapitel 6: Verschiedene Werte mit DISTINCT
        return 'DISTINCT' in query_upper
    elif chapter == 7:
        # Kapitel 7: Anzahl zählen mit COUNT
        return 'COUNT' in query_upper
    elif chapter == 8:
        # Kapitel 8: Bereich mit BETWEEN oder >= und <=
        return 'age' in query_upper.lower() and ('BETWEEN' in query_upper or ('>=' in query_upper and '<=' in query_upper))
    else:
        # Für andere Kapitel: Basis-Validierung
        return len(rows) > 0

def get_feedback_message(is_correct, chapter):
    """Gibt eine kapitel-spezifische Feedback-Nachricht zurück"""
    if is_correct:
        success_messages = {
            1: "🎉 Fantastisch! Du hast den Ort mit dem Stern-Marker gefunden!",
            2: "✨ Wunderbar! Alle Geheimnisse der Murmelwiese sind enthüllt!",
            3: "🔮 Großartig! Du hast Wibilias Mondstaub-Lager gefunden!",
            4: "🌸 Perfekt! Das blaue Kraut ist entdeckt!",
            5: "⭐ Excellent! Du beherrschst die Kunst der Begrenzung!",
            6: "💎 Brillant! Du findest die einzigartigen Werte!",
            7: "🧮 Klasse! Du kannst zählen wie ein Orakel!",
            8: "🎯 Super! Du findest die richtige Altersgruppe!"
        }
        return success_messages.get(chapter, "🎉 Fantastisch! Das war die richtige Antwort!")
    else:
        hint_messages = {
            1: "💡 Tipp: Suche nach einem Ort mit Marker 'Stern' → SELECT ... FROM orte WHERE marker = 'Stern'",
            2: "💡 Tipp: Zeige alle Details der Murmelwiese → SELECT * FROM orte WHERE name = 'Murmelwiese'",
            3: "💡 Tipp: Finde den Lagerort von Mondstaub → SELECT lagerort FROM zutaten WHERE name = 'Mondstaub'",
            4: "💡 Tipp: Suche nach blauen Pflanzen → SELECT * FROM pflanzen WHERE farbe = 'blau'"
        }
        return hint_messages.get(chapter, "Das ist ein guter Anfang, aber noch nicht ganz richtig... 💭 Versuche es nochmal!")

if __name__ == '__main__':
    print("Server wird gestartet...")
    init_db()
    print("Server läuft auf http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
