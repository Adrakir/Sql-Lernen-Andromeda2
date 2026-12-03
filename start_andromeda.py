#!/usr/bin/env python3
"""
SQL-Adventure: Mission Andromeda - Rückflug ins Leben
Ein fortgeschrittenes SQL-Lernspiel für Schüler ab der 10. Klasse und Auszubildende

Protagonist: Lio (17 Jahre) - gestrandet auf einem fremden Planeten
Ziel: Raumschiff reparieren und zur Erde zurückkehren mit Hilfe von SQL-Abfragen
"""

import os
import sys

# Windows-Konsolen nutzen oft cp1252 - Emojis in den Ausgaben wuerden das
# Programm sonst mit UnicodeEncodeError abbrechen lassen.
if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8', 'utf8'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

from app_andromeda import app, init_database, DB_PATH

def main():
    """Hauptfunktion zum Starten des Andromeda-Spiels"""
    print("=" * 60)
    print("🚀 SQL-Adventure: Mission Andromeda - Rückflug ins Leben")
    print("=" * 60)
    print()
    print("📖 Story:")
    print("   Nach einem katastrophalen Raumschiffabsturz erwacht der")
    print("   17-jährige Lio auf einem fremden Planeten. Nur ein")
    print("   beschädigtes Tablet mit Zugang zur Bordcomputer-Datenbank")
    print("   funktioniert noch. Seine Mission: Überleben, das Raumschiff")
    print("   reparieren und den Heimweg zur Erde finden - ausschließlich")
    print("   durch SQL-Kommandos.")
    print()
    print("🎯 Zielgruppe:")
    print("   - Schüler ab der 10. Klasse")
    print("   - Auszubildende (Fachinformatik, IT-Bereiche)")
    print("   - Fortgeschrittene SQL-Lerner")
    print()
    print("🎮 Features:")
    print("   - 30 spannende Kapitel")
    print("   - Fortgeschrittene SQL-Techniken")  
    print("   - Realistische Szenarien")
    print("   - Schwierigkeitssteigerung")
    print("   - Mehrere Lösungswege")
    print()
    
    # Überprüfe ob Datenbank existiert
    if not os.path.exists(DB_PATH):
        print("🔧 Erstelle Spiel-Datenbank...")
        try:
            init_database()
            print("✅ Datenbank erfolgreich erstellt!")
        except Exception as e:
            print(f"❌ Fehler beim Erstellen der Datenbank: {e}")
            return 1
    else:
        print("✅ Datenbank gefunden.")
    
    print()
    print("🌐 Starte Webserver...")
    print("📍 URL: http://localhost:5000")
    print()
    print("🎮 Öffne http://localhost:5000 in deinem Browser zum Spielen!")
    if os.environ.get('ANDROMEDA_DEV', '0') == '1':
        print("🛠️ ENTWICKLERMODUS aktiv: alle Kapitel freigeschaltet!")
    print("⛔ Drücke Ctrl+C zum Beenden")
    print()
    
    try:
        # Starte Flask-App
        app.run(
            debug=True,
            host='127.0.0.1',
            port=5000,
            use_reloader=False  # Verhindert doppelte Initialisierung
        )
    except KeyboardInterrupt:
        print("\n🛑 Spiel beendet. Bis zum nächsten Abenteuer!")
        return 0
    except Exception as e:
        print(f"\n❌ Fehler beim Starten des Servers: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
