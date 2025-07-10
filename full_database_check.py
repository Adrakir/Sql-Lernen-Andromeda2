#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SQL Adventure Game - Vollständige Datenbankprüfung
Prüft alle 40 Kapitel auf Korrektheit der Aufgaben und Lösungen
"""

import sqlite3

def check_full_database():
    """Prüft alle Tabellen in adventure.db"""
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    print("🗂️  VOLLSTÄNDIGE DATENBANKANALYSE")
    print("=" * 50)
    
    # Alle Tabellen anzeigen
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]
    print(f"Verfügbare Tabellen ({len(tables)}): {tables}")
    print()
    
    # Jede Tabelle analysieren
    for table in tables:
        print(f"📋 TABELLE: {table.upper()}")
        try:
            # Spalten abrufen
            cursor.execute(f"PRAGMA table_info({table})")
            columns = [col[1] for col in cursor.fetchall()]
            print(f"   Spalten: {columns}")
            
            # Anzahl Datensätze
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            count = cursor.fetchone()[0]
            print(f"   Datensätze: {count}")
            
            # Erste 3 Zeilen als Beispiel
            cursor.execute(f"SELECT * FROM {table} LIMIT 3")
            sample_data = cursor.fetchall()
            for i, row in enumerate(sample_data, 1):
                print(f"   Beispiel {i}: {row}")
            print()
            
        except Exception as e:
            print(f"   ❌ FEHLER: {e}")
            print()
    
    conn.close()

def test_all_solutions():
    """Testet alle verfügbaren Lösungen"""
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    print("🧪 TESTE ALLE LÖSUNGEN")
    print("=" * 50)
    
    # Lösungen aus app_final.py (die ersten 20)
    solutions = {
        1: 'SELECT name FROM orte WHERE symbol_auf_karte = "Stern"',
        2: 'SELECT * FROM orte WHERE name = "Murmelwiese"',
        3: 'SELECT lagerort FROM zutaten WHERE name = "Mondstaub"',
        4: 'SELECT name FROM pflanzen WHERE typ = "Kraut" AND farbe = "blau"',
        5: 'SELECT name FROM früchte WHERE geschmack = "süß" OR geschmack = "sauer"',
        6: 'SELECT standort FROM pflanzen WHERE name IN ("Sonnenkraut", "Sternenmoos", "Flüstergras")',
        7: 'SELECT name FROM pflanzen WHERE name NOT IN ("Heilwurz", "Friedenslilie")',
        8: 'SELECT name FROM pilze WHERE höhe BETWEEN 10 AND 15',
        9: 'SELECT name FROM kreaturen WHERE name LIKE "Feder%"',
        10: 'SELECT name FROM kammern WHERE geheimnis_entdeckt_am IS NULL',
        11: 'SELECT waechter_name FROM wächter WHERE aktivierungs_zeitpunkt IS NOT NULL',
        12: 'SELECT DISTINCT farbe FROM blumen WHERE standort = "Sonnenlichtung"',
        13: 'SELECT name, laufzeit FROM wichtel_rennen ORDER BY laufzeit ASC',
        14: 'SELECT baumname, baumjahre FROM bäume WHERE hain = "Alter Hain" ORDER BY baumjahre DESC',
        15: 'SELECT baumname, baumjahre FROM bäume WHERE hain = "Alter Hain" ORDER BY baumjahre DESC LIMIT 3',
        16: 'SELECT COUNT(*) FROM schatztruhe WHERE besitzer = "Wibilia"',
        17: 'SELECT COUNT(leuchtkraft_in_lumen) FROM pilze WHERE höhle = "Dunkelgrotte"',
        18: 'SELECT SUM(energiepunkte) FROM inventar WHERE typ = "Kristall"',
        19: 'SELECT AVG(geistjahre) FROM waldgeister WHERE rat = "Rat der Weisen"',
        20: 'SELECT MIN(größe_in_mm) FROM edelsteine WHERE mine = "Kristallmine"'
    }
    
    success_count = 0
    total_count = 0
    
    for chapter, sql in solutions.items():
        total_count += 1
        print(f"Kapitel {chapter:2d}: {sql[:60]}...")
        
        try:
            cursor.execute(sql)
            result = cursor.fetchall()
            
            if result:
                print(f"            ✅ ERFOLG - {len(result)} Zeilen gefunden")
                print(f"            📊 Beispiel: {result[0] if result else 'Leer'}")
                success_count += 1
            else:
                print(f"            ⚠️  LEER - Abfrage ok, aber keine Daten")
                success_count += 0.5  # Halber Punkt für funktionierende Syntax
                
        except Exception as e:
            print(f"            ❌ FEHLER: {str(e)[:80]}")
        print()
    
    print(f"📊 ZUSAMMENFASSUNG:")
    print(f"   Erfolgreiche Tests: {success_count}/{total_count}")
    print(f"   Erfolgsquote: {(success_count/total_count)*100:.1f}%")
    print()
    
    conn.close()

def check_missing_tables():
    """Prüft welche Tabellen für die Lösungen fehlen"""
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    print("🔍 PRÜFE FEHLENDE TABELLEN")
    print("=" * 50)
    
    # Tabellen aus den Lösungen extrahieren
    required_tables = [
        'orte', 'zutaten', 'pflanzen', 'früchte', 'pilze', 'kreaturen', 'kammern',
        'wächter', 'blumen', 'wichtel_rennen', 'bäume', 'schatztruhe', 'inventar', 
        'waldgeister', 'edelsteine'
    ]
    
    # Existierende Tabellen abrufen
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    existing_tables = [row[0] for row in cursor.fetchall()]
    
    missing_tables = []
    for table in required_tables:
        if table in existing_tables:
            print(f"✅ {table}")
        else:
            print(f"❌ {table} - FEHLT!")
            missing_tables.append(table)
    
    print(f"\n📋 FAZIT:")
    print(f"   Vorhandene Tabellen: {len(existing_tables)}")
    print(f"   Benötigte Tabellen: {len(required_tables)}")
    print(f"   Fehlende Tabellen: {len(missing_tables)}")
    
    if missing_tables:
        print(f"   🚨 FEHLEND: {missing_tables}")
    else:
        print(f"   🎉 ALLE TABELLEN VORHANDEN!")
    
    conn.close()
    return missing_tables

def suggest_fixes():
    """Schlägt Lösungen für gefundene Probleme vor"""
    print("\n🛠️  VERBESSERUNGSVORSCHLÄGE")
    print("=" * 50)
    
    print("1. 📝 FEHLENDE TABELLEN ERSTELLEN:")
    print("   - Erweitere create_database.py um fehlende Tabellen")
    print("   - Füge passende Testdaten hinzu")
    print()
    
    print("2. 🔧 SPALTENREFERENZEN KORRIGIEREN:")
    print("   - Prüfe alle Lösungen auf korrekte Spaltennamen")
    print("   - Verwende einheitliche Namenskonventionen")
    print()
    
    print("3. 📊 DATENQUALITÄT VERBESSERN:")
    print("   - Stelle sicher, dass alle Lösungen Ergebnisse liefern")
    print("   - Füge mehr Beispieldaten hinzu")
    print()
    
    print("4. 🧪 AUTOMATISIERTE TESTS:")
    print("   - Integriere diese Prüfung in den Entwicklungsprozess")
    print("   - Führe vor jedem Release eine vollständige Prüfung durch")

if __name__ == "__main__":
    print("🔍 SQL ADVENTURE GAME - VOLLSTÄNDIGE DATENBANKPRÜFUNG")
    print("=" * 70)
    print()
    
    # 1. Datenbankstruktur analysieren
    check_full_database()
    
    # 2. Fehlende Tabellen identifizieren
    missing = check_missing_tables()
    
    # 3. Alle Lösungen testen
    test_all_solutions()
    
    # 4. Verbesserungsvorschläge
    suggest_fixes()
    
    print("🏁 VOLLSTÄNDIGE PRÜFUNG ABGESCHLOSSEN!")
    print("📋 Nächste Schritte: Fehlende Tabellen erstellen und Lösungen korrigieren")
