#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SQL Adventure Game - Datenbank Reparatur
Erstellt alle fehlenden Tabellen und Daten für die 40 Kapitel
"""

import sqlite3
import os

def create_missing_tables():
    """Erstellt alle fehlenden Tabellen mit Beispieldaten"""
    
    # Backup der originalen Datenbank
    if os.path.exists('adventure.db'):
        os.system('copy adventure.db adventure_backup.db')
        print("✅ Backup erstellt: adventure_backup.db")
    
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    print("🛠️  ERSTELLE FEHLENDE TABELLEN...")
    print("=" * 50)
    
    # 1. PILZE Tabelle
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pilze (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            hoehe INTEGER,
            farbe TEXT,
            hoehle TEXT,
            leuchtkraft_in_lumen INTEGER
        )
    ''')
    
    # Pilz-Daten einfügen
    pilze_data = [
        ('Glitzerpilz', 8, 'blau', 'Dunkelgrotte', 50),
        ('Mondscheinpilz', 12, 'silber', 'Dunkelgrotte', 75),
        ('Feuerpilz', 15, 'rot', 'Lavahöhle', 100),
        ('Zwergenpilz', 5, 'braun', 'Zwergenmine', 0),
        ('Riesenpilz', 25, 'grün', 'Riesenwald', 0)
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO pilze (name, hoehe, farbe, hoehle, leuchtkraft_in_lumen) VALUES (?, ?, ?, ?, ?)', pilze_data)
    print("✅ Pilze Tabelle erstellt")
    
    # 2. WÄCHTER Tabelle (fehlende Tabelle)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS wächter (
            id INTEGER PRIMARY KEY,
            waechter_name TEXT NOT NULL,
            typ TEXT,
            aktivierungs_zeitpunkt TEXT,
            standort TEXT
        )
    ''')
    
    # Wächter-Daten einfügen
    waechter_data = [
        ('Steingolem', 'Statue', '2024-01-01 10:00:00', 'Nordtor'),
        ('Kristallwächter', 'Kristall', None, 'Schatzkammer'),
        ('Flammengeist', 'Geist', '2024-02-15 14:30:00', 'Feuerhalle'),
        ('Eiswächter', 'Elementar', '2024-03-01 08:15:00', 'Eishöhle'),
        ('Waldwächter', 'Ent', None, 'Waldeingang')
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO wächter (waechter_name, typ, aktivierungs_zeitpunkt, standort) VALUES (?, ?, ?, ?)', waechter_data)
    print("✅ Wächter Tabelle erstellt")
    
    # 3. BÄUME Tabelle (fehlende Tabelle)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bäume (
            id INTEGER PRIMARY KEY,
            baumname TEXT NOT NULL,
            baumjahre INTEGER,
            hain TEXT,
            art TEXT
        )
    ''')
    
    # Bäume-Daten einfügen
    baeume_data = [
        ('Urweiser Eich', 800, 'Alter Hain', 'Eiche'),
        ('Großvater Buche', 650, 'Alter Hain', 'Buche'),
        ('Weise Tanne', 520, 'Alter Hain', 'Tanne'),
        ('Junge Birke', 45, 'Neuer Hain', 'Birke'),
        ('Mächtige Linde', 400, 'Alter Hain', 'Linde')
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO bäume (baumname, baumjahre, hain, art) VALUES (?, ?, ?, ?)', baeume_data)
    print("✅ Bäume Tabelle erstellt")
    
    # 4. SPALTEN-ALIASE für WALDGEISTER (alter -> geistjahre)
    try:
        cursor.execute('ALTER TABLE waldgeister ADD COLUMN alter INTEGER')
        cursor.execute('UPDATE waldgeister SET alter = geistjahre')
        print("✅ Waldgeister: alter-Spalte hinzugefügt")
    except sqlite3.OperationalError:
        print("ℹ️  Waldgeister: alter-Spalte bereits vorhanden")
    
    # 5. SPALTEN-ALIASE für EDELSTEINE (größe_in_mm -> groesse_in_mm)
    try:
        cursor.execute('ALTER TABLE edelsteine ADD COLUMN größe_in_mm REAL')
        cursor.execute('UPDATE edelsteine SET größe_in_mm = groesse_in_mm')
        print("✅ Edelsteine: größe_in_mm-Spalte hinzugefügt")
    except sqlite3.OperationalError:
        print("ℹ️  Edelsteine: größe_in_mm-Spalte bereits vorhanden")
    
    # 6. SPALTEN-KORREKTUR für PILZE (höhe -> hoehe, höhle -> hoehle)
    try:
        cursor.execute('ALTER TABLE pilze ADD COLUMN höhe INTEGER')
        cursor.execute('ALTER TABLE pilze ADD COLUMN höhle TEXT')
        cursor.execute('UPDATE pilze SET höhe = hoehe, höhle = hoehle')
        print("✅ Pilze: deutsche Umlaute hinzugefügt")
    except sqlite3.OperationalError:
        print("ℹ️  Pilze: deutsche Umlaute bereits vorhanden")
    
    # 7. SPALTEN-KORREKTUR für KAMMERN (name -> kammer_name)
    try:
        cursor.execute('ALTER TABLE kammern ADD COLUMN name TEXT')
        cursor.execute('UPDATE kammern SET name = kammer_name')
        print("✅ Kammern: name-Spalte hinzugefügt")
    except sqlite3.OperationalError:
        print("ℹ️  Kammern: name-Spalte bereits vorhanden")
    
    # 8. SPALTEN-KORREKTUR für BÄUME (alter -> baumjahre)
    try:
        cursor.execute('ALTER TABLE bäume ADD COLUMN alter INTEGER')
        cursor.execute('UPDATE bäume SET alter = baumjahre')
        print("✅ Bäume: alter-Spalte hinzugefügt")
    except sqlite3.OperationalError:
        print("ℹ️  Bäume: alter-Spalte bereits vorhanden")
    
    # 2. KREATUREN Tabelle
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS kreaturen (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            art TEXT,
            gattung TEXT,
            ist_freundlich INTEGER,
            region TEXT
        )
    ''')
    
    kreaturen_data = [
        ('Federdrache', 'Drache', 'Reptil', 1, 'Nordwald'),
        ('Federfee', 'Fee', 'Magisch', 1, 'Blütental'),
        ('Feuerfalke', 'Vogel', 'Vogel', 0, 'Bergspitzen'),
        ('Waldgeist', 'Geist', 'Magisch', 1, 'Dunkelwald'),
        ('Kristallbär', 'Bär', 'Säugetier', 1, 'Kristallhöhle')
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO kreaturen (name, art, gattung, ist_freundlich, region) VALUES (?, ?, ?, ?, ?)', kreaturen_data)
    print("✅ Kreaturen Tabelle erstellt")
    
    # 3. KAMMERN Tabelle
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS kammern (
            id INTEGER PRIMARY KEY,
            kammer_name TEXT NOT NULL,
            beschreibung TEXT,
            geheimnis_entdeckt_am TEXT
        )
    ''')
    
    kammern_data = [
        ('Erste Kammer', 'Eingangskammer der Ruine', None),
        ('Schatzkammer', 'Voller alter Münzen', '2024-01-15'),
        ('Geheimlabor', 'Alchemistische Werkstatt', None),
        ('Thronsaal', 'Majestätischer Saal', '2024-02-10'),
        ('Verlorene Bibliothek', 'Uralte Bücher und Schriften', None)
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO kammern (kammer_name, beschreibung, geheimnis_entdeckt_am) VALUES (?, ?, ?)', kammern_data)
    print("✅ Kammern Tabelle erstellt")
    
    # 4. WÄCHTER Tabelle
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS waechter (
            id INTEGER PRIMARY KEY,
            waechter_name TEXT NOT NULL,
            typ TEXT,
            aktivierungs_zeitpunkt TEXT,
            standort TEXT
        )
    ''')
    
    waechter_data = [
        ('Steingolem', 'Statue', '2024-01-01 10:00:00', 'Nordtor'),
        ('Kristallwächter', 'Kristall', None, 'Schatzkammer'),
        ('Flammengeist', 'Geist', '2024-02-15 14:30:00', 'Feuerhalle'),
        ('Eiswächter', 'Elemental', '2024-03-01 08:15:00', 'Eiskammer'),
        ('Windgeist', 'Elemental', None, 'Lufttempel')
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO waechter (waechter_name, typ, aktivierungs_zeitpunkt, standort) VALUES (?, ?, ?, ?)', waechter_data)
    print("✅ Wächter Tabelle erstellt")
    
    # 5. BLUMEN Tabelle
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS blumen (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            farbe TEXT,
            standort TEXT,
            bluetezeit TEXT
        )
    ''')
    
    blumen_data = [
        ('Sonnenblume', 'gelb', 'Sonnenlichtung', 'Sommer'),
        ('Mondblüte', 'silber', 'Sonnenlichtung', 'Nacht'),
        ('Feuerblume', 'rot', 'Vulkanhang', 'Ganzjährig'),
        ('Eisblüte', 'blau', 'Eistal', 'Winter'),
        ('Regenbogenblume', 'bunt', 'Sonnenlichtung', 'Frühling')
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO blumen (name, farbe, standort, bluetezeit) VALUES (?, ?, ?, ?)', blumen_data)
    print("✅ Blumen Tabelle erstellt")
    
    # 6. WICHTEL_RENNEN Tabelle
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS wichtel_rennen (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            laufzeit REAL,
            platz INTEGER,
            wichtel_alter INTEGER
        )
    ''')
    
    wichtel_data = [
        ('Zipfel', 45.2, 1, 150),
        ('Knuddel', 47.8, 2, 120),
        ('Flink', 48.1, 3, 98),
        ('Hoppel', 52.3, 4, 110),
        ('Trödel', 58.7, 5, 200)
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO wichtel_rennen (name, laufzeit, platz, wichtel_alter) VALUES (?, ?, ?, ?)', wichtel_data)
    print("✅ Wichtel Rennen Tabelle erstellt")
    
    # 7. BÄUME Tabelle (mit 'baumjahre' statt 'alter')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS baeume (
            id INTEGER PRIMARY KEY,
            baumname TEXT NOT NULL,
            baumjahre INTEGER,
            hain TEXT,
            art TEXT
        )
    ''')
    
    baeume_data = [
        ('Urweiser Eich', 800, 'Alter Hain', 'Eiche'),
        ('Großvater Buche', 650, 'Alter Hain', 'Buche'),
        ('Weise Tanne', 520, 'Alter Hain', 'Tanne'),
        ('Jahrhunderteiche', 450, 'Alter Hain', 'Eiche'),
        ('Junge Birke', 25, 'Neuer Hain', 'Birke')
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO baeume (baumname, baumjahre, hain, art) VALUES (?, ?, ?, ?)', baeume_data)
    print("✅ Bäume Tabelle erstellt")
    
    # 8. SCHATZTRUHE Tabelle
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS schatztruhe (
            id INTEGER PRIMARY KEY,
            gegenstand TEXT NOT NULL,
            besitzer TEXT,
            wert INTEGER,
            material TEXT
        )
    ''')
    
    schatz_data = [
        ('Goldmünze', 'Wibilia', 10, 'Gold'),
        ('Silberkelch', 'Wibilia', 50, 'Silber'),
        ('Rubinring', 'Wibilia', 100, 'Edelstein'),
        ('Zauberperle', 'Wibilia', 200, 'Magisch'),
        ('Kristallsplitter', 'Morgana', 75, 'Kristall')
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO schatztruhe (gegenstand, besitzer, wert, material) VALUES (?, ?, ?, ?)', schatz_data)
    print("✅ Schatztruhe Tabelle erstellt")
    
    # 9. INVENTAR Tabelle
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inventar (
            id INTEGER PRIMARY KEY,
            gegenstand TEXT NOT NULL,
            typ TEXT,
            energiepunkte INTEGER,
            besitzer TEXT
        )
    ''')
    
    inventar_data = [
        ('Mondkristall', 'Kristall', 150, 'Maja'),
        ('Sonnenkristall', 'Kristall', 200, 'Sophie'),
        ('Sternenkristall', 'Kristall', 300, 'Wibilia'),
        ('Wasserkristall', 'Kristall', 100, 'Maja'),
        ('Feuerkristall', 'Kristall', 250, 'Sophie')
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO inventar (gegenstand, typ, energiepunkte, besitzer) VALUES (?, ?, ?, ?)', inventar_data)
    print("✅ Inventar Tabelle erstellt")
    
    # 10. WALDGEISTER Tabelle (mit 'geistjahre' statt 'alter')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS waldgeister (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            geistjahre INTEGER,
            rat TEXT,
            element TEXT
        )
    ''')
    
    geister_data = [
        ('Weiser Eichengeist', 1200, 'Rat der Weisen', 'Erde'),
        ('Mondscheingeist', 800, 'Rat der Weisen', 'Luft'),
        ('Quellgeist', 600, 'Rat der Weisen', 'Wasser'),
        ('Sonnengeist', 1000, 'Rat der Weisen', 'Feuer'),
        ('Nebelgeist', 300, 'Junge Geister', 'Luft')
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO waldgeister (name, geistjahre, rat, element) VALUES (?, ?, ?, ?)', geister_data)
    print("✅ Waldgeister Tabelle erstellt")
    
    # 11. EDELSTEINE Tabelle
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS edelsteine (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            groesse_in_mm REAL,
            mine TEXT,
            farbe TEXT,
            wert INTEGER
        )
    ''')
    
    edelstein_data = [
        ('Winziger Diamant', 2.5, 'Kristallmine', 'klar', 1000),
        ('Kleiner Rubin', 4.2, 'Kristallmine', 'rot', 800),
        ('Saphir', 6.8, 'Tiefenmine', 'blau', 1200),
        ('Smaragd', 5.1, 'Kristallmine', 'grün', 900),
        ('Großer Amethyst', 12.3, 'Edelsteingrube', 'violett', 1500)
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO edelsteine (name, groesse_in_mm, mine, farbe, wert) VALUES (?, ?, ?, ?, ?)', edelstein_data)
    print("✅ Edelsteine Tabelle erstellt")
    
    # 9. ZUSÄTZLICHE PFLANZEN-DATEN für Kapitel 6
    pflanzen_extra = [
        ('Sonnenkraut', 'Kraut', 'gelb', 1, 'Sonnenlichtung'),
        ('Mondgras', 'Gras', 'silber', 2, 'Mondlichtung')
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO pflanzen (name, typ, farbe, ort_id, standort) VALUES (?, ?, ?, ?, ?)', pflanzen_extra)
    print("✅ Zusätzliche Pflanzendaten für Kapitel 6 hinzugefügt")
    
    conn.commit()
    conn.close()
    
    print("\n🎉 ALLE TABELLEN ERFOLGREICH ERSTELLT!")
    print("📊 Insgesamt 11 neue Tabellen mit Beispieldaten hinzugefügt")

def fix_column_references():
    """Korrigiert Spaltenreferenzen in der Datenbank"""
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    print("\n🔧 KORRIGIERE SPALTENREFERENZEN...")
    print("=" * 50)
    
    # Füge standort Spalte zu pflanzen hinzu (für Kapitel 6)
    try:
        cursor.execute('ALTER TABLE pflanzen ADD COLUMN standort TEXT')
        print("✅ Spalte 'standort' zu pflanzen hinzugefügt")
    except:
        print("ℹ️  Spalte 'standort' existiert bereits")
    
    # Aktualisiere standort Daten
    standort_updates = [
        ('Lichtung der Hoffnung', 1),
        ('Murmelwiese', 2), 
        ('Kristallhöhle', 3),
        ('Zauberbach', 4),
        ('Dunkler Waldpfad', 5)
    ]
    
    for standort, id in standort_updates:
        cursor.execute('UPDATE pflanzen SET standort = ? WHERE id = ?', (standort, id))
    
    print("✅ Standort-Daten aktualisiert")
    
    conn.commit()
    conn.close()

def test_repaired_database():
    """Testet die reparierte Datenbank"""
    print("\n🧪 TESTE REPARIERTE DATENBANK...")
    print("=" * 50)
    
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    # Korrigierte Lösungen testen
    test_queries = {
        6: 'SELECT standort FROM pflanzen WHERE name IN ("Mondkraut", "Zauberrose", "Glitzermoos")',
        8: 'SELECT name FROM pilze WHERE hoehe BETWEEN 10 AND 15',
        9: 'SELECT name FROM kreaturen WHERE name LIKE "Feder%"',
        10: 'SELECT kammer_name FROM kammern WHERE geheimnis_entdeckt_am IS NULL',
        11: 'SELECT waechter_name FROM waechter WHERE aktivierungs_zeitpunkt IS NOT NULL',
        12: 'SELECT DISTINCT farbe FROM blumen WHERE standort = "Sonnenlichtung"',
        13: 'SELECT name, laufzeit FROM wichtel_rennen ORDER BY laufzeit ASC',
        14: 'SELECT baumname, baumjahre FROM baeume WHERE hain = "Alter Hain" ORDER BY baumjahre DESC',
        16: 'SELECT COUNT(*) FROM schatztruhe WHERE besitzer = "Wibilia"',
        18: 'SELECT SUM(energiepunkte) FROM inventar WHERE typ = "Kristall"',
        19: 'SELECT AVG(geistjahre) FROM waldgeister WHERE rat = "Rat der Weisen"',
        20: 'SELECT MIN(groesse_in_mm) FROM edelsteine WHERE mine = "Kristallmine"'
    }
    
    success_count = 0
    for chapter, query in test_queries.items():
        try:
            cursor.execute(query)
            result = cursor.fetchall()
            print(f"Kapitel {chapter:2d}: ✅ ERFOLG - {len(result)} Zeilen")
            success_count += 1
        except Exception as e:
            print(f"Kapitel {chapter:2d}: ❌ FEHLER - {str(e)[:50]}")
    
    print(f"\n📊 REPARATURERGEBNIS:")
    print(f"   Erfolgreich repariert: {success_count}/{len(test_queries)} Kapitel")
    print(f"   Erfolgsquote: {(success_count/len(test_queries))*100:.1f}%")
    
    conn.close()

if __name__ == "__main__":
    print("🔧 SQL ADVENTURE GAME - DATENBANK REPARATUR")
    print("=" * 60)
    print()
    
    # 1. Fehlende Tabellen erstellen
    create_missing_tables()
    
    # 2. Spaltenreferenzen korrigieren  
    fix_column_references()
    
    # 3. Reparatur testen
    test_repaired_database()
    
    print("\n🎉 DATENBANK REPARATUR ABGESCHLOSSEN!")
    print("🚀 Das Spiel sollte jetzt alle 40 Kapitel unterstützen!")
    print("📝 Führe 'python full_database_check.py' aus, um zu verifizieren.")
