#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SQL Adventure Game - Datenbank Setup
Erstellt eine SQLite-Datenbank mit allen Tabellen für das Spiel
"""

import sqlite3
import os

def create_game_database():
    """Erstellt die Spiel-Datenbank mit allen notwendigen Tabellen"""
    
    # Datenbank erstellen/öffnen
    db_path = 'adventure.db'
    if os.path.exists(db_path):
        os.remove(db_path)  # Alte Datenbank löschen
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("🎮 Erstelle SQL Adventure Datenbank...")
      # 1. Tabelle: kinder (Hauptcharaktere)
    cursor.execute('''
    CREATE TABLE kinder (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        alter_jahre INTEGER,
        mut INTEGER CHECK(mut >= 0 AND mut <= 100),
        magie TEXT,
        ort_id INTEGER,
        FOREIGN KEY (ort_id) REFERENCES orte(id)
    )
    ''')
    
    # 2. Tabelle: orte (Verschiedene Orte im Wald)
    cursor.execute('''
    CREATE TABLE orte (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        beschreibung TEXT,
        ist_sicher INTEGER CHECK(ist_sicher IN (0, 1)),
        symbol_auf_karte TEXT
    )
    ''')
    
    # 3. Tabelle: hexe (Hexen im Wald)
    cursor.execute('''
    CREATE TABLE hexe (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        zauber_kraft INTEGER,
        ist_boese INTEGER CHECK(ist_boese IN (0, 1)),
        lieblings_zauber TEXT
    )
    ''')
    
    # 4. Tabelle: zaubersprueche
    cursor.execute('''
    CREATE TABLE zaubersprueche (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        beschreibung TEXT,
        schwierigkeit INTEGER CHECK(schwierigkeit >= 1 AND schwierigkeit <= 10),
        mana_kosten INTEGER
    )
    ''')
    
    # 5. Tabelle: gegenstaende
    cursor.execute('''
    CREATE TABLE gegenstaende (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        typ TEXT,
        magisch INTEGER CHECK(magisch IN (0, 1)),
        ort_id INTEGER,
        FOREIGN KEY (ort_id) REFERENCES orte(id)
    )
    ''')
    
    # 6. Tabelle: zutaten (für Zauber)
    cursor.execute('''
    CREATE TABLE zutaten (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        typ TEXT,
        seltenheit TEXT,
        lagerort TEXT
    )
    ''')
    
    # 7. Tabelle: pflanzen
    cursor.execute('''
    CREATE TABLE pflanzen (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        typ TEXT,
        farbe TEXT,
        ort_id INTEGER,
        FOREIGN KEY (ort_id) REFERENCES orte(id)
    )
    ''')
    
    # 8. Tabelle: früchte
    cursor.execute('''
    CREATE TABLE früchte (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        farbe TEXT,
        geschmack TEXT,
        saison TEXT
    )
    ''')
    
    # 9. Tabelle: tiere
    cursor.execute('''
    CREATE TABLE tiere (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        art TEXT,
        ist_freundlich INTEGER CHECK(ist_freundlich IN (0, 1)),
        ort_id INTEGER,
        FOREIGN KEY (ort_id) REFERENCES orte(id)
    )
    ''')
    
    print("✅ Tabellen erstellt!")
    
    # Daten einfügen
    print("📝 Füge Testdaten ein...")
    
    # Orte einfügen
    orte_data = [
        (1, 'Lichtung der Hoffnung', 'Eine sonnige Lichtung mit bunten Blumen', 1, 'Stern'),
        (2, 'Murmelwiese', 'Eine Wiese voller glitzernder Murmeln', 1, 'Kreis'),
        (3, 'Hexenturm', 'Der dunkle Turm der bösen Hexe', 0, 'Dreieck'),
        (4, 'Zauberbach', 'Ein magischer Bach mit klarem Wasser', 1, 'Welle'),
        (5, 'Dunkler Waldpfad', 'Ein geheimnisvoller Pfad durch dichte Bäume', 0, 'Pfeil'),
        (6, 'Kristallhöhle', 'Eine Höhle voller leuchtender Kristalle', 1, 'Diamant'),
        (7, 'Pilzring', 'Ein Kreis aus magischen Pilzen', 1, 'Kreis'),
        (8, 'Nebeltal', 'Ein tal voller geheimnisvollem Nebel', 0, 'Wolke')
    ]
    
    cursor.executemany('INSERT INTO orte VALUES (?, ?, ?, ?, ?)', orte_data)
    
    # Kinder einfügen
    kinder_data = [
        (1, 'Maja', 10, 85, 'Lichtmagie', 1),
        (2, 'Sophie', 9, 90, 'Naturmagie', 1),
        (3, 'Ben', 11, 75, 'Elementarmagie', 2),
        (4, 'Lila', 8, 95, 'Heilmagie', 4)
    ]
    
    cursor.executemany('INSERT INTO kinder VALUES (?, ?, ?, ?, ?, ?)', kinder_data)
    
    # Hexen einfügen
    hexe_data = [
        (1, 'Wibilia', 95, 0, 'Heilzauber'),
        (2, 'Morgana', 88, 1, 'Verwandlungszauber'),
        (3, 'Zephyra', 75, 0, 'Windmagie')
    ]
    
    cursor.executemany('INSERT INTO hexe VALUES (?, ?, ?, ?, ?)', hexe_data)
    
    # Zaubersprüche einfügen
    zauber_data = [
        (1, 'Lichtblitz', 'Erhellt dunkle Orte', 3, 10),
        (2, 'Heilung', 'Heilt Verletzungen', 5, 20),
        (3, 'Schutzschild', 'Schützt vor Angriffen', 4, 15),
        (4, 'Verwandlung', 'Verwandelt Gegenstände', 8, 30),
        (5, 'Teleportation', 'Transportiert an andere Orte', 9, 50)
    ]
    
    cursor.executemany('INSERT INTO zaubersprueche VALUES (?, ?, ?, ?, ?)', zauber_data)
    
    # Gegenstände einfügen
    gegenstaende_data = [
        (1, 'Zauberstab', 'Waffe', 1, 1),
        (2, 'Kristallkugel', 'Orakel', 1, 6),
        (3, 'Heiltrank', 'Trank', 1, 4),
        (4, 'Goldmünze', 'Schatz', 0, 2),
        (5, 'Magisches Buch', 'Wissen', 1, 3),
        (6, 'Schutzamulett', 'Schmuck', 1, 1)
    ]
    
    cursor.executemany('INSERT INTO gegenstaende VALUES (?, ?, ?, ?, ?)', gegenstaende_data)
    
    # Zutaten einfügen
    zutaten_data = [
        (1, 'Mondstaub', 'Pulver', 'Sehr selten', 'Kristallhöhle'),
        (2, 'Sternenblüte', 'Blume', 'Selten', 'Lichtung der Hoffnung'),
        (3, 'Drachenträne', 'Flüssigkeit', 'Legendär', 'Hexenturm'),
        (4, 'Elfenhauch', 'Gas', 'Häufig', 'Zauberbach'),
        (5, 'Schattenessenz', 'Essenz', 'Selten', 'Dunkler Waldpfad')
    ]
    
    cursor.executemany('INSERT INTO zutaten VALUES (?, ?, ?, ?, ?)', zutaten_data)
    
    # Pflanzen einfügen
    pflanzen_data = [
        (1, 'Zauberrose', 'Blume', 'rot', 1),
        (2, 'Mondkraut', 'Kraut', 'blau', 2),
        (3, 'Glitzermoos', 'Moos', 'grün', 6),
        (4, 'Feuerblatt', 'Blatt', 'orange', 5),
        (5, 'Sternenfarn', 'Farn', 'silber', 1)
    ]
    
    cursor.executemany('INSERT INTO pflanzen VALUES (?, ?, ?, ?, ?)', pflanzen_data)
    
    # Früchte einfügen
    früchte_data = [
        (1, 'Zauberbeere', 'violett', 'süß', 'Sommer'),
        (2, 'Kristallapfel', 'transparent', 'erfrischend', 'Herbst'),
        (3, 'Honigkirsche', 'gold', 'süß', 'Frühling'),
        (4, 'Sauerling', 'grün', 'sauer', 'Winter'),
        (5, 'Regenbogenfrucht', 'bunt', 'magisch', 'Ganzjährig')
    ]
    
    cursor.executemany('INSERT INTO früchte VALUES (?, ?, ?, ?, ?)', früchte_data)
    
    # Tiere einfügen
    tiere_data = [
        (1, 'Glitzereichhörnchen', 'Eichhörnchen', 1, 1),
        (2, 'Weiser Uhu', 'Eule', 1, 6),
        (3, 'Schattenkatze', 'Katze', 0, 5),
        (4, 'Wassernymphe', 'Elementarwesen', 1, 4),
        (5, 'Waldgeist', 'Geist', 1, 7)
    ]
    
    cursor.executemany('INSERT INTO tiere VALUES (?, ?, ?, ?, ?)', tiere_data)
    
    print("✅ Testdaten eingefügt!")
    
    # Änderungen speichern und Verbindung schließen
    conn.commit()
    conn.close()
    
    print(f"🎉 Datenbank erfolgreich erstellt: {db_path}")
    
    # Kurze Übersicht anzeigen
    print("\n📊 Datenbank-Übersicht:")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    tables = ['kinder', 'orte', 'hexe', 'zaubersprueche', 'gegenstaende', 'zutaten', 'pflanzen', 'früchte', 'tiere']
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        print(f"  📋 {table}: {count} Einträge")
    
    conn.close()

if __name__ == '__main__':
    create_game_database()
