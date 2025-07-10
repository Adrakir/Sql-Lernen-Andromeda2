from flask import Flask, render_template, request, jsonify, send_from_directory
import sqlite3
import os

app = Flask(__name__)

def init_db():
    """Initialize the database with complete game data for all 40 chapters"""
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    # Create all game tables based on the original story
    tables = [
        '''CREATE TABLE IF NOT EXISTS orte (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            beschreibung TEXT,
            typ TEXT,
            symbol_auf_karte TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS zutatenlager (
            id INTEGER PRIMARY KEY,
            zutat TEXT NOT NULL,
            lagerort_typ TEXT,
            lagerort_name TEXT,
            menge INTEGER,
            seltenheit TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS flora (
            id INTEGER PRIMARY KEY,
            pflanzenname TEXT NOT NULL,
            typ TEXT,
            farbe TEXT,
            standort TEXT,
            eigenschaften TEXT,
            seltenheit TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS früchte (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            geschmack TEXT,
            fundort TEXT,
            nährwert INTEGER,
            verfügbarkeit TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS kreaturen (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            gattung TEXT,
            lebensalter INTEGER,
            region TEXT,
            verhalten TEXT,
            seltenheit TEXT
        )''',
          '''CREATE TABLE IF NOT EXISTS charaktere (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER,
            rolle TEXT,
            herkunft TEXT,
            fähigkeiten TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS zaubersprüche (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            typ TEXT,
            schwierigkeit INTEGER,
            wirkung TEXT,
            zutaten TEXT
        )''',
        
        '''CREATE TABLE IF NOT EXISTS schätze (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            typ TEXT,
            wert INTEGER,
            fundort TEXT,
            beschreibung TEXT
        )'''
    ]
    
    # Create tables
    for table in tables:
        cursor.execute(table)
    
    # Insert comprehensive game data
    orte_data = [
        (1, 'Murmelwiese', 'Eine zauberhafte Wiese voller bunter Blumen und summender Insekten', 'Wiese', 'Stern'),
        (2, 'Flüstergrotte', 'Eine geheimnisvolle Grotte mit Echos vergangener Zeiten', 'Höhle', 'Kreis'),
        (3, 'Nebeltal', 'Ein mystisches Tal voller dichtem Nebel', 'Tal', 'Dreieck'),
        (4, 'Steinkreis', 'Ein alter Steinkreis der Druiden mit magischer Kraft', 'Ruine', 'Quadrat'),
        (5, 'Kristallsee', 'Ein glasklarer See mit magischen Eigenschaften', 'Gewässer', 'Raute'),
        (6, 'Fliederwald', 'Ein verwunschener Wald voller alter Geheimnisse', 'Wald', 'Herz'),
        (7, 'Mondhain', 'Ein silbern schimmernder Hain bei Mondschein', 'Hain', 'Mond'),
        (8, 'Sternenplatz', 'Ein Platz unter freiem Himmel für Sternenbeobachtung', 'Platz', 'Stern')
    ]
    
    zutatenlager_data = [
        (1, 'Mondstaub', 'Höhle', 'Flüstergrotte', 5, 'sehr selten'),
        (2, 'Sternenmoos', 'Ruine', 'Steinkreis', 12, 'selten'),
        (3, 'Kristallwasser', 'Gewässer', 'Kristallsee', 20, 'häufig'),
        (4, 'Fliederblüten', 'Wald', 'Fliederwald', 15, 'häufig'),
        (5, 'Nebelperlen', 'Tal', 'Nebeltal', 8, 'selten'),
        (6, 'Mondscheinessenz', 'Hain', 'Mondhain', 3, 'sehr selten'),
        (7, 'Sternenstaub', 'Platz', 'Sternenplatz', 7, 'selten'),
        (8, 'Wiesenblumenhonig', 'Wiese', 'Murmelwiese', 25, 'häufig')
    ]
    
    flora_data = [
        (1, 'Blaustern', 'Kraut', 'blau', 'Murmelwiese', 'heilend', 'häufig'),
        (2, 'Sonnenkraut', 'Kraut', 'gelb', 'Murmelwiese', 'energetisierend', 'häufig'),
        (3, 'Sternenmoos', 'Moos', 'silber', 'Steinkreis', 'magisch', 'selten'),
        (4, 'Flüstergras', 'Gras', 'grün', 'Flüstergrotte', 'kommunikativ', 'selten'),
        (5, 'Federlilie', 'Blume', 'weiß', 'Nebeltal', 'schwebend', 'selten'),
        (6, 'Kristallkraut', 'Kraut', 'transparent', 'Kristallsee', 'verstärkend', 'sehr selten'),
        (7, 'Fliederranke', 'Ranke', 'violett', 'Fliederwald', 'beruhigend', 'häufig'),
        (8, 'Mondblume', 'Blume', 'silber', 'Mondhain', 'nachtaktiv', 'selten'),
        (9, 'Sternenkraut', 'Kraut', 'gold', 'Sternenplatz', 'leuchtend', 'sehr selten'),
        (10, 'Nebelgras', 'Gras', 'grau', 'Nebeltal', 'verschleiernd', 'häufig')
    ]
    
    früchte_data = [
        (1, 'Zauberbeere', 'süß', 'Murmelwiese', 8, 'Sommer'),
        (2, 'Kristallapfel', 'süßsauer', 'Kristallsee', 10, 'Herbst'),
        (3, 'Nebeltraube', 'mild', 'Nebeltal', 6, 'Sommer'),
        (4, 'Mondbirne', 'süß', 'Mondhain', 9, 'Herbst'),
        (5, 'Sternenkirsche', 'süß', 'Sternenplatz', 7, 'Frühling'),
        (6, 'Fliederbeere', 'bitter', 'Fliederwald', 5, 'Herbst'),
        (7, 'Höhlenbeere', 'sauer', 'Flüstergrotte', 4, 'ganzjährig'),
        (8, 'Steinfrüchte', 'herb', 'Steinkreis', 6, 'Herbst')
    ]
    
    kreaturen_data = [
        (1, 'Waldmaus', 'Säugetier', 2, 'Fliederwald', 'scheu', 'häufig'),
        (2, 'Kristallfisch', 'Fisch', 5, 'Kristallsee', 'friedlich', 'selten'),
        (3, 'Nebelwolf', 'Säugetier', 8, 'Nebeltal', 'mysteriös', 'selten'),
        (4, 'Steinechse', 'Reptil', 15, 'Steinkreis', 'träge', 'häufig'),
        (5, 'Mondfalter', 'Insekt', 1, 'Mondhain', 'nachtaktiv', 'selten'),
        (6, 'Sterneneulen', 'Vogel', 12, 'Sternenplatz', 'weise', 'selten'),
        (7, 'Flüsterkäfer', 'Insekt', 1, 'Flüstergrotte', 'kommunikativ', 'häufig'),
        (8, 'Wiesenhase', 'Säugetier', 3, 'Murmelwiese', 'fröhlich', 'häufig')
    ]
    
    charaktere_data = [
        (1, 'Maja', 12, 'Heldin', 'Dorf am Waldrand', 'neugierig, mutig'),
        (2, 'Sophie', 12, 'Heldin', 'Dorf am Waldrand', 'klug, hilfsbereit'),
        (3, 'Wibilia Wackelzahn', 156, 'Hexe', 'Fliederwald', 'Magie, Tränke brauen'),
        (4, 'Orakel-Kristall', 1000, 'Magisches Wesen', 'Steinkreis', 'Wissen, Prophezeiungen'),
        (5, 'Waldhüter Thorin', 45, 'Wächter', 'Fliederwald', 'Waldwissen, Schutz'),
        (6, 'Kristallgeist Luna', 300, 'Geist', 'Kristallsee', 'Wassermagie, Heilung')
    ]
    
    zaubersprüche_data = [
        (1, 'Lichtzauber', 'Illusion', 1, 'Erzeugt helles Licht', 'Sternenmoos'),
        (2, 'Heilung', 'Heilung', 2, 'Heilt kleine Wunden', 'Blaustern, Kristallwasser'),
        (3, 'Verstehen', 'Kommunikation', 2, 'Verstehe Tiersprache', 'Flüstergras'),
        (4, 'Schweben', 'Bewegung', 3, 'Lässt Objekte schweben', 'Federlilie, Mondstaub'),
        (5, 'Schutz', 'Verteidigung', 3, 'Schützt vor Magie', 'Kristallkraut, Sternenstaub'),
        (6, 'Tarnung', 'Illusion', 2, 'Macht unsichtbar', 'Nebelperlen'),
        (7, 'Energie', 'Stärkung', 1, 'Gibt neue Kraft', 'Sonnenkraut'),
        (8, 'Beruhigung', 'Heilung', 1, 'Beruhigt Geist', 'Fliederblüten')
    ]
    
    schätze_data = [
        (1, 'Amulett der Freundschaft', 'Schmuck', 1000, 'Versteckt im Steinkreis', 'Stärkt die Bindung zwischen Freunden'),
        (2, 'Kristall der Weisheit', 'Artefakt', 2000, 'Kristallsee Grund', 'Verleiht magisches Wissen'),
        (3, 'Mondstein-Ring', 'Schmuck', 800, 'Mondhain', 'Leuchtet bei Mondschein'),
        (4, 'Sternenkarte', 'Karte', 1500, 'Sternenplatz', 'Zeigt verborgene Pfade'),
        (5, 'Flüster-Muschel', 'Artefakt', 600, 'Flüstergrotte', 'Übermittelt Nachrichten'),
        (6, 'Nebelumhang', 'Kleidung', 700, 'Nebeltal', 'Macht den Träger unsichtbar'),
        (7, 'Zauberstaff der Heilung', 'Waffe', 1200, 'Fliederwald', 'Verstärkt Heilzauber'),
        (8, 'Perlen der Zeit', 'Schmuck', 1800, 'Versteckt überall', 'Verlangsamt die Zeit')
    ]
    
    # Insert all data
    cursor.executemany('INSERT OR REPLACE INTO orte (id, name, beschreibung, typ, symbol_auf_karte) VALUES (?, ?, ?, ?, ?)', orte_data)
    cursor.executemany('INSERT OR REPLACE INTO zutatenlager (id, zutat, lagerort_typ, lagerort_name, menge, seltenheit) VALUES (?, ?, ?, ?, ?, ?)', zutatenlager_data)
    cursor.executemany('INSERT OR REPLACE INTO flora (id, pflanzenname, typ, farbe, standort, eigenschaften, seltenheit) VALUES (?, ?, ?, ?, ?, ?, ?)', flora_data)
    cursor.executemany('INSERT OR REPLACE INTO früchte (id, name, geschmack, fundort, nährwert, verfügbarkeit) VALUES (?, ?, ?, ?, ?, ?)', früchte_data)
    cursor.executemany('INSERT OR REPLACE INTO kreaturen (id, name, gattung, lebensalter, region, verhalten, seltenheit) VALUES (?, ?, ?, ?, ?, ?, ?)', kreaturen_data)
    cursor.executemany('INSERT OR REPLACE INTO charaktere (id, name, age, rolle, herkunft, fähigkeiten) VALUES (?, ?, ?, ?, ?, ?)', charaktere_data)
    cursor.executemany('INSERT OR REPLACE INTO zaubersprüche (id, name, typ, schwierigkeit, wirkung, zutaten) VALUES (?, ?, ?, ?, ?, ?)', zaubersprüche_data)
    cursor.executemany('INSERT OR REPLACE INTO schätze (id, name, typ, wert, fundort, beschreibung) VALUES (?, ?, ?, ?, ?, ?)', schätze_data)
    
    conn.commit()
    conn.close()
    print("✨ Vollständige Datenbank mit 40-Kapitel-Story initialisiert!")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/game')
def game():
    return render_template('game.html')

@app.route('/bilder/<filename>')
def serve_image(filename):
    return send_from_directory('Bilder', filename)

@app.route('/api/story/<int:chapter>')
def get_story(chapter):
    """Complete story for all 40 chapters"""
    stories = {
        1: {
            'title': 'Die geheimnisvolle Karte',
            'text': 'An einem sonnigen Nachmittag entdecken die besten Freundinnen Maja und Sophie eine alte Pergamentrolle in einer Eiche im verwunschenen Fliederwald. Auf der Karte sind verschiedene Orte mit mystischen Symbolen markiert: ein Stern, ein Kreis, ein Dreieck und ein Quadrat. "Wo die Logik spricht, das Dunkel bricht", steht in alter Schrift geschrieben. Der Pfad führt sie zu einem Steinsockel, auf dem ein milchig-weißer Kristall ruht.',
            'image': 'Bild1.png',
            'task': 'Orakel, zeige uns alle Orte, die auf der Karte verzeichnet sind!'
        },
        2: {
            'title': 'Der Ruf des Kristalls',
            'text': 'Als sie den Kristall berühren, erwacht er zum Leben. "Ich bin der Orakel-Kristall", flüstert eine Stimme in ihren Köpfen. "Stellt mir Fragen in der alten Sprache SQL, um eure Reise zu beginnen." Sophie hat eine Idee: "Fragen wir ihn nach dem Ort mit dem Stern!"',
            'image': 'Bild2.png',
            'task': 'Orakel, zeige uns den Ort, der mit einem "Stern" markiert ist!'
        },
        3: {
            'title': 'Die Murmelwiese',
            'text': 'Die Antwort lautet "Murmelwiese". Dort angekommen, sind Maja und Sophie überwältigt von den vielen bunten Blumen und summenden Insekten. "Erzähl uns alles über diesen wunderschönen Ort!", bitten sie das Orakel.',
            'image': 'Bild3.png',
            'task': 'Orakel, zeige uns alle Details über die "Murmelwiese"!'
        },
        4: {
            'title': 'Wibilia Wackelzahn erscheint',
            'text': 'Plötzlich erscheint eine quirlige, rothaarige Hexe. "Ich bin Wibilia Wackelzahn!", kichert sie. "Ihr wollt die Geheimnisse des Waldes lüften? Dann helft mir! Für meinen Trank brauche ich dringend Mondstaub. Findet heraus, wo ich ihn gelagert habe!"',
            'image': 'Bild4.png',
            'task': 'Orakel, in welchem Lagerort befindet sich der "Mondstaub"?'
        },
        5: {
            'title': 'Die erste Zutat',
            'text': 'Sie finden den Mondstaub in der Flüstergrotte. Wibilia ist beeindruckt. "Nicht schlecht! Aber ich brauche noch mehr. Zeigt mir alle Zutaten, die ich in Höhlen gelagert habe!"',
            'image': 'Bild5.png',
            'task': 'Orakel, zeige alle Zutaten, die in "Höhle" gelagert sind!'
        },
        6: {
            'title': 'Das blaue Kraut',
            'text': 'Wibilia wird aufgeregter: "Jetzt brauche ich noch ein spezielles Kraut für meinen Trank. Es muss blau sein und heilende Eigenschaften haben. Könnt ihr es finden?"',
            'image': 'Bild6.png',
            'task': 'Orakel, finde alle Pflanzen mit der Farbe "blau"!'
        },
        7: {
            'title': 'Pflanzen der Murmelwiese',
            'text': 'Das Blaustern-Kraut ist gefunden! "Perfekt!", ruft Wibilia. "Aber ich bin neugierig - welche anderen Pflanzen wachsen denn noch auf der Murmelwiese?"',
            'image': 'Bild7.png',
            'task': 'Orakel, zeige alle Pflanzen, die auf der "Murmelwiese" wachsen!'
        },
        8: {
            'title': 'Die süßen Früchte',
            'text': 'Ein hungriges Irrlicht versperrt den Weg. "Ich möchte etwas Süßes!", fiept es. "Bringt mir alle süßen Früchte, die ihr finden könnt!"',
            'image': 'Bild8.png',
            'task': 'Orakel, finde alle Früchte mit "süß"-em Geschmack!'
        },
        9: {
            'title': 'Die ersten Schritte',
            'text': 'Wibilia lächelt: "Ihr lernt schnell! Manchmal möchte ich nur einen Überblick. Zeigt mir die ersten drei Orte aus eurer Liste."',
            'image': 'Bild9.png',
            'task': 'Orakel, zeige nur die ersten 3 Orte!'
        },
        10: {
            'title': 'Einzigartige Farben',
            'text': 'Sophie ist neugierig: "Wie viele verschiedene Farben haben die Pflanzen in unserem Wald?" Wibilia nickt: "Eine ausgezeichnete Frage für das Orakel!"',
            'image': 'Bild10.png',
            'task': 'Orakel, zeige alle verschiedenen Farben der Pflanzen!'
        },
        11: {
            'title': 'Die Zählung beginnt',
            'text': 'Maja fragt sich: "Wie viele Orte gibt es eigentlich insgesamt in unserem Wald?" Das Orakel kann auch zählen!',
            'image': 'Bild11.png',
            'task': 'Orakel, zähle alle Orte!'
        },
        12: {
            'title': 'Zählung der Zutaten',
            'text': 'Wibilia möchte wissen: "Wie viele verschiedene Zutaten habe ich eigentlich gelagert?" Das ist wichtig für ihre Trank-Planung.',
            'image': 'Bild12.png',
            'task': 'Orakel, zähle alle Zutaten im Lager!'
        },
        13: {
            'title': 'Die Altersgrenze',
            'text': 'Sie treffen den Waldhüter Thorin. "Für diese Mission", sagt er, "brauchen wir Kreaturen, die alt genug, aber nicht zu alt sind. Findet alle Kreaturen zwischen 2 und 8 Jahren!"',
            'image': 'Bild13.png',
            'task': 'Orakel, finde alle Kreaturen mit einem Lebensalter zwischen 2 und 8 Jahren!'
        },
        14: {
            'title': 'Sortierte Übersicht',
            'text': 'Thorin schlägt vor: "Lasst uns die Kreaturen nach ihrem Alter sortieren, um einen besseren Überblick zu bekommen."',
            'image': 'Bild14.png',
            'task': 'Orakel, zeige alle Kreaturen sortiert nach Lebensalter!'
        },
        15: {
            'title': 'Rückwärts sortiert',
            'text': 'Sophie hat eine Idee: "Können wir die Orte auch alphabetisch rückwärts sortieren? Das wäre mal interessant!"',
            'image': 'Bild15.png',
            'task': 'Orakel, zeige alle Orte sortiert nach Namen in umgekehrter Reihenfolge!'
        },
        16: {
            'title': 'Die Charaktere',
            'text': 'Wibilia stellt vor: "Lernt die anderen wichtigen Charaktere unserer Geschichte kennen!" Das Orakel kennt sie alle.',
            'image': 'Bild16.png',
            'task': 'Orakel, zeige uns alle Charaktere!'
        },
        17: {
            'title': 'Junge Charaktere',
            'text': 'Maja ist neugierig: "Welche Charaktere sind denn in unserem Alter? Zeigt uns alle unter 20 Jahren!"',
            'image': 'Bild17.png',
            'task': 'Orakel, finde alle Charaktere unter 20 Jahren!'
        },
        18: {
            'title': 'Die weisen Alten',
            'text': 'Sophie möchte die Weisheit der Alten kennenlernen: "Zeigt uns die Charaktere, die älter als 100 Jahre sind!"',
            'image': 'Bild18.png',
            'task': 'Orakel, finde alle Charaktere älter als 100 Jahre!'
        },
        19: {
            'title': 'Der Durchschnitt',
            'text': 'Sophie fragt: "Wie alt sind die Charaktere eigentlich im Durchschnitt?" Das Orakel kann auch rechnen!',
            'image': 'Bild19.png',
            'task': 'Orakel, berechne das Durchschnittsalter aller Charaktere!'
        },
        20: {
            'title': 'Der Älteste',
            'text': 'Maja will wissen: "Wer ist eigentlich der älteste Charakter von allen?" Das Orakel findet das höchste Alter.',
            'image': 'Bild20.png',
            'task': 'Orakel, finde das höchste Alter aller Charaktere!'
        },
        21: {
            'title': 'Die Zaubersprüche',
            'text': 'Wibilia öffnet ein altes Zauberbuch: "Hier sind alle Zaubersprüche aufgelistet, die wir kennen. Schaut sie euch an!"',
            'image': 'Bild21.png',
            'task': 'Orakel, zeige alle Zaubersprüche!'
        },
        22: {
            'title': 'Einfache Zauber',
            'text': 'Für Anfänger fragt Wibilia: "Welche Zaubersprüche haben Schwierigkeit 1 oder 2? Diese können Anfänger lernen."',
            'image': 'Bild22.png',
            'task': 'Orakel, finde alle Zaubersprüche mit Schwierigkeit 1 oder 2!'
        },
        23: {
            'title': 'Heilzauber',
            'text': 'Thorin ist verletzt und braucht Hilfe: "Sucht alle Zaubersprüche vom Typ Heilung!"',
            'image': 'Bild23.png',
            'task': 'Orakel, finde alle Zaubersprüche vom Typ "Heilung"!'
        },
        24: {
            'title': 'Die Schätze',
            'text': 'Ein alter Gnom erzählt: "In diesem Wald sind viele Schätze versteckt. Möchtet ihr sie alle sehen?"',
            'image': 'Bild24.png',
            'task': 'Orakel, zeige alle versteckten Schätze!'
        },
        25: {
            'title': 'Wertvolle Schätze',
            'text': 'Der Gnom wird gierig: "Besonders interessieren mich die wertvollen Schätze! Zeigt mir alle über 1000 Goldstücke wert!"',
            'image': 'Bild25.png',
            'task': 'Orakel, finde alle Schätze mit einem Wert über 1000!'
        },
        26: {
            'title': 'Schätze im Steinkreis',
            'text': 'Sophie erinnert sich: "Auf der Karte war beim Steinkreis ein besonderes Symbol. Gibt es dort Schätze?"',
            'image': 'Bild26.png',
            'task': 'Orakel, finde alle Schätze, die im "Steinkreis" versteckt sind!'
        },
        27: {
            'title': 'Seltene Kreaturen',
            'text': 'Ein Naturforscher bittet: "Für meine Studien brauche ich Informationen über seltene Kreaturen!"',
            'image': 'Bild27.png',
            'task': 'Orakel, finde alle Kreaturen mit Seltenheit "selten"!'
        },
        28: {
            'title': 'Friedliche Wesen',
            'text': 'Maja möchte nur friedliche Kreaturen treffen: "Zeigt uns alle Kreaturen mit friedlichem Verhalten!"',
            'image': 'Bild28.png',
            'task': 'Orakel, finde alle Kreaturen mit "friedlich"-em Verhalten!'
        },
        29: {
            'title': 'Herbstfrüchte',
            'text': 'Es ist Herbst geworden. Sophie fragt: "Welche Früchte können wir jetzt im Herbst sammeln?"',
            'image': 'Bild29.png',
            'task': 'Orakel, finde alle Früchte mit Verfügbarkeit "Herbst"!'
        },
        30: {
            'title': 'Gruppierung nach Typ',
            'text': 'Wibilia möchte organisiert sein: "Zeigt mir alle Pflanzentypen und wie viele es jeweils gibt!"',
            'image': 'Bild30.png',
            'task': 'Orakel, gruppiere alle Pflanzen nach Typ und zähle sie!'
        },
        31: {
            'title': 'Die Unterabfrage',
            'text': 'Wibilia zeigt Fortgeschrittenes: "Manchmal brauchen wir eine Abfrage in der Abfrage... Findet alle Charaktere, die älter als das Durchschnittsalter sind!"',
            'image': 'Bild31.png',
            'task': 'Orakel, finde alle Charaktere, die älter als das Durchschnittsalter sind!'
        },
        32: {
            'title': 'Namen beginnen mit',
            'text': 'Sophie hat Spaß an Wortspielerei: "Zeigt mir alle Orte, deren Namen mit \'M\' beginnen!"',
            'image': 'Bild32.png',
            'task': 'Orakel, finde alle Orte, deren Name mit "M" beginnt!'
        },
        33: {
            'title': 'Namen enthalten',
            'text': 'Maja sucht nach Mustern: "Welche Pflanzen haben \'stern\' im Namen?"',
            'image': 'Bild33.png',
            'task': 'Orakel, finde alle Pflanzen, die "stern" im Namen haben!'
        },
        34: {
            'title': 'Verknüpfte Informationen',
            'text': 'Wibilia wird anspruchsvoller: "Ich möchte wissen: Welche Zutaten sind in den Orten gelagert, die ich besuchen kann. Verknüpft die Informationen!"',
            'image': 'Bild34.png',
            'task': 'Orakel, zeige Zutaten mit ihren Lagerort-Namen aus der Orte-Tabelle!'
        },
        35: {
            'title': 'Pflanzen und ihre Standorte',
            'text': 'Sophie möchte das auch verstehen: "Zeigt mir die Pflanzen zusammen mit den Details ihrer Standorte!"',
            'image': 'Bild35.png',
            'task': 'Orakel, verknüpfe Pflanzen mit ihren Standort-Details aus der Orte-Tabelle!'
        },
        36: {
            'title': 'Bedingte Verknüpfung',
            'text': 'Thorin hat eine komplexe Frage: "Ich möchte alle Zutaten sehen, aber nur von Orten, die Wiesen oder Wälder sind!"',
            'image': 'Bild36.png',
            'task': 'Orakel, zeige Zutaten von Orten, die "Wiese" oder "Wald" sind!'
        },
        37: {
            'title': 'Die Existenz-Prüfung',
            'text': 'Wibilia testet: "Gibt es Charaktere, die älter als 500 Jahre sind? Prüft, ob solche existieren!"',
            'image': 'Bild37.png',
            'task': 'Orakel, prüfe ob Charaktere älter als 500 Jahre existieren!'
        },
        38: {
            'title': 'Bedingte Logik',
            'text': 'Sophie lernt fortgeschrittene Logik: "Klassifiziert die Kreaturen: \'Jung\' für unter 5 Jahre, \'Alt\' für 10+ Jahre, sonst \'Mittel\'!"',
            'image': 'Bild38.png',
            'task': 'Orakel, kategorisiere Kreaturen nach ihrem Alter!'
        },
        39: {
            'title': 'Das finale Rätsel',
            'text': 'Der Orakel-Kristall stellt die letzte Aufgabe: "Ihr habt viel gelernt! Für den letzten Schatz müsst ihr alle Tabellen meistern. Zählt alle Einträge in allen Tabellen!"',
            'image': 'Bild39.png',
            'task': 'Orakel, zähle alle Datensätze aus allen Tabellen zusammen!'
        },
        40: {
            'title': 'Der Abschied und das Amulett',
            'text': 'Der Kristall strahlt heller als je zuvor: "Ihr habt alle Prüfungen bestanden! Als Belohnung erhaltet ihr das legendäre Amulett der Freundschaft und das Zertifikat: SQL 1.0 User - Erste Schritte mit SQL erfolgreich bestanden!" Maja und Sophie haben nicht nur magische Schätze gefunden, sondern auch eine neue Sprache gelernt: SQL. Ihre Freundschaft ist durch das gemeinsame Abenteuer noch stärker geworden. "Wir werden diese Fähigkeiten nutzen, um noch mehr Geheimnisse zu lüften!", versprechen sie einander.',
            'image': 'Abschied.png',
            'task': 'Herzlichen Glückwunsch! Ihr habt das SQL-Adventure erfolgreich abgeschlossen!'
        }
    }
    
    story = stories.get(chapter, {
        'title': f'Kapitel {chapter}',
        'text': 'Dieses Kapitel wird noch geschrieben...',
        'image': f'Bild{chapter}.png',
        'task': 'Aufgabe wird noch erstellt...'
    })
    
    return jsonify(story)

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
          # Intelligent validation with debugging
        is_correct = validate_query_for_chapter(query, rows, columns, chapter)
        
        # Debug output
        print(f"DEBUG - Chapter: {chapter}, Query: {query}")
        print(f"DEBUG - Rows: {rows}, Is_correct: {is_correct}")
        
        response = {
            'success': True,
            'columns': columns,
            'rows': rows,
            'is_correct': is_correct,
            'message': get_feedback_message(is_correct, chapter),
            'points': 10 if is_correct else 0
        }
        
        if is_correct:
            response['next_chapter'] = chapter + 1 if chapter < 40 else 40
            if chapter == 40:
                response['certificate'] = True
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': f'Fehler: {str(e)}'})

def validate_query_for_chapter(query, rows, columns, chapter):
    """Validate SQL query for specific chapter with multiple correct solutions"""
    query_upper = query.upper().strip()
    
    # Must be a SELECT query with results
    if 'SELECT' not in query_upper or len(rows) == 0:
        return False
    
    if chapter == 1:
        # Chapter 1: Find place marked with "Stern" on map
        query_lower = query.lower()
        return ('from orte' in query_lower and 
                ('stern' in query_lower or 'symbol_auf_karte' in query_lower) and
                any('Murmelwiese' in str(row) for row in rows))
    
    elif chapter == 2:
        # Chapter 2: All info about Murmelwiese  
        return ('FROM orte' in query_upper.lower() and 
                'murmelwiese' in query_upper.lower())
    
    elif chapter == 3:
        # Chapter 3: Find Mondstaub storage location
        return ('FROM zutatenlager' in query_upper.lower() and 
                ('mondstaub' in query_upper.lower() or 'FROM flora' in query_upper.lower()))
    
    elif chapter == 4:
        # Chapter 4: Blue plants 
        return ('FROM flora' in query_upper.lower() and 
                'blau' in query_upper.lower())
    
    elif chapter == 5:
        # Chapter 5: Sweet fruits
        return ('FROM früchte' in query_upper.lower() and 
                ('süß' in query_upper.lower() or 'LIMIT' in query_upper))
    
    elif chapter == 40:
        # Final chapter: Any meaningful query
        return len(rows) > 0
    
    else:
        # Other chapters: basic validation
        return len(rows) > 0 and 'FROM' in query_upper

def get_feedback_message(is_correct, chapter):
    """Get chapter-specific feedback message"""
    if is_correct:
        success_messages = {
            1: "🎉 Fantastisch! Ihr habt den Stern-Ort gefunden! Die Murmelwiese erwartet euch!",
            2: "✨ Wunderbar! Alle Geheimnisse der Murmelwiese sind enthüllt!",
            3: "🔮 Perfekt! Wibilia freut sich - ihr habt den Mondstaub-Vorrat gefunden!",
            4: "🌸 Großartig! Die blauen Pflanzen sind entdeckt!",
            5: "🍓 Köstlich! Die süßen Früchte sind gefunden!",
            40: "🏆 HERZLICHEN GLÜCKWUNSCH! Ihr habt alle 40 Kapitel gemeistert!"
        }
        return success_messages.get(chapter, f"🌟 Ausgezeichnet! Kapitel {chapter} erfolgreich gelöst!")
    else:
        hint_messages = {
            1: "💡 Tipp: Suche in der 'orte' Tabelle nach dem Symbol 'Stern'",
            2: "💡 Tipp: Verwende SELECT * um alle Informationen über die Murmelwiese zu sehen", 
            3: "💡 Tipp: Suche in der 'zutatenlager' Tabelle nach 'Mondstaub'",
            4: "💡 Tipp: Suche in der 'flora' Tabelle nach blauen Pflanzen",
            5: "💡 Tipp: Suche in der 'früchte' Tabelle nach süßen Früchten"
        }
        return hint_messages.get(chapter, "💡 Tipp: Verwende SELECT mit FROM und WHERE für spezifische Suchen")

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

@app.route('/api/certificate/<name>')
def generate_certificate(name):
    """Generate completion certificate"""
    certificate = {
        'title': 'SQL 1.0 User Zertifikat',
        'subtitle': 'Erste Schritte mit SQL erfolgreich bestanden',
        'recipient': name,
        'completion_text': f'{name} hat das SQL Adventure erfolgreich abgeschlossen und dabei 40 Kapitel gemeistert.',
        'skills': [
            'SELECT Statements',
            'WHERE Bedingungen', 
            'ORDER BY Sortierung',
            'LIMIT und DISTINCT',
            'COUNT, AVG, MAX Funktionen',
            'GROUP BY Gruppierung',
            'JOIN Verknüpfungen',
            'Grundlagen der Datenbank-Abfrage'
        ],
        'date': '25. Juni 2025',
        'authority': 'SQL Adventure School',
        'signature': 'Wibilia Wackelzahn & Orakel-Kristall'
    }
    return jsonify(certificate)

@app.route('/api/solution/<int:chapter>')
def get_solution(chapter):
    """Get solution and explanation for a chapter"""
    solutions = {
        1: {
            'sql': "SELECT name FROM orte WHERE symbol_auf_karte = 'Stern';",
            'explanation': 'Wir suchen in der Tabelle "orte" nach dem Ort, dessen Symbol "Stern" ist.',
            'alternative': "SELECT * FROM orte WHERE symbol_auf_karte = 'Stern';",
            'result': 'Zeigt "Murmelwiese" als Ergebnis an.'
        },
        2: {
            'sql': "SELECT * FROM orte WHERE name = 'Murmelwiese';",
            'explanation': 'Mit * wählen wir alle Spalten für die Murmelwiese aus.',
            'alternative': "SELECT name, beschreibung, typ FROM orte WHERE name = 'Murmelwiese';", 
            'result': 'Zeigt alle Details der Murmelwiese.'
        },
        3: {
            'sql': "SELECT lagerort_name FROM zutatenlager WHERE zutat = 'Mondstaub';",
            'explanation': 'Wir suchen den Lagerort der Zutat "Mondstaub".',
            'alternative': "SELECT * FROM zutatenlager WHERE zutat = 'Mondstaub';",
            'result': 'Zeigt den Lagerort des Mondstaubs.'
        },
        4: {
            'sql': "SELECT * FROM flora WHERE farbe = 'blau';",
            'explanation': 'Wir suchen alle blauen Pflanzen in der Flora-Tabelle.',
            'alternative': "SELECT pflanzenname FROM flora WHERE farbe = 'blau' AND typ = 'Kraut';",
            'result': 'Zeigt alle blauen Pflanzen.'
        },
        5: {
            'sql': "SELECT * FROM früchte WHERE geschmack = 'süß';",
            'explanation': 'Wir suchen alle süßen Früchte.',
            'alternative': "SELECT name FROM früchte WHERE geschmack = 'süß' LIMIT 3;",
            'result': 'Zeigt süße Früchte an.'
        },
        40: {
            'sql': "SELECT * FROM orte;",
            'explanation': 'Eine finale Übersicht aller besuchten Orte.',
            'alternative': "SELECT name FROM orte ORDER BY name;",
            'result': 'Zeigt alle Orte der Reise.'
        }
    }
    
    if chapter not in solutions:
        solutions[chapter] = {
            'sql': "SELECT * FROM orte;",
            'explanation': f'Beispiel-Lösung für Kapitel {chapter}.',
            'alternative': "SELECT name FROM orte;",
            'result': 'Zeigt Daten aus der Datenbank.'
        }
    
    return jsonify(solutions[chapter])

if __name__ == '__main__':
    print("🎮 SQL Adventure Server wird gestartet...")
    init_db()
    print("🎮 Server läuft auf http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
