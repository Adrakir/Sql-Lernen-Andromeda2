from flask import Flask, render_template, request, jsonify, send_from_directory
import sqlite3
import os

app = Flask(__name__)

def init_db():
    """Initialize the database with game data"""
    conn = sqlite3.connect('adventure.db')
    cursor = conn.cursor()
    
    # Create tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS characters (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER,
            role TEXT,
            location TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS locations (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT
        )
    ''')
      # Insert sample data
    cursor.execute('DELETE FROM characters')
    cursor.execute('DELETE FROM locations')
    
    characters = [
        (1, 'Maja', 12, 'Schülerin', 'Fliederwald'),
        (2, 'Sophie', 12, 'Schülerin', 'Fliederwald'),
        (3, 'Wibilia Wackelzahn', 89, 'Hexe', 'Murmelwiese')
    ]
    
    locations = [
        (1, 'Fliederwald', 'Ein verwunschener Wald voller Geheimnisse'),
        (2, 'Murmelwiese', 'Eine bunte Wiese mit summenden Insekten'),
        (3, 'Flüstergrotte', 'Eine geheimnisvolle Höhle'),
        (4, 'Steinkreis', 'Ein alter Steinkreis mit dem Orakel-Kristall')
    ]
    
    cursor.executemany('INSERT INTO characters VALUES (?, ?, ?, ?, ?)', characters)
    cursor.executemany('INSERT INTO locations VALUES (?, ?, ?)', locations)
    
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/game')
def game():
    return render_template('game.html')

@app.route('/api/execute_sql', methods=['POST'])
def execute_sql():
    try:
        query = request.json.get('query', '').strip()
        
        if not query:
            return jsonify({'error': 'Keine SQL-Abfrage eingegeben!'})
        
        # Simple validation
        allowed_commands = ['SELECT', 'select']
        if not any(query.upper().startswith(cmd.upper()) for cmd in allowed_commands):
            return jsonify({'error': 'Nur SELECT-Abfragen sind erlaubt!'})
        
        conn = sqlite3.connect('adventure.db')
        cursor = conn.cursor()
        cursor.execute(query)
        
        columns = [description[0] for description in cursor.description]
        rows = cursor.fetchall()
        
        conn.close()
        
        return jsonify({
            'success': True,
            'columns': columns,
            'rows': rows,
            'message': 'Abfrage erfolgreich ausgeführt!'
        })
        
    except Exception as e:
        return jsonify({'error': f'Fehler bei der SQL-Abfrage: {str(e)}'})

@app.route('/api/story/<int:chapter>')
def get_story(chapter):
    stories = {
        1: {
            'title': 'Das Abenteuer beginnt',
            'text': 'Anna und Ben sind im Wald spazieren gegangen...',
            'image': 'Bild1.png',
            'task': 'Finde alle Charaktere in der Datenbank!'
        }
    }
    
    return jsonify(stories.get(chapter, {'error': 'Kapitel nicht gefunden'}))

@app.route('/bilder/<filename>')
def serve_image(filename):
    return send_from_directory('Bilder', filename)

if __name__ == '__main__':
    init_db()
    print("Starting SQL Adventure Game...")
    print("Server läuft auf http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
