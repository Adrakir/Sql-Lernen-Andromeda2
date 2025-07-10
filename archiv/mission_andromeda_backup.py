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
            (2, 'Captain Eva Rostova', 'Kapitänin', 'Kommando', 45, 'verletzt', 'Krankenstation'),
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
        "bild": "Bild1.png",
        "schwierigkeit": "anfaenger"
    },
    2: {
        "titel": "Fremde Schatten",
        "story": "Die Tage verstrichen wie Nebel durch das zerborstene Innere der Pioneer. Während Eva sich in der medizinischen Sektion langsam erholte, übernahm Elara immer mehr Aufgaben. Von der erhöhten Position auf der Kommandoveranda aus konnte sie weit in die Ebene blicken – eine zerklüftete Landschaft aus schwarzen Steinen, staubigen Ebenen und kristallinen Erhebungen, die in der Dämmerung zu leuchten schienen.",
        "aufgabe": "Elara programmiert ihren Armreif, um ein Kartensystem aufzubauen. Sie muss die Schiffssysteme analysieren, die noch funktionsfähig sind.",
        "sql_loesung": "SELECT name, status FROM systeme WHERE energie_level > 0;",
        "hinweis": "Du kannst bestimmte Spalten auswählen mit SELECT spalte1, spalte2 FROM",
        "bild": "Bild2.png", 
        "schwierigkeit": "anfaenger"
    },
    3: {
        "titel": "Der Kristallwald",
        "story": "Sie marschierten nach Westen. Der Boden wurde dunkler, härter. Nach etwa vier Kilometern begann sich die Landschaft zu verändern. Der Kristallwald lag wie ein gefrorener Regenbogen vor ihnen. Stacheln aus halbtransparentem Gestein ragten in seltsamen Mustern aus dem Boden, einige über zwanzig Meter hoch. Zwischen ihnen wuchsen pilzartige Formationen, die bei Berührung vibrierten.",
        "aufgabe": "Elara entdeckt, dass sie Ressourcen für Reparaturen benötigt. Finde alle verfügbaren Materialien und zeige Menge und Standort an.",
        "sql_loesung": "SELECT material, menge, standort FROM ressourcen;",
        "hinweis": "Du kannst mehrere Spalten durch Kommas getrennt auswählen",
        "bild": "Bild3.png",
        "schwierigkeit": "anfaenger"
    },
    4: {
        "titel": "Ein Hinweis im Staub", 
        "story": "Das Wrackteil lag da wie ein Knochen eines uralten Tieres, halb verborgen unter kristallinem Sand und der Zeit. Ein Seriencode war eingraviert: 'Modell 4-Zeta-89 der Nordkolonie-Flotte'. U.S.S. Kormoran – Vermisst im Jahr 2447. Letzter bekannter Standort: Andromeda-Sektor. Sie ist auch hier abgestürzt.",
        "aufgabe": "Elara sucht nach Signalen anderer Raumschiffe. Finde alle empfangenen Signale und deren Quellen.",
        "sql_loesung": "SELECT quelle, frequenz, staerke FROM signale;",
        "hinweis": "Nutze SELECT um bestimmte Informationen aus einer Tabelle zu holen",
        "bild": "Bild4.png",
        "schwierigkeit": "anfaenger"
    },
    5: {
        "titel": "Die Stille vor dem Sturm",
        "story": "Der Wind kam am sechsten Tag nach dem Fund. Es begann mit einem Summen in der metallenen Außenhaut der Pioneer. Dann folgte ein flaches Dröhnen. Etwas regte sich in der Atmosphäre von Andromeda-7. Rechteckige Schatten zogen sich über die oberen Luftschichten. Als würde der Himmel selbst gescannt.",
        "aufgabe": "Ein elektromagnetischer Puls hat die Systeme gestört. Elara muss alle Systeme mit kritischem Status finden.",
        "sql_loesung": "SELECT * FROM systeme WHERE status = 'kritisch';",
        "hinweis": "Verwende WHERE mit = für exakte Übereinstimmungen",
        "bild": "Bild5.png",
        "schwierigkeit": "anfaenger"
    },
    6: {
        "titel": "Das Auge im Sand",
        "story": "Das Leuchten blieb. Die ganze Nacht über. Kein Wackeln. Kein Pulsieren mehr. Nur eine konstante, starre Präsenz. Wie ein elektronisches Auge, das durch die Dunkelheit hindurch sah. Am Morgen war das Licht verschwunden. Es hatte sich nicht zurückgezogen, nicht ausgeschaltet. Es war einfach… nicht mehr da.",
        "aufgabe": "Elara findet eine Gravur unter dem Metalltrümmer: 'Sie sind unter uns. Schweigend. Wartend.' Sie muss alle entschlüsselten Signale untersuchen.",
        "sql_loesung": "SELECT * FROM signale WHERE entschlüsselt = 1;",
        "hinweis": "Für Wahrheitswerte verwende 1 für wahr und 0 für falsch",
        "bild": "Bild6.png",
        "schwierigkeit": "anfaenger"
    },
    7: {
        "titel": "Jägerin im Schatten",
        "story": "Es war kein Erkundungsgang mehr. Es war eine Operation. Sie wusste nun, dass sie nicht allein waren – und dass das, was sie beobachteten, möglicherweise nicht nur beobachtete, sondern berechnete. Sie fand ein zweites Fragment mit einem stilisierten Auge-Symbol, eingerahmt von einer elliptischen Spirale.",
        "aufgabe": "Elara entdeckt Korrelationen in den Signaldaten. Sortiere alle Signale nach ihrer Stärke, um Muster zu erkennen.",
        "sql_loesung": "SELECT * FROM signale ORDER BY staerke;",
        "hinweis": "ORDER BY sortiert Ergebnisse. Verwende ASC für aufsteigend oder DESC für absteigend",
        "bild": "Bild7.png",
        "schwierigkeit": "anfaenger"
    },
    8: {
        "titel": "Die Kammer der Stimmen",
        "story": "Das Licht kroch wie flüssiges Quecksilber unter ihren Füßen entlang. Der Boden öffnete sich mit einem kaum hörbaren Klicken. Ein Spalt. Der Fels teilte sich wie Haut, entblößte einen schmalen Gang. Die Kammer war kühl, feucht, fremd. Die Wände pulsierten in einem Rhythmus von Systematik.",
        "aufgabe": "In der unterirdischen Kammer muss Elara die Anzahl verschiedener Signalquellen zählen, um das Muster zu verstehen.",
        "sql_loesung": "SELECT COUNT(*) FROM signale;",
        "hinweis": "COUNT(*) zählt die Anzahl aller Zeilen in einer Tabelle",
        "bild": "Bild8.png",
        "schwierigkeit": "anfaenger"
    },
    9: {
        "titel": "Verschlüsselte Pfade",
        "story": "Der Schnee war noch da, als Elara zurück zur Pioneer trat – Siliziumflocken, die nicht nur Licht reflektierten, sie verzögerten es. Die Archive waren nicht nur ein Ort. Sie waren ein Interface in die Struktur der Zeit selbst. Die Zyklischen hatten Bewusstsein digitalisiert und in Fragmente über Äonen hinweg verstreut.",
        "aufgabe": "Elara findet eine Zeitmarkierung in den Daten. Finde alle Crew-Mitglieder, die noch aktiv sind.",
        "sql_loesung": "SELECT * FROM crew WHERE status = 'aktiv';",
        "hinweis": "Filtere mit WHERE nach bestimmten Werten in einer Spalte",
        "bild": "Bild9.png",
        "schwierigkeit": "anfaenger"
    },
    10: {
        "titel": "Jenseits des Fensters",
        "story": "Sie erreichten den Scheitelpunkt eines Plateaus. Dort lag das Fenster – keine Tür, keine Konstruktion, sondern eine Zone. Die Luft war dort dicker, glänzender. Die Umgebung im Inneren des Fensters flimmerte – ein Wald, aber nicht der ihre. Eine andere Zeit. Ein anderes Jetzt. Und da – in der Ferne – das Wrack. Die USS Kormoran.",
        "aufgabe": "Elara betritt das Temporalfenster und erreicht die Kormoran. Überprüfe alle Systeme mit der höchsten Priorität.",
        "sql_loesung": "SELECT * FROM systeme ORDER BY prioritaet DESC LIMIT 3;",
        "hinweis": "LIMIT begrenzt die Anzahl der Ergebnisse. DESC sortiert absteigend (höchste zuerst)",
        "bild": "Bild10.png",
        "schwierigkeit": "anfaenger"
    }
}
        "schwierigkeit": "leicht"
    },
    9: {
        "titel": "Teamwork",
        "story": "Captain Eva ist wieder bei Bewusstsein. Gemeinsam organisieren sie die Reparaturen effizienter. Sie teilen die Crew in Spezialisierungsgruppen auf.",
        "aufgabe": "Gruppiere die Crew nach ihren Spezialisierungen und zähle, wie viele in jedem Bereich arbeiten.",
        "sql_loesung": "SELECT spezialisierung, COUNT(*) FROM crew GROUP BY spezialisierung;",
        "hinweis": "GROUP BY gruppiert Daten, COUNT(*) zählt Einträge pro Gruppe",
        "bild": "elara_1.jpg",
        "schwierigkeit": "mittel"
    },
    10: {
        "titel": "Das Echo der Zeit",
        "story": "Elara hat es geschafft - die grundlegenden Systeme funktionieren wieder. Doch das ist erst der Anfang. Die Geheimnisse von Andromeda-7 und der USS Kormoran warten darauf, entdeckt zu werden. Ihre SQL-Fähigkeiten werden der Schlüssel zu allem sein.",
        "aufgabe": "Zeige alle Planeten an, die bewohnbar sind (bewohnbar = 1), sortiert nach Temperatur.",
        "sql_loesung": "SELECT * FROM planeten WHERE bewohnbar = 1 ORDER BY temperatur;",
        "hinweis": "ORDER BY sortiert Ergebnisse, standardmäßig aufsteigend",
        "bild": "weltraum_2.jpg",
        "schwierigkeit": "mittel"
    },
    11: {
        "titel": "Die lebende Chronik",
        "story": "Der Eingang zur Kormoran war breiter als erwartet. Kein Schleusentor, sondern ein geometrisches Portal, das sich bei Annäherung automatisch öffnete. In der Mitte: eine humanoide Figur. Sie schwebte etwa einen halben Meter über dem Boden. Der Körper war von transluzenter Struktur, als bestünde er aus Licht und Erinnerung.",
        "aufgabe": "Die lebende Chronik zeigt dir fragmentierte Speicherung der Besatzung. Analysiere alle Crew-Mitglieder und ihre Standorte.",
        "sql_loesung": "SELECT name, rang, standort FROM crew;",
        "hinweis": "Du kannst bestimmte Spalten mit SELECT auswählen",
        "bild": "Bild11.png",
        "schwierigkeit": "anfaenger"
    },
    12: {
        "titel": "Schatten aus Licht",
        "story": "Kaum hatte die Chronik gesprochen, begannen die Lichter der Kormoran zu flackern. Es war kein Stromausfall – es war ein Zittern, als ob das Schiff selbst einen Albtraum durchlebte. Die holografischen Datenströme zuckten wie verletzte Nerven. Ein Schleier aus Licht huschte über den Boden – keine klare Gestalt, aber mit Intention.",
        "aufgabe": "Die Schatten sind Datenreste ehemaliger Besatzung. Finde alle Crew-Mitglieder mit dem Status 'vermisst'.",
        "sql_loesung": "SELECT * FROM crew WHERE status = 'vermisst';",
        "hinweis": "Verwende WHERE um nach bestimmten Werten zu filtern",
        "bild": "Bild12.png",
        "schwierigkeit": "anfaenger"
    },
    13: {
        "titel": "Replikantenprotokoll", 
        "story": "Die Kormoran war ruhig. Zu ruhig. Nach der Rücknahme der Kontrolle durch Elara wirkte das gesamte Schiff wie in einem Schwebezustand. Die Schatten waren Datenreste, Teilidentitäten ehemaliger Besatzungsmitglieder, fehlerhaft gespeichert, im Loop. Und gefährlich.",
        "aufgabe": "Elara muss die Replikantenprozesse analysieren. Zähle alle Systeme und gruppiere sie nach ihrem Status.",
        "sql_loesung": "SELECT status, COUNT(*) FROM systeme GROUP BY status;",
        "hinweis": "GROUP BY gruppiert Daten, COUNT(*) zählt die Einträge pro Gruppe",
        "bild": "Bild13.png",
        "schwierigkeit": "anfaenger"
    },
    14: {
        "titel": "Der Namenlose Impuls",
        "story": "Die Frequenz des Signals wuchs. Es war kein Geräusch, das man hören konnte – es war eine Präsenz, die sich im Inneren der Knochen abzeichnete. Die Wände der Kormoran reagierten. Etwas versuchte, ihren Ursprung aus der Geschichte zu entfernen.",
        "aufgabe": "Ein fremder Impuls stört die Systeme. Finde alle Systeme mit Energie-Level unter 50.",
        "sql_loesung": "SELECT * FROM systeme WHERE energie_level < 50;",
        "hinweis": "Nutze WHERE mit < für 'kleiner als' Vergleiche",
        "bild": "Bild14.png", 
        "schwierigkeit": "anfaenger"
    },
    15: {
        "titel": "Der Rückstrom",
        "story": "Elara erwachte. Doch es war kein Erwachen aus Schlaf – es war das Hochfahren eines Bewusstseins in eine rekonstruierte Realität. Die Welt um sie war perfekt, steril, klinisch: das Hauptquartier der Raumakademie, exakt wie vor sieben Jahren. Aber niemand war da.",
        "aufgabe": "In der Simulation muss Elara ihre Identität wiederherstellen. Finde ihr Crew-Profil.",
        "sql_loesung": "SELECT * FROM crew WHERE name = 'Elara Renner';",
        "hinweis": "Verwende WHERE mit = für exakte Textsuche",
        "bild": "Bild15.png",
        "schwierigkeit": "anfaenger"
    },
    16: {
        "titel": "Die Schwelle der Wahl",
        "story": "Ein Puls ging durch die Welt, die Elara gerade noch kannte. Sie stand nun in einer Art Transitraum – nicht physisch, nicht digital, sondern irgendwo dazwischen. Um sie herum: Vektoren aus Licht, Fragmente von Alternativen. Jeder schwebte wie ein schillernder Kristall in der Luft.",
        "aufgabe": "Elara muss alle verfügbaren Ressourcen bewerten. Sortiere sie nach Qualität.",
        "sql_loesung": "SELECT * FROM ressourcen ORDER BY qualitaet;",
        "hinweis": "ORDER BY sortiert alphabetisch oder numerisch",
        "bild": "Bild16.png",
        "schwierigkeit": "anfaenger"
    },
    17: {
        "titel": "Das Erwachen der Zukunft",
        "story": "Die ersten Schritte in der neuen Welt fühlten sich an wie das Lösen eines Knotens. Der Kristallwald vor ihnen schien sich verändert zu haben. Er reagierte auf ihre Präsenz – Farben wandelten sich, Muster flossen über die Oberflächen wie eine visuelle Sprache.",
        "aufgabe": "Die neue Welt zeigt Potentiale. Finde alle Planeten, die bewohnbar sind.",
        "sql_loesung": "SELECT * FROM planeten WHERE bewohnbar = 1;",
        "hinweis": "Für Boolean-Werte verwende 1 für wahr, 0 für falsch",
        "bild": "Bild17.png",
        "schwierigkeit": "anfaenger"
    },
    18: {
        "titel": "Zyklus Null",
        "story": "Die Dunkelheit war strukturiert – voller Formen, die sich dem bloßen Auge entzogen. Ein Netzwerk aus Linien entfaltete sich wie ein neuronales Netz. Ein Fragment löste sich vom Knoten – in Form eines Kindes. Es sah Elara ähnlich. 'Ich bin die Entscheidung, die du nie getroffen hast.'",
        "aufgabe": "Im Ursprungsarray muss Elara alle alternativen Pfade verstehen. Zeige alle Signale mit ihrer Stärke.",
        "sql_loesung": "SELECT quelle, staerke FROM signale;",
        "hinweis": "Du kannst mehrere Spalten durch Kommas getrennt auswählen",
        "bild": "Bild18.png",
        "schwierigkeit": "anfaenger"
    },
    19: {
        "titel": "Die erste Zeile",
        "story": "Stille. Weit mehr als Abwesenheit von Klang – ein ursprüngliches Schweigen, in dem jede mögliche Realität Platz hatte. Die Welt war anders. Kein Echo früherer Systeme, keine Strukturen vergangener Zyklen. Es war eine Welt ohne Code – und doch vollständig durchdrungen davon.",
        "aufgabe": "Elara beginnt eine neue Chronik. Finde die 5 stärksten Signale als Grundlage.",
        "sql_loesung": "SELECT * FROM signale ORDER BY staerke DESC LIMIT 5;",
        "hinweis": "ORDER BY DESC sortiert absteigend, LIMIT begrenzt die Ergebnisse",
        "bild": "Bild19.png",
        "schwierigkeit": "anfaenger"
    },
    20: {
        "titel": "Missions-Zusammenfassung",
        "story": "Bevor ihr zur nächsten Phase übergeht, musst du eine vollständige Zusammenfassung der bisherigen Erkenntnisse erstellen.",
        "aufgabe": "Erstelle einen Bericht: Anzahl der entdeckten Planeten, Anzahl der Crew-Mitglieder und Anzahl der empfangenen Signale.",
        "sql_loesung": "SELECT (SELECT COUNT(*) FROM planeten) as planeten_anzahl, (SELECT COUNT(*) FROM crew) as crew_anzahl, (SELECT COUNT(*) FROM signale) as signale_anzahl;",
        "hinweis": "Verwende COUNT(*) für jede Tabelle separat oder nutze Subqueries.",
        "bild": "Bild20.png",
        "schwierigkeit": "mittel"
    },
    
    # Kapitel 21-30: Fortgeschrittene Analyse und Entdeckungen
    21: {
        "titel": "Lebenszeichen-Suche",
        "story": "Die Scans zeigen biologische Signaturen auf einem der Planeten. Du musst alle verfügbaren Daten über diesen Planeten sammeln.",
        "aufgabe": "Finde detaillierte Informationen über den Planeten mit dem Namen 'Kepler-442b'. Verwende JOIN um auch Signaldaten zu erhalten.",
        "sql_loesung": "SELECT * FROM planeten JOIN signale ON planeten.id = signale.id WHERE planeten.name = 'Kepler-442b';",
        "hinweis": "Verbinde die Tabellen planeten und signale über eine gemeinsame Spalte.",
        "bild": "Bild21.png",
        "schwierigkeit": "fortgeschritten"
    },
    22: {
        "titel": "Crew-Qualifikationen",
        "story": "Du musst Teams für verschiedene Außenmissionen zusammenstellen. Analysiere die Fähigkeiten der Crew-Mitglieder.",
        "aufgabe": "Zeige Name, Rang und Spezialisierung aller Crew-Mitglieder, die eine Erfahrung von mindestens 5 Jahren haben.",
        "sql_loesung": "SELECT name, rang, spezialisierung FROM crew WHERE alter >= 5;",
        "hinweis": "Verwende WHERE mit einer numerischen Bedingung für die Erfahrung.",
        "bild": "Bild22.png",
        "schwierigkeit": "fortgeschritten"
    },
    23: {
        "titel": "Ressourcen-Optimierung",
        "story": "Die Lagerkapazitäten sind begrenzt. Du musst die wertvollsten Ressourcen identifizieren und priorisieren.",
        "aufgabe": "Berechne den Gesamtwert aller Ressourcen (Menge × Wert pro Einheit) und sortiere nach Wert absteigend.",
        "sql_loesung": "SELECT material, menge * 10 as gesamtwert FROM ressourcen ORDER BY gesamtwert DESC;",
        "hinweis": "Verwende mathematische Operationen in SELECT und ORDER BY.",
        "bild": "Bild23.png",
        "schwierigkeit": "fortgeschritten"
    },
    24: {
        "titel": "Signal-Korrelation",
        "story": "Mehrere Signale scheinen vom gleichen Ursprung zu stammen. Du musst sie gruppieren und analysieren.",
        "aufgabe": "Gruppiere alle Signale nach ihrer Quelle und zeige die durchschnittliche Stärke pro Quelle.",
        "sql_loesung": "SELECT quelle, AVG(staerke) as durchschnittliche_staerke FROM signale GROUP BY quelle;",
        "hinweis": "Nutze GROUP BY für die Quelle und AVG() für den Durchschnitt.",
        "bild": "Bild24.png",
        "schwierigkeit": "fortgeschritten"
    },
    25: {
        "titel": "System-Performance",
        "story": "Die Schiffssysteme arbeiten unter verschiedenen Belastungen. Du musst ihre Effizienz analysieren.",
        "aufgabe": "Finde alle Systeme mit einer Effizienz unter 80% und zeige auch ihren Energieverbrauch an.",
        "sql_loesung": "SELECT * FROM systeme WHERE energie_level / 100 < 0.8;",
        "hinweis": "Kombiniere WHERE mit einer Prozent-Bedingung.",
        "bild": "Bild25.png",
        "schwierigkeit": "fortgeschritten"
    },
    26: {
        "titel": "Planetare Atmosphären",
        "story": "Die Atmosphärendaten zeigen interessante Variationen. Du musst die Zusammensetzung verschiedener Planeten vergleichen.",
        "aufgabe": "Zeige alle Planeten mit ihren Atmosphären-Daten, sortiert nach Sauerstoff-Gehalt (höchster zuerst).",
        "sql_loesung": "SELECT name, atmosphaere FROM planeten ORDER BY (CASE WHEN atmosphaere LIKE '%Sauerstoff%' THEN 1 ELSE 2 END);",
        "hinweis": "Sortiere nach einer spezifischen Spalte in absteigender Reihenfolge.",
        "bild": "Bild26.png",
        "schwierigkeit": "fortgeschritten"
    },
    27: {
        "titel": "Crew-Diversität",
        "story": "Für diplomatische Kontakte ist eine diverse Crew wichtig. Analysiere die Herkunft der Besatzung.",
        "aufgabe": "Zähle, wie viele Crew-Mitglieder von jedem Heimatplaneten stammen. Zeige nur Planeten mit mehr als einem Crew-Mitglied.",
        "sql_loesung": "SELECT heimatplanet, COUNT(*) FROM crew GROUP BY heimatplanet HAVING COUNT(*) > 1;",
        "hinweis": "Verwende GROUP BY, COUNT() und HAVING für die Filterung von Gruppen.",
        "bild": "Bild27.png",
        "schwierigkeit": "fortgeschritten"
    },
    28: {
        "titel": "Energieverbrauch-Analyse",
        "story": "Der Energieverbrauch der Systeme muss optimiert werden. Du musst Verbrauchsmuster identifizieren.",
        "aufgabe": "Berechne den durchschnittlichen Energieverbrauch aller Systeme und finde die, die über dem Durchschnitt liegen.",
        "sql_loesung": "SELECT * FROM systeme WHERE energie_level > (SELECT AVG(energie_level) FROM systeme);",
        "hinweis": "Nutze eine Subquery mit AVG() im WHERE-Teil.",
        "bild": "Bild28.png",
        "schwierigkeit": "fortgeschritten"
    },
    29: {
        "titel": "Signal-Triangulation",
        "story": "Durch die Analyse mehrerer Signale kannst du deren Ursprung genauer bestimmen. Die Daten müssen korreliert werden.",
        "aufgabe": "Finde alle Signalpaare von der gleichen Quelle, die innerhalb von 10 Minuten empfangen wurden.",
        "sql_loesung": "SELECT a.*, b.* FROM signale a, signale b WHERE a.quelle = b.quelle AND ABS(strftime('%s', a.zeitstempel) - strftime('%s', b.zeitstempel)) <= 600;",
        "hinweis": "Verwende SELF JOIN oder WHERE mit Zeitbereichs-Bedingungen.",
        "bild": "Bild29.png",
        "schwierigkeit": "fortgeschritten"
    },
    30: {
        "titel": "Missionsvorbereitung",
        "story": "Die Daten sind analysiert, die Crew ist bereit. Du musst die finale Checkliste für die erste Landung erstellen.",
        "aufgabe": "Erstelle einen Bericht mit: Dem besten Planeten (höchste Bewertung), dem erfahrensten Crew-Mitglied und der stärksten Energiequelle.",
        "sql_loesung": "SELECT (SELECT name FROM planeten ORDER BY bewertung DESC LIMIT 1) as bester_planet, (SELECT name FROM crew ORDER BY alter DESC LIMIT 1) as erfahrenstes_crew_mitglied, (SELECT material FROM ressourcen WHERE energie_level = (SELECT MAX(energie_level) FROM ressourcen)) as staerkste_energiequelle;",
        "hinweis": "Verwende mehrere SELECT-Statements oder UNION, um verschiedene Top-Ergebnisse zu kombinieren.",
        "bild": "Bild30.png",
        "schwierigkeit": "fortgeschritten"
    }
}

def is_safe_query(query):
    """Validiert SQL-Abfragen für sichere Ausführung im Lernspiel"""
    query = query.strip().upper()
    
    # Nur SELECT-Statements erlauben
    if not query.startswith('SELECT'):
        return False
    
    # Gefährliche Schlüsselwörter blockieren
    gefaehrliche_woerter = [
        'DROP', 'DELETE', 'INSERT', 'UPDATE', 'ALTER', 'CREATE',
        'TRUNCATE', 'EXEC', 'EXECUTE', 'PRAGMA', 'ATTACH'
    ]
    
    for wort in gefaehrliche_woerter:
        if wort in query:
            return False
    
    return True

# Flask Routes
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
            "bild": "elara_1.jpg",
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

if __name__ == '__main__':
    print("🚀 Mission Andromeda - Das Echo der Zeit")
    print("=" * 50)
    print("Ein interaktives SQL-Lernspiel für Schulkinder")
    print()
    
    # Initialisiere Datenbank
    print("📊 Initialisiere Andromeda-Datenbank...")
    init_andromeda_datenbank()
    
    print("\n🌟 Starte Mission Andromeda Server...")
    print("🔗 URL: http://localhost:5000")
    print("\n🛑 Zum Beenden: Strg+C drücken")
    print("=" * 50)
    
    app.run(host='0.0.0.0', port=5000, debug=True)
