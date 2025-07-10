#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SQL Adventure Game - Datenbank Prüfskript
Prüft die Korrektheit der Aufgaben und Lösungen
"""

import sqlite3

def check_database():
    """Prüft die adventure.db Datenbank"""
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    # Tabellen anzeigen
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]
    print("🗂️  Verfügbare Tabellen:", tables)
    print()
    
    # Orte Tabelle prüfen (für Kapitel 1)
    print("📍 ORTE Tabelle:")
    cursor.execute("SELECT * FROM orte")
    for row in cursor.fetchall():
        print(f"  {row}")
    print()
    
    # Pflanzen Tabelle prüfen (für Kapitel 4)
    print("🌿 PFLANZEN Tabelle:")
    cursor.execute("SELECT * FROM pflanzen LIMIT 5")
    for row in cursor.fetchall():
        print(f"  {row}")
    print()
    
    # Früchte Tabelle prüfen (für Kapitel 5)
    print("🍓 FRÜCHTE Tabelle:")
    cursor.execute("SELECT * FROM früchte LIMIT 5")
    for row in cursor.fetchall():
        print(f"  {row}")
    print()
    
    conn.close()

def test_solutions():
    """Testet die ersten 5 Lösungen"""
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    print("🧪 TESTE LÖSUNGEN:")
    print()
    
    # Kapitel 1: SELECT name FROM orte WHERE symbol_auf_karte = 'Stern'
    print("Kapitel 1 - Ort mit Stern-Symbol:")
    try:
        cursor.execute("SELECT name FROM orte WHERE symbol_auf_karte = 'Stern'")
        result = cursor.fetchall()
        print(f"  Ergebnis: {result}")
        if result:
            print("  ✅ KORREKT - Lösung funktioniert")
        else:
            print("  ❌ FEHLER - Kein Ergebnis")
    except Exception as e:
        print(f"  ❌ SQL-FEHLER: {e}")
    print()
    
    # Kapitel 2: SELECT * FROM orte WHERE name = 'Murmelwiese'
    print("Kapitel 2 - Alle Infos zur Murmelwiese:")
    try:
        cursor.execute("SELECT * FROM orte WHERE name = 'Murmelwiese'")
        result = cursor.fetchall()
        print(f"  Ergebnis: {result}")
        if result:
            print("  ✅ KORREKT - Lösung funktioniert")
        else:
            print("  ❌ FEHLER - Kein Ergebnis")
    except Exception as e:
        print(f"  ❌ SQL-FEHLER: {e}")
    print()
    
    # Kapitel 4: SELECT name FROM pflanzen WHERE typ = 'Kraut' AND farbe = 'blau'
    print("Kapitel 4 - Blaues Kraut:")
    try:
        cursor.execute("SELECT name FROM pflanzen WHERE typ = 'Kraut' AND farbe = 'blau'")
        result = cursor.fetchall()
        print(f"  Ergebnis: {result}")
        print("  ⚠️  WARNUNG: Spalte heißt 'name', nicht 'pflanzenname'!")
        if result:
            print("  ✅ KORRIGIERT - Lösung funktioniert mit richtigem Spaltennamen")
        else:
            print("  ❌ FEHLER - Kein Ergebnis (evtl. keine blauen Kräuter in DB)")
    except Exception as e:
        print(f"  ❌ SQL-FEHLER: {e}")
    print()
    
    # Kapitel 5: SELECT name FROM früchte WHERE geschmack = 'süß' OR geschmack = 'sauer'
    print("Kapitel 5 - Süße oder saure Früchte:")
    try:
        cursor.execute("SELECT name FROM früchte WHERE geschmack = 'süß' OR geschmack = 'sauer'")
        result = cursor.fetchall()
        print(f"  Ergebnis: {result}")
        if result:
            print("  ✅ KORREKT - Lösung funktioniert")
        else:
            print("  ❌ FEHLER - Kein Ergebnis")
    except Exception as e:
        print(f"  ❌ SQL-FEHLER: {e}")
    print()
    
    conn.close()

if __name__ == "__main__":
    print("🔍 SQL ADVENTURE GAME - DATENBANK PRÜFUNG")
    print("=" * 50)
    check_database()
    test_solutions()
    print("🏁 Prüfung abgeschlossen!")
