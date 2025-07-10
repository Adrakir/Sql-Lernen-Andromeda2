#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
SQL Adventure Game - Spiel 2: Maja & Sophie im Hexe Wald
Port: 5000
40 Kapitel mit klassischem Adventure-Gameplay
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
import sqlite3
import json
import re
import os
from typing import List, Dict, Any, Tuple

app = Flask(__name__, static_folder='static', static_url_path='/static')

class SQLAdventureGame:
    def __init__(self, db_path: str = 'spiel2_hexe_wald.db'):
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        """Initialisiert die Spiel-Datenbank basierend auf Maja & Sophies Adventure"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Tabellen erstellen basierend auf der Geschichte  
        cursor.executescript('''
            -- Orte im SQL-Wald
            CREATE TABLE IF NOT EXISTS orte (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                symbol_auf_karte TEXT,
                beschreibung TEXT,
                ist_sicher BOOLEAN DEFAULT 1
            );
            
            -- Zutatenlager von Wibilia
            CREATE TABLE IF NOT EXISTS zutatenlager (
                id INTEGER PRIMARY KEY,
                zutat TEXT NOT NULL,
                lagerort_typ TEXT,
                lagerort_name TEXT
            );
            
            -- Flora des Waldes
            CREATE TABLE IF NOT EXISTS flora (
                id INTEGER PRIMARY KEY,
                pflanzenname TEXT NOT NULL,
                typ TEXT, -- 'Kraut', 'Blume', 'Pilz'
                farbe TEXT,
                standort TEXT,
                giftig INTEGER DEFAULT 0,
                magisch INTEGER DEFAULT 0
            );
            
            -- Früchte im Wald
            CREATE TABLE IF NOT EXISTS früchte (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                geschmack TEXT
            );
              -- Kreaturen des Waldes
            CREATE TABLE IF NOT EXISTS kreaturen (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                gattung TEXT,
                lebensalter INTEGER,
                region TEXT
            );
            
            -- Pilze mit speziellen Eigenschaften
            CREATE TABLE IF NOT EXISTS pilze (
                id INTEGER PRIMARY KEY,
                pilzname TEXT NOT NULL,
                höhe REAL,
                leuchtkraft_in_lumen INTEGER,
                höhle TEXT
            );
            
            -- Ruinenkammern
            CREATE TABLE IF NOT EXISTS ruinen_kammern (
                id INTEGER PRIMARY KEY,
                kammer_name TEXT NOT NULL,
                geheimnis_entdeckt_am DATE
            );
            
            -- Wächterstatuen
            CREATE TABLE IF NOT EXISTS wächterstatuen (
                id INTEGER PRIMARY KEY,
                wächter_name TEXT NOT NULL,
                aktivierungs_zeitpunkt DATETIME,
                status TEXT DEFAULT 'inaktiv'
            );
            
            -- Blumen auf verschiedenen Lichtungen
            CREATE TABLE IF NOT EXISTS blumen (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                farbe TEXT,
                standort TEXT
            );
            
            -- Wichtel-Rennen
            CREATE TABLE IF NOT EXISTS wichtel_rennen (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                laufzeit REAL
            );
              -- Bäume im Alten Hain
            CREATE TABLE IF NOT EXISTS bäume (
                id INTEGER PRIMARY KEY,
                baumname TEXT NOT NULL,
                lebensalter INTEGER,
                hain TEXT
            );
            
            -- Wibilias Schatztruhe
            CREATE TABLE IF NOT EXISTS schatztruhe (
                id INTEGER PRIMARY KEY,
                gegenstand TEXT NOT NULL,
                besitzer TEXT,
                typ TEXT
            );
            
            -- Inventar der Spieler
            CREATE TABLE IF NOT EXISTS inventar (
                id INTEGER PRIMARY KEY,
                gegenstand TEXT NOT NULL,
                typ TEXT,
                energiepunkte INTEGER
            );
              -- Waldgeister
            CREATE TABLE IF NOT EXISTS waldgeister (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                lebensalter INTEGER,
                rat TEXT
            );
            
            -- Edelsteine
            CREATE TABLE IF NOT EXISTS edelsteine (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                größe_in_mm REAL,
                mine TEXT,
                magisch INTEGER DEFAULT 0
            );
            
            -- Wasserfälle
            CREATE TABLE IF NOT EXISTS wasserfälle (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                höhe_in_metern REAL,
                gebiet TEXT
            );
            
            -- Magische Quellen
            CREATE TABLE IF NOT EXISTS quellen (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                region TEXT
            );
            
            -- Uralte Flüche (für das Finale)
            CREATE TABLE IF NOT EXISTS uralte_flueche (
                id INTEGER PRIMARY KEY,
                fluch_name TEXT NOT NULL,
                beschreibung TEXT
            );
        ''')
        
        # Beispieldaten einfügen basierend auf der Geschichte
        cursor.executescript('''
            INSERT OR REPLACE INTO orte VALUES 
                (1, 'Murmelwiese', 'Stern', 'Eine wunderschöne Wiese voller bunter Blumen und summender Insekten', 1),
                (2, 'Flüstergrotte', 'Höhle', 'Eine geheimnisvolle Höhle, die Geheimnisse bewahrt', 0),
                (3, 'Nebeltal', 'Tal', 'Ein von Nebel verhülltes Tal mit magischen Pilzen', 0),
                (4, 'Sonnenlichtung', 'Sonne', 'Eine von Sonnenlicht durchflutete Lichtung', 1),
                (5, 'Alter Hain', 'Baum', 'Ein uralter Hain mit den ältesten Bäumen des Waldes', 1);
            
            INSERT OR REPLACE INTO zutatenlager VALUES 
                (1, 'Mondstaub', 'Höhle', 'Flüstergrotte'),
                (2, 'Sternenpulver', 'Turm', 'Zauberturm'),
                (3, 'Feenstaub', 'Baum', 'Feenbaum');
            
            INSERT OR REPLACE INTO flora VALUES 
                (1, 'Sonnenkraut', 'Kraut', 'blau', 'Sonnenlichtung', 0, 1),
                (2, 'Sternenmoos', 'Kraut', 'silber', 'Mondscheintal', 0, 1),
                (3, 'Flüstergras', 'Kraut', 'grün', 'Flüstergrotte', 0, 1),
                (4, 'Heilwurz', 'Kraut', 'braun', 'Waldrand', 0, 1),
                (5, 'Friedenslilie', 'Blume', 'weiß', 'Friedenstal', 0, 1),
                (6, 'Giftiger Pilz', 'Pilz', 'rot', 'Dunkler Pfad', 1, 0);
            
            INSERT OR REPLACE INTO früchte VALUES 
                (1, 'Waldbeere', 'süß'),
                (2, 'Sauerkirsche', 'sauer'),
                (3, 'Bittermandel', 'bitter'),
                (4, 'Honigapfel', 'süß');
            
            INSERT OR REPLACE INTO kreaturen VALUES 
                (1, 'Federschwinge', 'Vogel', 25, 'Nordwald'),
                (2, 'Federflug', 'Vogel', 30, 'Südwald'),
                (3, 'Waldmaus', 'Säugetier', 2, 'Nordwald'),
                (4, 'Steinbock', 'Säugetier', 45, 'Bergwald');
            
            INSERT OR REPLACE INTO pilze VALUES 
                (1, 'Leuchtpilz', 12.5, 50, 'Dunkelgrotte'),
                (2, 'Glimmerpilz', 14.0, 30, 'Dunkelgrotte'),
                (3, 'Zwergpilz', 8.0, NULL, 'Lichtgrotte'),
                (4, 'Riesenpilz', 20.0, 100, 'Tiefenhöhle');
            
            INSERT OR REPLACE INTO ruinen_kammern VALUES 
                (1, 'Eingangshalle', '2024-06-15'),
                (2, 'Schatzkammer', NULL),
                (3, 'Thronsaal', NULL),
                (4, 'Bibliothek', '2024-06-20');
            
            INSERT OR REPLACE INTO wächterstatuen VALUES 
                (1, 'Steinwächter Nord', '2024-06-15 14:30:00', 'aktiv'),
                (2, 'Steinwächter Süd', NULL, 'inaktiv'),
                (3, 'Großer Wächter', '2024-06-10 09:15:00', 'geheilt');
            
            INSERT OR REPLACE INTO blumen VALUES 
                (1, 'Sonnenblume', 'gelb', 'Sonnenlichtung'),
                (2, 'Mondblume', 'silber', 'Sonnenlichtung'),
                (3, 'Feuerblume', 'rot', 'Sonnenlichtung'),
                (4, 'Eisblume', 'blau', 'Eistal');
            
            INSERT OR REPLACE INTO wichtel_rennen VALUES 
                (1, 'Zipfel', 45.2),
                (2, 'Knirps', 38.7),
                (3, 'Purzel', 52.1),
                (4, 'Flitzi', 35.9);
            
            INSERT OR REPLACE INTO bäume VALUES 
                (1, 'Eiche der Weisheit', 800, 'Alter Hain'),
                (2, 'Buche des Friedens', 650, 'Alter Hain'),
                (3, 'Ahorn der Stärke', 720, 'Alter Hain'),
                (4, 'Linde der Liebe', 550, 'Alter Hain');
            
            INSERT OR REPLACE INTO schatztruhe VALUES 
                (1, 'Zauberstein', 'Wibilia', 'Kristall'),
                (2, 'Goldmünze', 'Wibilia', 'Währung'),
                (3, 'Silberring', 'Wibilia', 'Schmuck');
            
            INSERT OR REPLACE INTO inventar VALUES 
                (1, 'Energiekristall', 'Kristall', 250),
                (2, 'Machtkristall', 'Kristall', 400),
                (3, 'Lichtkristall', 'Kristall', 150);
            
            INSERT OR REPLACE INTO waldgeister VALUES 
                (1, 'Althain', 1200, 'Rat der Weisen'),
                (2, 'Mondschein', 950, 'Rat der Weisen'),
                (3, 'Blütenzauber', 800, 'Rat der Weisen'),
                (4, 'Jungtrieb', 250, 'Rat der Jungen');
            
            INSERT OR REPLACE INTO edelsteine VALUES 
                (1, 'Smaragd', 15.5, 'Kristallmine', 1),
                (2, 'Rubin', 8.2, 'Kristallmine', 1),
                (3, 'Diamant', 12.0, 'Kristallmine', 0),
                (4, 'Saphir', 6.8, 'Kristallmine', 1);
            
            INSERT OR REPLACE INTO wasserfälle VALUES 
                (1, 'Sternenfall', 120.5, 'Riesengebirge'),
                (2, 'Mondkaskade', 95.2, 'Riesengebirge'),  
                (3, 'Donnerfall', 150.8, 'Riesengebirge');
            
            INSERT OR REPLACE INTO quellen VALUES 
                (1, 'Mondquelle', 'Nordwald'),
                (2, 'Sternenquelle', 'Nordwald'),
                (3, 'Heilquelle', 'Nordwald'),
                (4, 'Magische Quelle 1', 'Südwald'),
                (5, 'Magische Quelle 2', 'Südwald'),
                (6, 'Kraftquelle', 'Westwald'),
                (7, 'Weisheitsquelle', 'Westwald'),
                (8, 'Hoffnungsquelle', 'Westwald'),
                (9, 'Traumquelle', 'Westwald'),
                (10, 'Friedensquelle', 'Westwald'),
                (11, 'Liebesquelle', 'Westwald');
              INSERT OR REPLACE INTO uralte_flueche VALUES 
                (1, 'Fluch des ewigen Grolls', 'Ein uralter Fluch, der Zwietracht säht');
        ''')
        
        conn.commit()
        conn.close()

    def execute_query(self, query: str) -> Tuple[bool, Any]:
        """Führt eine SQL-Abfrage sicher aus"""
        try:
            # Grundlegende SQL-Injection-Prävention
            forbidden_patterns = [
                'DROP TABLE', 'DROP DATABASE', 'DELETE FROM', 'ALTER TABLE', 
                'CREATE TABLE', 'TRUNCATE', 'INSERT INTO', 'UPDATE'
            ]
            query_upper = query.upper().strip()
            
            # Erlaube nur explizit sichere Operationen für Lernzwecke
            if any(pattern in query_upper for pattern in forbidden_patterns):
                # Spezielle Ausnahmen für Lernkapitel 38-40
                if not (query_upper.startswith('INSERT INTO FLORA') or 
                        query_upper.startswith('UPDATE WÄCHTER') or
                        query_upper.startswith('DELETE FROM URALTE_FLUECHE')):
                    return False, "Sicherheitswarnung: Diese Operation ist zu diesem Zeitpunkt nicht erlaubt!"
            
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row  # Für dict-ähnliche Zugriffe
            cursor = conn.cursor()
            
            cursor.execute(query)
            
            # Für INSERT, UPDATE, DELETE: Änderungen speichern
            if query_upper.startswith(('INSERT', 'UPDATE', 'DELETE')):
                conn.commit()
                results = [{'affected_rows': cursor.rowcount}]
            else:
                results = cursor.fetchall()
            
            # Konvertiere Row-Objekte zu Dictionaries
            result_list = [dict(row) for row in results]            
            conn.close()
            return True, result_list
            
        except Exception as e:
            return False, f"SQL-Fehler: {str(e)}"

# Flask-App initialisieren
game = SQLAdventureGame()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/game')
def game_page():
    return render_template('game.html')

@app.route('/api/execute', methods=['POST'])
def execute_sql():
    data = request.json
    query = data.get('query', '')
    
    success, result = game.execute_query(query)
    
    return jsonify({
        'success': success,
        'result': result
    })

@app.route('/api/story/<int:chapter>')
def get_story(chapter):
    """Liefert die Geschichte für ein bestimmtes Kapitel basierend auf Maja & Sophies Adventure"""
    stories = {
        1: {
            'title': 'Die geheimnisvolle Karte',
            'image': '/bilder/Bild1.png',
            'text': '''An einem sonnigen Nachmittag entdecken Maja und Sophie eine alte Pergamentrolle in einer Eiche im verwunschenen Fliederwald. Auf der Karte ist ein Pfad zu einem Stern gezeichnet, mit den rätselhaften Worten: "Wo die Logik spricht, das Dunkel bricht."
            
Der Pfad führt sie zu einem magischen Orakel-Kristall, der nur durch die uralte Sprache SQL erweckt werden kann. Zusammen mit der schrulligen Hexe Wibilia müssen sie Rätsel lösen, um den Wald von einem uralten Fluch zu befreien!

**Aufgabe:** Finde den Ort mit dem Stern-Symbol auf der Karte!''',
            'task': 'SELECT * FROM orte WHERE symbol_auf_karte = \'Stern\';',
            'hint': 'Nutze SELECT * FROM und WHERE um nach dem Symbol zu suchen!'
        }
        # Weitere Kapitel würden hier folgen...
    }
    
    return jsonify(stories.get(chapter, {'title': 'Kapitel nicht gefunden', 'text': 'Dieses Kapitel ist noch nicht verfügbar.'}))

@app.route('/static/Bilder/<filename>')
def serve_image(filename):
    """Liefert Bilder aus dem Bilder-Ordner"""
    return send_from_directory('Bilder', filename)

@app.route('/bilder/<filename>')
def serve_image_alt(filename):
    """Alternative Bildroute für /bilder/"""
    return send_from_directory('Bilder', filename)

@app.route('/Bilder/<filename>')
def serve_image_direct(filename):
    """Direkte Bildroute für /Bilder/"""
    return send_from_directory('Bilder', filename)

if __name__ == '__main__':
    print("🧙‍♀️ SQL Adventure Game - Spiel 2: Maja & Sophie im Hexe Wald")
    print("=" * 60)
    print("🌟 40 spannende Kapitel mit klassischem Adventure-Gameplay")
    print("🔮 Lerne SQL mit der Hexe Wibilia und dem Orakel-Kristall")
    print("")
    print("📍 Server läuft auf: http://localhost:5000")
    print("🎮 Zum Spielen: Browser öffnen und zum Server navigieren")
    print("")
    print("🛑 Zum Beenden: Strg+C drücken")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
