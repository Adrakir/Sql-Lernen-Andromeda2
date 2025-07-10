"""
Mission Andromeda - Das Echo der Zeit
Ein interaktives SQL-Lernspiel mit Science-Fiction-Setting

Protagonist: Elara Renner (15-jährige Kadettin)
Setting: Fremder Planet Andromeda-7 nach Raumschiff-Absturz
Ziel: SQL-Befehle nutzen um zu überleben und Geheimnisse zu lösen
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
import sqlite3
import json
import re
import os

app = Flask(__name__)

def get_db_connection():
    """Sichere Datenbankverbindung für das Andromeda-Spiel"""
    conn = sqlite3.connect('andromeda.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_andromeda_datenbank():
    """Initialisiert die Mission Andromeda Datenbank mit realistischen Sci-Fi Daten"""
    
    if os.path.exists('andromeda.db'):
        os.remove('andromeda.db')
    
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
            (1, 'Elara Renner', 'Kadettin', 'Navigation & KI-Systeme', 15, 'aktiv', 'Pioneer'),
            (2, 'Captain Eva Nasa', 'Kapitänin', 'Kommando', 45, 'verletzt', 'Krankenstation'),
            (3, 'Dr. Marcus Chen', 'Chefmediziner', 'Medizin', 38, 'vermisst', 'unbekannt'),
            (4, 'Sarah Mills', 'Ingenieurin', 'Antriebssysteme', 29, 'aktiv', 'Maschinenraum'),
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
    ressourcen_daten = [
        (1, 'Iridium-Kristalle', 12, 'Kristallader Beta', 'hoch'),
        (2, 'Eisenerz', 45, 'Felsspalte Alpha', 'mittel'),
        (3, 'Silikat-Verbindungen', 78, 'Tiefe Höhle Gamma', 'niedrig'),
        (4, 'Gereinigtes Wasser', 156, 'Unterwasserader Delta', 'hoch'),
        (5, 'Atembare Luft', 89, 'Pioneer Tanks', 'mittel'),
        (6, 'Notfall-Rationen', 23, 'Lagerraum 4', 'niedrig'),
        (7, 'Medizinische Vorräte', 8, 'Krankenstation', 'hoch')
    ]
    
    cursor.executemany('''
    INSERT INTO ressourcen (id, material, menge, standort, qualitaet)
    VALUES (?, ?, ?, ?, ?)
    ''', ressourcen_daten)
    
    # Planeten-Daten
    planeten_daten = [
        (1, 'Andromeda-7', 'Wüstenplanet', 'atembar', -15, 1),
        (2, 'Heimat-Erde', 'Erdähnlich', 'optimal', 22, 1),
        (3, 'Proxima Station', 'Raumstation', 'künstlich', 20, 1),
        (4, 'Gamma Centauri B', 'Gasriese', 'toxisch', -180, 0),
        (5, 'Beta Colony', 'Bergbauplanet', 'dünne Atmosphäre', 5, 1)
    ]
    
    cursor.executemany('''
    INSERT INTO planeten (id, name, typ, atmosphaere, temperatur, bewohnbar)
    VALUES (?, ?, ?, ?, ?, ?)
    ''', planeten_daten)
    
    # Signal-Daten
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
    
    # Zusätzliche Crew-Daten für fortgeschrittene Level (Kormoran-Besatzung)
    cursor.execute("SELECT COUNT(*) FROM crew")
    if cursor.fetchone()[0] == 5:  # Nur die ursprünglichen 5 Pioneer-Crew-Mitglieder
        kormoran_crew = [
            (6, 'Commander Riley Torres', 'Kommandant', 'Strategische Planung', 38, 'wiederhergestellt', 'Kormoran'),
            (7, 'Dr. Yuki Tanaka', 'Wissenschaftlerin', 'Xenobiologie', 31, 'wiederhergestellt', 'Labor'),
            (8, 'Chief Engineer Ross McKay', 'Chefingenieur', 'Antriebstechnik', 42, 'wiederhergestellt', 'Ingenieursdeck'),
            (9, 'Lt. Maria Santos', 'Pilotin', 'Navigation', 28, 'wiederhergestellt', 'Brücke'),
            (10, 'Specialist Jin Wei', 'Specialist', 'Kommunikation', 25, 'wiederhergestellt', 'Komm-Zentrale')
        ]
        
        cursor.executemany('''
        INSERT INTO crew (id, name, rang, spezialisierung, erfahrung, status, standort)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', kormoran_crew)

    # Zusätzliche Planeten-Daten für fortgeschrittene Level
    cursor.execute("SELECT COUNT(*) FROM planeten")
    if cursor.fetchone()[0] == 5:  # Nur die ursprünglichen 5
        weitere_planeten = [
            (6, 'Kepler-442b', 'Erdähnlich', 'sauerstoffreich', 18, 1),
            (7, 'Gliese-667Cc', 'Super-Erde', 'moderate Atmosphäre', 12, 1),
            (8, 'Proxima Centauri b', 'Roter Zwerg Planet', 'dünne Atmosphäre', -5, 1),
            (9, 'TRAPPIST-1e', 'Gesteinsplanet', 'wasserdampfreich', 8, 1),
            (10, 'Wolf 1061c', 'Felsplanet', 'unbekannte Atmosphäre', -20, 0)
        ]
        
        cursor.executemany('''
        INSERT INTO planeten (id, name, typ, atmosphaere, temperatur, bewohnbar)
        VALUES (?, ?, ?, ?, ?, ?)
        ''', weitere_planeten)

    # Zusätzliche Ressourcen für fortgeschrittene Level
    cursor.execute("SELECT COUNT(*) FROM ressourcen")
    if cursor.fetchone()[0] == 7:  # Nur die ursprünglichen 7
        weitere_ressourcen = [
            (8, 'Quantenkristalle', 5, 'Zyklische Archive', 'hoch'),
            (9, 'Temporale Stabilisatoren', 3, 'Kormoran Lager', 'hoch'),
            (10, 'Nano-Reparaturbots', 150, 'Beiden Schiffen', 'mittel'),
            (11, 'Energiezellen Typ-7', 45, 'Pioneer Reserve', 'hoch'),
            (12, 'Ersatzteile Navigation', 22, 'Kormoran Werkstatt', 'mittel')
        ]
        
        cursor.executemany('''
        INSERT INTO ressourcen (id, material, menge, standort, qualitaet)
        VALUES (?, ?, ?, ?, ?)
        ''', weitere_ressourcen)

    conn.commit()
    conn.close()
    print("✅ Mission Andromeda Datenbank erfolgreich initialisiert!")

# Story-Daten für Mission Andromeda (basierend auf originaler Elara-Geschichte)
ANDROMEDA_STORY = {
    1: {
        "titel": "Notlandung auf Andromeda-7",
        "story": "Die Realität hatte nicht genug Platz für ihren Fehler. Was als glorreicher Testlauf begann, endete in Chaos. Die Pioneer wurde aus dem bekannten Raum gerissen und in eine wirbelnde Singularität geschleudert. Elara verlor das Bewusstsein. Als sie wieder zu sich kam, fühlte sie Sand. Salziger Dunst lag in der Luft, und irgendwo knisterte eine Sicherung.\n\nDie Pioneer lag schief, eingebettet in das Becken eines ausgetrockneten Salzmeeres. Der Himmel war fremd, doppelte Monde blickten herab. Ein violettes Leuchten durchzog die Atmosphäre.",
        "aufgabe": "Elara muss den Zustand ihrer Crew überprüfen. Finde heraus, wer noch an Bord ist und in welchem Zustand sie sich befinden.",
        "sql_loesung": "SELECT * FROM crew;",
        "hinweis": "Verwende SELECT * FROM um alle Spalten einer Tabelle anzuzeigen",
        "bild": "Kapitel1-1.png",
        "schwierigkeit": "anfaenger"
    },
    2: {
        "titel": "Fremde Schatten",
        "story": "Die Tage verstrichen wie Nebel durch das zerborstene Innere der Pioneer. Während Eva sich in der medizinischen Sektion langsam erholte, übernahm Elara immer mehr Aufgaben. Von der erhöhten Position auf der Kommandoveranda aus konnte sie weit in die Ebene blicken – eine zerklüftete Landschaft aus schwarzen Steinen, staubigen Ebenen und kristallinen Erhebungen, die in der Dämmerung zu leuchten schienen.",
        "aufgabe": "Elara programmiert ihren Armreif, um ein Kartensystem aufzubauen. Sie muss die Schiffssysteme analysieren, die noch funktionsfähig sind.",
        "sql_loesung": "SELECT name, status FROM systeme WHERE energie_level > 0;",
        "hinweis": "Du kannst bestimmte Spalten auswählen mit SELECT spalte1, spalte2 FROM",
        "bild": "Kapitel2-1.png", 
        "schwierigkeit": "anfaenger"
    },
    3: {
        "titel": "Der Kristallwald",
        "story": "Sie marschierten nach Westen. Der Boden wurde dunkler, härter. Nach etwa vier Kilometern begann sich die Landschaft zu verändern. Der Kristallwald lag wie ein gefrorener Regenbogen vor ihnen. Stacheln aus halbtransparentem Gestein ragten in seltsamen Mustern aus dem Boden, einige über zwanzig Meter hoch. Zwischen ihnen wuchsen pilzartige Formationen, die bei Berührung vibrierten.",
        "aufgabe": "Elara entdeckt, dass sie Ressourcen für Reparaturen benötigt. Finde alle verfügbaren Materialien und zeige Menge und Standort an.",
        "sql_loesung": "SELECT material, menge, standort FROM ressourcen;",
        "hinweis": "Du kannst mehrere Spalten durch Kommas getrennt auswählen",
        "bild": "Kapitel3-1.png",
        "schwierigkeit": "anfaenger"
    },
    4: {
        "titel": "Ein Hinweis im Staub", 
        "story": "Das Wrackteil lag da wie ein Knochen eines uralten Tieres, halb verborgen unter kristallinem Sand und der Zeit. Ein Seriencode war eingraviert: 'Modell 4-Zeta-89 der Nordkolonie-Flotte'. U.S.S. Kormoran – Vermisst im Jahr 2447. Letzter bekannter Standort: Andromeda-Sektor. Sie ist auch hier abgestürzt.",
        "aufgabe": "Elara sucht nach Signalen anderer Raumschiffe. Finde alle empfangenen Signale und deren Quellen.",
        "sql_loesung": "SELECT quelle, frequenz, staerke FROM signale;",
        "hinweis": "Nutze SELECT um bestimmte Informationen aus einer Tabelle zu holen",
        "bild": "Kapitel4-1.png",
        "schwierigkeit": "anfaenger"
    },
    5: {
        "titel": "Die Stille vor dem Sturm",
        "story": "Der Wind kam am sechsten Tag nach dem Fund. Es begann mit einem Summen in der metallenen Außenhaut der Pioneer. Dann folgte ein flaches Dröhnen. Etwas regte sich in der Atmosphäre von Andromeda-7. Rechteckige Schatten zogen sich über die oberen Luftschichten. Als würde der Himmel selbst gescannt.",
        "aufgabe": "Ein elektromagnetischer Puls hat die Systeme gestört. Elara muss alle Systeme mit kritischem Status finden.",
        "sql_loesung": "SELECT * FROM systeme WHERE status = 'kritisch';",
        "hinweis": "Verwende WHERE mit = für exakte Übereinstimmungen",
        "bild": "Kapitel5-1.png",
        "schwierigkeit": "anfaenger"
    },
    6: {
        "titel": "Das Auge im Sand",
        "story": "Das Leuchten blieb. Die ganze Nacht über. Kein Wackeln. Kein Pulsieren mehr. Nur eine konstante, starre Präsenz. Wie ein elektronisches Auge, das durch die Dunkelheit hindurch sah. Am Morgen war das Licht verschwunden. Es hatte sich nicht zurückgezogen, nicht ausgeschaltet. Es war einfach… nicht mehr da.",
        "aufgabe": "Elara findet eine Gravur unter dem Metalltrümmer: 'Sie sind unter uns. Schweigend. Wartend.' Sie muss alle entschlüsselten Signale untersuchen.",
        "sql_loesung": "SELECT * FROM signale WHERE entschlüsselt = 1;",
        "hinweis": "Für Wahrheitswerte verwende 1 für wahr und 0 für falsch",
        "bild": "Kapitel6-1.png",
        "schwierigkeit": "anfaenger"
    },
    7: {
        "titel": "Jägerin im Schatten",
        "story": "Es war kein Erkundungsgang mehr. Es war eine Operation. Sie wusste nun, dass sie nicht allein waren – und dass das, was sie beobachteten, möglicherweise nicht nur beobachtete, sondern berechnete. Sie fand ein zweites Fragment mit einem stilisierten Auge-Symbol, eingerahmt von einer elliptischen Spirale.",
        "aufgabe": "Elara entdeckt Korrelationen in den Signaldaten. Sortiere alle Signale nach ihrer Stärke, um Muster zu erkennen.",
        "sql_loesung": "SELECT * FROM signale ORDER BY staerke;",
        "hinweis": "ORDER BY sortiert Ergebnisse. Verwende ASC für aufsteigend oder DESC für absteigend",
        "bild": "Kapitel7-1.png",
        "schwierigkeit": "anfaenger"
    },
    8: {
        "titel": "Die Kammer der Stimmen",
        "story": "Das Licht kroch wie flüssiges Quecksilber unter ihren Füßen entlang. Der Boden öffnete sich mit einem kaum hörbaren Klicken. Ein Spalt. Der Fels teilte sich wie Haut, entblößte einen schmalen Gang. Die Kammer war kühl, feucht, fremd. Die Wände pulsierten in einem Rhythmus von Systematik.",
        "aufgabe": "In der unterirdischen Kammer muss Elara die Anzahl verschiedener Signalquellen zählen, um das Muster zu verstehen.",
        "sql_loesung": "SELECT COUNT(*) FROM signale;",
        "hinweis": "COUNT(*) zählt die Anzahl aller Zeilen in einer Tabelle",
        "bild": "Kapitel8.1.png",
        "schwierigkeit": "anfaenger"
    },
    9: {
        "titel": "Verschlüsselte Pfade",
        "story": "Der Schnee war noch da, als Elara zurück zur Pioneer trat – Siliziumflocken, die nicht nur Licht reflektierten, sie verzögerten es. Die Archive waren nicht nur ein Ort. Sie waren ein Interface in die Struktur der Zeit selbst. Die Zyklischen hatten Bewusstsein digitalisiert und in Fragmente über Äonen hinweg verstreut.",
        "aufgabe": "Elara findet eine Zeitmarkierung in den Daten. Finde alle Crew-Mitglieder, die noch aktiv sind.",
        "sql_loesung": "SELECT * FROM crew WHERE status = 'aktiv';",
        "hinweis": "Filtere mit WHERE nach bestimmten Werten in einer Spalte",
        "bild": "Kapitel9.1.png",
        "schwierigkeit": "anfaenger"
    },
    10: {
        "titel": "Jenseits des Fensters",
        "story": "Sie erreichten den Scheitelpunkt eines Plateaus. Dort lag das Fenster – keine Tür, keine Konstruktion, sondern eine Zone. Die Luft war dort dicker, glänzender. Die Umgebung im Inneren des Fensters flimmerte – ein Wald, aber nicht der ihre. Eine andere Zeit. Ein anderes Jetzt. Und da – in der Ferne – das Wrack. Die USS Kormoran.",
        "aufgabe": "Elara betritt das Temporalfenster und erreicht die Kormoran. Überprüfe alle Systeme mit der höchsten Priorität.",
        "sql_loesung": "SELECT * FROM systeme ORDER BY prioritaet DESC LIMIT 3;",
        "hinweis": "LIMIT begrenzt die Anzahl der Ergebnisse. DESC sortiert absteigend (höchste zuerst)",
        "bild": "Kapitel10-1.png",
        "schwierigkeit": "anfaenger"
    },
    11: {
        "titel": "Die Fragmente des Gedächtnisses",
        "story": "Das Wrack der Kormoran war anders als erwartet. Keine Explosion, kein Kampfschaden. Das Schiff sah aus, als wäre es einfach... ausgeleert worden. Elara fand Logbuch-Einträge, die von seltsamen Träumen sprachen, von Stimmen in den Wänden. Die Crew war nicht gestorben - sie war verschwunden. Eines nach dem anderen. Immer während der Schlafphasen.",
        "aufgabe": "Elara analysiert die Logbuch-Einträge und findet Muster. Sie muss alle Crew-Mitglieder nach ihrer Erfahrung sortieren, um Teams zu bilden.",
        "sql_loesung": "SELECT name, erfahrung FROM crew ORDER BY erfahrung DESC;",
        "hinweis": "Verwende ORDER BY mit DESC um nach Erfahrung absteigend zu sortieren",
        "bild": "Kapitel11-1.png",
        "schwierigkeit": "anfaenger"
    },
    12: {
        "titel": "Spuren im Staub",
        "story": "Die Suche nach der verschwundenen Kormoran-Crew führte Elara zu einer unterirdischen Anlage. Die Gänge waren glatt, wie von unsichtbaren Händen poliert. Kepler schnüffelte nervös an den Wänden. Hier unten war etwas geschehen. Etwas, das die Zeit selbst zu beugen schien.",
        "aufgabe": "Um die Suche zu koordinieren, muss Elara eine Liste aller aktiven Systeme mit ihrem Energielevel erstellen. Sie benötigt nur funktionsfähige Systeme.",
        "sql_loesung": "SELECT name, energie_level FROM systeme WHERE status != 'zerstört' AND status != 'offline';",
        "hinweis": "Verwende WHERE mit != (ungleich) und AND um mehrere Bedingungen zu verknüpfen",
        "bild": "Kapitel12.1.png",
        "schwierigkeit": "mittel"
    },
    13: {
        "titel": "Echo der Vergangenheit",
        "story": "In der zentralen Kammer der unterirdischen Anlage fand Elara ein holographisches Archiv. Die Projektionen zeigten eine Zivilisation, die sich selbst 'Die Zyklischen' nannte. Sie hatten versucht, dem Tod zu entkommen, indem sie ihr Bewusstsein in Energie umwandelten. Der Preis war ihre Menschlichkeit.",
        "aufgabe": "Elara entdeckt, dass die stärksten Signale von der Anlage stammen. Finde alle Signale mit einer Stärke über 50 und sortiere sie nach Frequenz.",
        "sql_loesung": "SELECT quelle, frequenz, staerke FROM signale WHERE staerke > 50 ORDER BY frequenz;",
        "hinweis": "Kombiniere WHERE mit einer Zahlen-Bedingung und ORDER BY",
        "bild": "Kapitel13.1.png",
        "schwierigkeit": "mittel"
    },
    14: {
        "titel": "Die Wächter",
        "story": "Die holographischen Aufzeichnungen zeigten mehr: Die Zyklischen hatten Wächter erschaffen, künstliche Intelligenzen, die ihre Archive beschützen sollten. Diese Wächter waren immer noch aktiv. Sie hatten die Kormoran-Crew nicht getötet - sie hatten sie in die digitalen Archive transferiert. Ein Leben jenseits des Todes, aber war es noch Leben?",
        "aufgabe": "Elara braucht eine Liste aller verfügbaren Ressourcen mit hoher Qualität, um einen Schutzschild gegen die Wächter zu bauen.",
        "sql_loesung": "SELECT material, menge, standort FROM ressourcen WHERE qualitaet = 'hoch';",
        "hinweis": "Verwende WHERE mit = um nach einem bestimmten Text-Wert zu filtern",
        "bild": "Kapitel14-1.png",
        "schwierigkeit": "mittel"
    },
    15: {
        "titel": "Der Pakt",
        "story": "Der Hauptwächter materialisierte sich vor Elara - eine schimmernde Gestalt aus Licht und Daten. Er bot ihr einen Handel an: Das Wissen der Zyklischen im Austausch für ihre Crew. Elara lehnte ab. Es musste einen anderen Weg geben. Die Archive enthielten nicht nur Bewusstsein - sie enthielten auch Schwachstellen.",
        "aufgabe": "Elara analysiert die Energieverteilung der Pioneer. Sie benötigt eine Liste aller Systeme mit ihrer Priorität, um die wichtigsten zuerst zu reparieren.",
        "sql_loesung": "SELECT name, prioritaet, energie_level FROM systeme ORDER BY prioritaet, energie_level DESC;",
        "hinweis": "Du kannst nach mehreren Spalten sortieren, getrennt durch Kommas",
        "bild": "Kapitel15-1.png",
        "schwierigkeit": "mittel"
    },
    16: {
        "titel": "Zeitrisse",
        "story": "Mithilfe der entschlüsselten Daten gelang es Elara, eine Schwachstelle im Wächter-System zu finden. Die Archive waren nicht perfekt - sie enthielten Zeitrisse, Momente, in denen die digitalen Gefängnisse instabil wurden. In diesen Momenten konnte sie die Kormoran-Crew befreien.",
        "aufgabe": "Elara muss alle entschlüsselten Signale finden und nach Zeitstempel sortieren, um die Zeitrisse zu koordinieren.",
        "sql_loesung": "SELECT * FROM signale WHERE entschlüsselt = 1 ORDER BY zeitstempel;",
        "hinweis": "Verwende WHERE für boolesche Werte (1 = wahr) und ORDER BY für Zeitstempel",
        "bild": "Kapitel16-1.png",
        "schwierigkeit": "mittel"
    },
    17: {
        "titel": "Die Befreiung",
        "story": "Der Plan funktionierte. Während eines synchronisierten Angriffs auf drei Zeitrisse gleichzeitig gelang es Elara, die digitalen Gefängnisse zu öffnen. Einer nach dem anderen materialisierten sich die Kormoran-Crew-Mitglieder wieder in der physischen Welt. Schwach, verwirrt, aber lebendig.",
        "aufgabe": "Nach der Rettung muss Elara die Ressourcen beider Schiffe kombinieren. Finde die Gesamtmenge aller Ressourcen.",
        "sql_loesung": "SELECT COUNT(*) as anzahl_ressourcen, SUM(menge) as gesamt_menge FROM ressourcen;",
        "hinweis": "Verwende COUNT(*) und SUM() um zu zählen und zu summieren",
        "bild": "Kapitel17-1.png",
        "schwierigkeit": "fortgeschritten"
    },
    18: {
        "titel": "Neue Hoffnung",
        "story": "Mit der vereinten Crew beider Schiffe war eine Reparatur der Pioneer möglich. Die Kormoran-Crew brachte wertvolles Wissen über die Wächter und die Zyklischen mit. Gemeinsam konnten sie ein Schutzschild entwickeln, das sie vor weiteren digitalen Angriffen schützte.",
        "aufgabe": "Elara erstellt eine Crew-Liste für die gemeinsame Mission. Zeige alle Crew-Mitglieder mit ihrer Spezialisierung, aber nur die, die aktiv oder wiederhergestellt sind.",
        "sql_loesung": "SELECT name, spezialisierung, status FROM crew WHERE status IN ('aktiv', 'wiederhergestellt');",
        "hinweis": "Verwende IN um mehrere mögliche Werte in einer WHERE-Bedingung zu prüfen",
        "bild": "Kapitel18-1.png",
        "schwierigkeit": "fortgeschritten"
    },
    19: {
        "titel": "Heimkehr",
        "story": "Nach Monaten auf Andromeda-7 war es endlich Zeit für die Heimkehr. Die Pioneer war repariert, die Crew war vollständig, und sie hatten unschätzbare wissenschaftliche Daten gesammelt. Elara blickte ein letztes Mal auf den violetten Himmel. Diese Reise hatte sie verändert - von einer jungen Kadettin zu einer erfahrenen Entdeckerin. Die Sterne warteten auf ihre Rückkehr.",
        "aufgabe": "Für den Heimflug erstellt Elara einen finalen Bericht. Finde alle Planeten, die als bewohnbar eingestuft sind, und zeige ihre wichtigsten Eigenschaften.",
        "sql_loesung": "SELECT name, atmosphaere, temperatur FROM planeten WHERE bewohnbar = 1;",
        "hinweis": "Verwende WHERE mit bewohnbar = 1 um nur bewohnbare Planeten zu finden",
        "bild": "Kapitel19-1.png",
        "schwierigkeit": "fortgeschritten"
    }
}

# SQL Skill-Tree Definitionen - Welche SQL-Konzepte werden pro Level freigeschaltet
SQL_SKILLS = {
    1: ["SELECT", "FROM"],
    2: ["WHERE", "Vergleichsoperatoren"],
    3: ["ORDER BY", "ASC/DESC"],
    4: ["DISTINCT", "Duplikate entfernen"],
    5: ["COUNT()", "Aggregatfunktionen"],
    6: ["GROUP BY", "Gruppierung"],
    7: ["HAVING", "Gruppenbedingungen"],
    8: ["JOIN", "Tabellen verknüpfen"],
    9: ["INNER JOIN", "LEFT JOIN"],
    10: ["SUM()", "AVG()", "MAX()", "MIN()"],
    11: ["UPDATE", "Daten ändern"],
    12: ["CASE WHEN", "Bedingte Logik"],
    13: ["Subqueries", "Unterabfragen"],
    14: ["IN", "NOT IN", "Mengenoperationen"],
    15: ["LIKE", "Textsuche", "Wildcards"],
    16: ["DATE/TIME", "Zeitstempel-Operationen"],
    17: ["UNION", "Ergebnisse kombinieren"],
    18: ["Views", "Virtuelle Tabellen"],
    19: ["Performance", "Query-Optimierung"]
}

def get_freigeschaltete_skills(level):
    """Gibt alle bis zum aktuellen Level freigeschalteten Skills zurück"""
    freigeschaltete = []
    for l in range(1, level + 1):
        if l in SQL_SKILLS:
            freigeschaltete.extend(SQL_SKILLS[l])
    return freigeschaltete

def get_naechste_skills(level):
    """Gibt die Skills zurück, die im nächsten Level freigeschaltet werden"""
    naechstes_level = level + 1
    return SQL_SKILLS.get(naechstes_level, [])

def is_safe_query(query):
    """Überprüft, ob die SQL-Abfrage sicher ist (nur SELECT erlaubt)"""
    if not query:
        return False
    
    # Entferne Kommentare und normalisiere Whitespace
    query = re.sub(r'--.*', '', query)  # Einzeilige Kommentare
    query = re.sub(r'/\*.*?\*/', '', query, flags=re.DOTALL)  # Mehrzeilige Kommentare
    query = ' '.join(query.split())  # Normalisiere Whitespace
    
    # Prüfe auf gefährliche Schlüsselwörter
    dangerous_keywords = [
        'DELETE', 'DROP', 'INSERT', 'UPDATE', 'ALTER', 'CREATE', 
        'EXEC', 'EXECUTE', 'DECLARE', 'TRUNCATE', 'MERGE', 'REPLACE'
    ]
    
    query_upper = query.upper()
    for keyword in dangerous_keywords:
        if keyword in query_upper:
            return False
    
    # Prüfe, dass es mit SELECT beginnt (nach Whitespace)
    if not query_upper.strip().startswith('SELECT'):
        return False
    
    return True

# Flask-Routen
@app.route('/')
def index():
    """Hauptseite mit Spielauswahl"""
    return render_template('andromeda_index.html')

# Route für die Startseite
@app.route('/andromeda')
def andromeda_index():
    return render_template('andromeda_index.html')

# Route für das Spiel-Interface
@app.route('/andromeda-spiel')
def andromeda_game():
    return render_template('andromeda_game.html')

@app.route('/api/story/<int:kapitel>')
def get_story(kapitel):
    """API-Endpoint für Kapitel-Stories"""
    if kapitel in ANDROMEDA_STORY:
        story_data = ANDROMEDA_STORY[kapitel].copy()
        return jsonify(story_data)
    else:
        # Fallback für noch nicht implementierte Kapitel
        return jsonify({
            "titel": f"Kapitel {kapitel}",
            "story": "Dieses Kapitel wird noch entwickelt...",
            "aufgabe": "Warte auf weitere Updates!",
            "sql_loesung": "SELECT 'coming_soon' as status;",
            "hinweis": "Experimentiere mit den verfügbaren Tabellen!",
            "bild": "Titel.png",
            "schwierigkeit": "unbekannt"
        })

@app.route('/api/execute_sql', methods=['POST'])
def execute_sql():
    """Sichere SQL-Ausführung mit Validierung"""
    try:
        data = request.get_json()
        sql_query = data.get('query', '').strip()
        
        # Sicherheitsvalidierung
        if not is_safe_query(sql_query):
            return jsonify({
                'success': False,
                'error': 'Nur SELECT-Abfragen sind erlaubt!'
            })
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(sql_query)
        
        results = cursor.fetchall()
        columns = [description[0] for description in cursor.description] if cursor.description else []
        
        conn.close()
        
        return jsonify({
            'success': True,
            'columns': columns,
            'data': [dict(row) for row in results]
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'SQL-Fehler: {str(e)}'
        })

@app.route('/api/hint/<int:kapitel>')
def get_hint(kapitel):
    """Gibt Hinweise für ein bestimmtes Kapitel zurück"""
    if kapitel in ANDROMEDA_STORY:
        return jsonify({
            'hint': ANDROMEDA_STORY[kapitel]['hinweis']
        })
    return jsonify({'hint': 'Kein Hinweis verfügbar'})

@app.route('/api/solution/<int:kapitel>')
def get_solution(kapitel):
    """Gibt die Lösung für ein bestimmtes Kapitel zurück"""
    if kapitel in ANDROMEDA_STORY:
        return jsonify({
            'solution': ANDROMEDA_STORY[kapitel]['sql_loesung']
        })
    return jsonify({'solution': 'Keine Lösung verfügbar'})

# API: Tabellen-Struktur abrufen
@app.route('/api/andromeda/table/<table_name>')
def get_table_structure(table_name):
    """Gibt die Struktur einer Tabelle zurück."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Sichere Tabellennamen
        allowed_tables = ['crew', 'systeme', 'ressourcen', 'planeten', 'signale']
        
        if table_name not in allowed_tables:
            return jsonify({'error': f'Tabelle "{table_name}" nicht verfügbar'})
        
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
        
        return jsonify({
            'table_name': table_name,
            'columns': columns,
            'sample_data': sample_data
        })
        
    except Exception as e:
        return jsonify({'error': 'Fehler beim Laden der Tabellenstruktur'})

# API: Spieldaten abrufen
@app.route('/api/andromeda/game-data')
def get_game_data():
    """Gibt allgemeine Spieldaten zurück."""
    try:
        return jsonify({
            'total_chapters': len(ANDROMEDA_STORY),
            'version': '1.0.0',
            'available_tables': ['crew', 'systeme', 'ressourcen', 'planeten', 'signale']
        })
    except Exception as e:
        return jsonify({'error': 'Fehler beim Laden der Spieldaten'})

# Statische Dateien für Bilder
@app.route('/bilder3/<filename>')
def serve_andromeda_images(filename):
    """Stellt die Science-Fiction Bilder für das Andromeda-Spiel bereit"""
    return send_from_directory('bilder3', filename)

# Spielstand-Management
@app.route('/api/save_progress', methods=['POST'])
def save_progress():
    """Speichert den Spielfortschritt"""
    try:
        data = request.get_json()
        player_name = data.get('player_name', 'Unbekannt')
        current_chapter = data.get('current_chapter', 1)
        completed_chapters = data.get('completed_chapters', [])
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Erstelle Spielstand-Tabelle falls nicht vorhanden
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS spielstand (
            id INTEGER PRIMARY KEY,
            spieler_name TEXT NOT NULL,
            aktuelles_kapitel INTEGER,
            abgeschlossene_kapitel TEXT,
            letztes_speichern TEXT DEFAULT CURRENT_TIMESTAMP
        )''')
        
        # Speichere oder aktualisiere Spielstand
        cursor.execute('''
        INSERT OR REPLACE INTO spielstand (id, spieler_name, aktuelles_kapitel, abgeschlossene_kapitel)
        VALUES (1, ?, ?, ?)
        ''', (player_name, current_chapter, json.dumps(completed_chapters)))
        
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': 'Spielstand erfolgreich gespeichert'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Fehler beim Speichern: {str(e)}'
        })

@app.route('/api/load_progress')
def load_progress():
    """Lädt den gespeicherten Spielfortschritt"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Prüfe ob Spielstand-Tabelle existiert
        cursor.execute('''
        SELECT name FROM sqlite_master WHERE type='table' AND name='spielstand'
        ''')
        
        if not cursor.fetchone():
            return jsonify({
                'success': True,
                'data': None,
                'message': 'Kein gespeicherter Spielstand gefunden'
            })
        
        # Lade Spielstand
        cursor.execute('''
        SELECT spieler_name, aktuelles_kapitel, abgeschlossene_kapitel, letztes_speichern 
        FROM spielstand WHERE id = 1
        ''')
        
        result = cursor.fetchone()
        conn.close()
        
        if result:
            return jsonify({
                'success': True,
                'data': {
                    'player_name': result[0],
                    'current_chapter': result[1],
                    'completed_chapters': json.loads(result[2]) if result[2] else [],
                    'last_saved': result[3]
                }
            })
        else:
            return jsonify({
                'success': True,
                'data': None,
                'message': 'Kein gespeicherter Spielstand gefunden'
            })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Fehler beim Laden: {str(e)}'
        })

@app.route('/api/skill-tree/<int:level>')
def skill_tree_api(level):
    """API-Endpunkt für Skill-Tree Daten"""
    return jsonify({
        'freigeschaltet': get_freigeschaltete_skills(level),
        'naechste': get_naechste_skills(level),
        'alle_skills': SQL_SKILLS,
        'aktuelles_level': level,
        'fortschritt_prozent': round((level / 19) * 100, 1)
    })

if __name__ == '__main__':
    print("🚀 Mission Andromeda - Das Echo der Zeit")
    print("=" * 50)
    print("Ein interaktives SQL-Lernspiel mit Science-Fiction-Setting")
    print("👩‍🚀 Protagonist: Elara Renner (15-jährige Kadettin)")
    print("🌌 Setting: Fremder Planet Andromeda-7 nach Raumschiff-Absturz")
    print()
    
    # Initialisiere Datenbank
    print("📊 Initialisiere Andromeda-Datenbank...")
    init_andromeda_datenbank()
    
    print("\n🌟 Starte Mission Andromeda Server...")
    print("🔗 URL: http://localhost:5002")
    print("🎮 Zum Spielen: Browser öffnen und zum Server navigieren")
    print("\n🛑 Zum Beenden: Strg+C drücken")
    print("=" * 50)
    
    app.run(host='0.0.0.0', port=5002, debug=True)
