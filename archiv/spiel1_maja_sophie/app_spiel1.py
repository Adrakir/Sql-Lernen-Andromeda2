#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
SQL Adventure Game - Spiel 1: Maja & Sophie
Port: 5001
Eigenständiger Server für das erste Spiel
"""

import sqlite3
import os
from flask import Flask, render_template, request, jsonify, send_from_directory

app = Flask(__name__, static_folder='static', static_url_path='/static')

# Konfiguration - eigene Datenbank
DATABASE_PATH = 'spiel1_adventure.db'

def init_database():
    """Prüft ob die Datenbank existiert"""
    if not os.path.exists(DATABASE_PATH):
        print("⚠️  Datenbank nicht gefunden! Erstelle neue Datenbank...")
        create_spiel1_database()
        return True
    print("✅ Spiel 1 Datenbank gefunden!")
    return True

def create_spiel1_database():
    """Erstellt die Datenbank für Spiel 1"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Orte im SQL-Wald
    cursor.executescript('''
        CREATE TABLE IF NOT EXISTS orte (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            symbol_auf_karte TEXT,
            beschreibung TEXT,
            ist_sicher BOOLEAN DEFAULT 1
        );
        
        INSERT INTO orte (name, symbol_auf_karte, beschreibung, ist_sicher) VALUES
        ('Hexenhaus', 'Stern', 'Ein kleines Häuschen mit bunten Fenstern', 1),
        ('Zauberquelle', 'Welle', 'Eine glitzernde Quelle mit heilendem Wasser', 1),
        ('Fliederwald', 'Baum', 'Ein dichter Wald voller Fliederbäume', 1),
        ('Giftpilzlichtung', 'Pilz', 'Eine gefährliche Lichtung mit Giftpilzen', 0),
        ('Kristallhöhle', 'Diamant', 'Eine geheimnisvolle Höhle voller Kristalle', 1);
        
        CREATE TABLE IF NOT EXISTS zutatenlager (
            id INTEGER PRIMARY KEY,
            zutat TEXT NOT NULL,
            lagerort_typ TEXT,
            lagerort_name TEXT
        );
        
        INSERT INTO zutatenlager (zutat, lagerort_typ, lagerort_name) VALUES
        ('Mondscheinpulver', 'Regal', 'Oberste Reihe'),
        ('Sternenstaub', 'Truhe', 'Goldene Truhe'),
        ('Feenhaare', 'Schublade', 'Linke Schublade'),
        ('Drachentränen', 'Flasche', 'Blaue Flasche'),
        ('Einhorn-Atem', 'Kessel', 'Silberner Kessel');
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Spiel 1 Datenbank erstellt!")

def get_db_connection():
    """Erstellt eine Verbindung zur SQLite-Datenbank"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    """Startseite für Spiel 1"""
    return render_template('spiel1_index.html')

@app.route('/game')
def game():
    """Spielseite für Spiel 1"""
    return render_template('spiel1_game.html')

@app.route('/api/story/<int:chapter>')
def get_story(chapter):
    """Story für ein bestimmtes Kapitel - Spiel 1"""
    stories = {
        1: {
            'title': 'Die geheimnisvolle Karte',
            'text': 'An einem sonnigen Nachmittag entdecken die besten Freundinnen Maja und Sophie eine alte Pergamentrolle in einer Eiche im verwunschenen Fliederwald. Auf der Karte ist ein Pfad zu einem Stern gezeichnet, mit den Worten: "Wo die Logik spricht, das Dunkel bricht." Der Pfad führt sie zu einem Steinsockel, auf dem ein milchig-weißer Kristall ruht. Als sie ihn berühren, erwacht er zum Leben. "Ich bin der Orakel-Kristall", flüstert eine Stimme in ihren Köpfen. "Stellt mir Fragen in der alten Sprache, um eure Reise zu beginnen." Sophie hat eine Idee: "Fragen wir ihn, wohin uns der Stern auf der Karte führen soll!"',
            'image': 'Bild1.png',
            'task': 'Orakel, zeige uns den Namen des Ortes, der auf der Karte mit einem "Stern" markiert ist.',
            'characters': ['Maja', 'Sophie', 'Orakelkristall'],
            'solution': 'SELECT name FROM orte WHERE symbol_auf_karte = "Stern";',
            'hints': [
                'Du musst in der Tabelle "orte" suchen.',
                'Verwende WHERE um nach dem Symbol zu filtern.',
                'Das Symbol ist "Stern" (mit Anführungszeichen).'
            ]
        }
        # Weitere Kapitel hier...
    }
    
    if chapter in stories:
        return jsonify(stories[chapter])
    else:
        return jsonify({'error': 'Kapitel nicht gefunden'}), 404

@app.route('/api/execute_sql', methods=['POST'])
def execute_sql():
    """Führt SQL-Befehle aus - Spiel 1"""
    try:
        data = request.get_json()
        sql_query = data.get('query', '').strip()
        
        if not sql_query:
            return jsonify({'error': 'Keine SQL-Abfrage erhalten'}), 400
            
        # Sicherheitscheck
        if not is_safe_query(sql_query):
            return jsonify({'error': 'Nur SELECT-Abfragen sind erlaubt'}), 400
            
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(sql_query)
        results = cursor.fetchall()
        conn.close()
        
        # Konvertiere Ergebnisse in Liste von Dictionaries
        results_list = []
        for row in results:
            results_list.append(dict(row))
            
        return jsonify({
            'success': True,
            'results': results_list,
            'message': f'Query erfolgreich ausgeführt. {len(results_list)} Zeilen gefunden.'
        })
        
    except Exception as e:
        return jsonify({'error': f'SQL-Fehler: {str(e)}'}), 400

@app.route('/api/tables')
def get_tables():
    """Gibt verfügbare Tabellen zurück - Spiel 1"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row[0] for row in cursor.fetchall()]
        conn.close()
        return jsonify({'tables': tables})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/table_structure/<table_name>')
def get_table_structure(table_name):
    """Gibt die Struktur einer Tabelle zurück - Spiel 1"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(f"PRAGMA table_info({table_name});")
        columns = cursor.fetchall()
        
        cursor.execute(f"SELECT * FROM {table_name} LIMIT 5;")
        sample_data = cursor.fetchall()
        
        conn.close()
        
        column_info = []
        for col in columns:
            column_info.append({
                'name': col[1],
                'type': col[2],
                'notnull': col[3],
                'default': col[4],
                'pk': col[5]
            })
        
        sample_data_list = []
        for row in sample_data:
            sample_data_list.append(dict(row))
        
        return jsonify({
            'columns': column_info,
            'sample_data': sample_data_list
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def is_safe_query(query):
    """Prüft ob die SQL-Abfrage sicher ist"""
    query_upper = query.upper().strip()
    dangerous_keywords = ['DROP', 'DELETE', 'INSERT', 'UPDATE', 'ALTER', 'CREATE', 'TRUNCATE']
    return not any(keyword in query_upper for keyword in dangerous_keywords)

@app.route('/static_spiel1/<path:filename>')
def static_spiel1(filename):
    """Serviert statische Dateien für Spiel 1"""
    return send_from_directory('static', filename)

if __name__ == '__main__':
    print("🚀 Starte SQL Adventure Game - Spiel 1: Maja & Sophie")
    print("📍 Server läuft auf: http://localhost:5001")
    
    init_database()
    app.run(debug=True, host='0.0.0.0', port=5001)
