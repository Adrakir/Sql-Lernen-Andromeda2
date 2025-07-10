from flask import Flask, render_template, request, jsonify, send_from_directory
import sqlite3
import json
import re
import os
from typing import List, Dict, Any, Tuple

app = Flask(__name__)

class SQLAdventureGame:
    def __init__(self, db_path: str = 'adventure.db'):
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
            
            -- Zusätzliche Tabellen für fortgeschrittene Kapitel
            CREATE TABLE IF NOT EXISTS pfad_flora (
                id INTEGER PRIMARY KEY,
                pflanzenname TEXT
            );
            
            CREATE TABLE IF NOT EXISTS leibspeisen (
                id INTEGER PRIMARY KEY,
                kreatur_id INTEGER,
                speise TEXT
            );
            
            CREATE TABLE IF NOT EXISTS gnome (
                id INTEGER PRIMARY KEY,
                name TEXT
            );
            
            CREATE TABLE IF NOT EXISTS werkzeuge (
                id INTEGER PRIMARY KEY,
                gnom_id INTEGER,
                werkzeug_name TEXT
            );
            
            CREATE TABLE IF NOT EXISTS hexenmeister (
                id INTEGER PRIMARY KEY,
                name TEXT
            );
            
            CREATE TABLE IF NOT EXISTS tränke (
                id INTEGER PRIMARY KEY,
                trank_name TEXT,
                braumeister_id INTEGER
            );
            
            CREATE TABLE IF NOT EXISTS gäste (
                id INTEGER PRIMARY KEY,
                name TEXT,
                lieblingsspeise_id INTEGER
            );
            
            CREATE TABLE IF NOT EXISTS speisen (
                id INTEGER PRIMARY KEY,
                speise TEXT
            );
            
            CREATE TABLE IF NOT EXISTS zutaten (
                id INTEGER PRIMARY KEY,
                name TEXT
            );
            
            CREATE TABLE IF NOT EXISTS zaubersprüche (
                id INTEGER PRIMARY KEY,
                name TEXT
            );
            
            CREATE TABLE IF NOT EXISTS magie_signaturen (
                id INTEGER PRIMARY KEY,
                ort_id INTEGER,
                signatur TEXT
            );
            
            CREATE TABLE IF NOT EXISTS bewohner (
                id INTEGER PRIMARY KEY,
                name TEXT
            );
            
            CREATE TABLE IF NOT EXISTS haustiere (
                id INTEGER PRIMARY KEY,
                besitzer_id INTEGER,
                tier_name TEXT
            );
            
            CREATE TABLE IF NOT EXISTS pflanzen (
                id INTEGER PRIMARY KEY,
                pflanzenname TEXT,
                giftig INTEGER
            );
            
            CREATE TABLE IF NOT EXISTS kräuter (
                id INTEGER PRIMARY KEY,
                name TEXT,
                magisch INTEGER
            );
            
            CREATE TABLE IF NOT EXISTS gnom_liste (
                id INTEGER PRIMARY KEY,
                blumenname TEXT
            );
            
            CREATE TABLE IF NOT EXISTS feen_liste (
                id INTEGER PRIMARY KEY,
                blumenname TEXT
            );
            
            CREATE TABLE IF NOT EXISTS gilius_buch (
                id INTEGER PRIMARY KEY,
                spruchname TEXT
            );
            
            CREATE TABLE IF NOT EXISTS wibilia_buch (
                id INTEGER PRIMARY KEY,
                spruchname TEXT
            );
            
            CREATE TABLE IF NOT EXISTS truhe1 (
                id INTEGER PRIMARY KEY,
                gegenstand TEXT
            );
            
            CREATE TABLE IF NOT EXISTS truhe2 (
                id INTEGER PRIMARY KEY,
                gegenstand TEXT
            );
            
            CREATE TABLE IF NOT EXISTS wächter (
                id INTEGER PRIMARY KEY,
                name TEXT,
                status TEXT
            );
            
            -- Beispieldaten für die zusätzlichen Tabellen
            INSERT OR REPLACE INTO pfad_flora VALUES 
                (1, 'Dornenstich'),
                (2, 'Schatten-Efeu'),
                (3, 'Heilwurz'),
                (4, 'Friedenslilie'),
                (5, 'Giftige Nessel');
            
            INSERT OR REPLACE INTO leibspeisen VALUES 
                (1, 1, 'Samen'),
                (2, 2, 'Beeren'),
                (3, 3, 'Nüsse'),
                (4, 4, 'Gras');
            
            INSERT OR REPLACE INTO gnome VALUES 
                (1, 'Glimmer'),
                (2, 'Funkel'),
                (3, 'Späne');
            
            INSERT OR REPLACE INTO werkzeuge VALUES 
                (1, 1, 'Spitzhacke'),
                (2, 2, 'Hammer');
            
            INSERT OR REPLACE INTO hexenmeister VALUES 
                (1, 'Meister Aldwin'),
                (2, 'Hexe Morgana');
            
            INSERT OR REPLACE INTO tränke VALUES 
                (1, 'Heiltrank', 1),
                (2, 'Flugfähigkeit', NULL),
                (3, 'Stärkung', 2);
            
            INSERT OR REPLACE INTO gäste VALUES 
                (1, 'Elfenkönig', 1),
                (2, 'Waldgeist', NULL);
            
            INSERT OR REPLACE INTO speisen VALUES 
                (1, 'Nektarkuchen'),
                (2, 'Beerenkompott'),
                (3, 'Honigbrot');
            
            INSERT OR REPLACE INTO zutaten VALUES 
                (1, 'Drachenblut'),
                (2, 'Einhornhaar'),
                (3, 'Phoenixfeder');
            
            INSERT OR REPLACE INTO zaubersprüche VALUES 
                (1, 'Levitatus'),
                (2, 'Ignitus'),
                (3, 'Protego');
            
            INSERT OR REPLACE INTO magie_signaturen VALUES 
                (1, 1, 'Starke Magie'),
                (2, 2, 'Schwache Magie');
            
            INSERT OR REPLACE INTO bewohner VALUES 
                (1, 'Elsa'),
                (2, 'Hans'),
                (3, 'Greta');
            
            INSERT OR REPLACE INTO haustiere VALUES 
                (1, 1, 'Kater Maunz'),
                (2, 1, 'Vogel Piep'),
                (3, 2, 'Hund Bello');
            
            INSERT OR REPLACE INTO pflanzen VALUES 
                (1, 'Mondscheinrose', 0),
                (2, 'Schattengift', 1),
                (3, 'Sonnenlilie', 0),
                (4, 'Todesmoos', 1);
            
            INSERT OR REPLACE INTO kräuter VALUES 
                (1, 'Zauberkraut', 1),
                (2, 'Heilkraut', 0),
                (3, 'Lichtkraut', 1);
            
            INSERT OR REPLACE INTO gnom_liste VALUES 
                (1, 'Bergrose'),
                (2, 'Steinblüte'),
                (3, 'Kristallblume');
            
            INSERT OR REPLACE INTO feen_liste VALUES 
                (1, 'Mondblume'),
                (2, 'Sternblüte'),
                (3, 'Kristallblume');
            
            INSERT OR REPLACE INTO gilius_buch VALUES 
                (1, 'Feuerball'),
                (2, 'Eisspeer'),
                (3, 'Heilung'),
                (4, 'Blitzschlag');
            
            INSERT OR REPLACE INTO wibilia_buch VALUES 
                (1, 'Heilung'),
                (2, 'Verwandlung'),
                (3, 'Schutz');
            
            INSERT OR REPLACE INTO truhe1 VALUES 
                (1, 'Goldmünze'),
                (2, 'Silberring'),
                (3, 'Edelstein');
            
            INSERT OR REPLACE INTO truhe2 VALUES 
                (1, 'Goldmünze'),
                (2, 'Bronzemedaille'),                (3, 'Edelstein');
            
            INSERT OR REPLACE INTO wächter VALUES 
                (1, 'Bröckel', 'verflucht'),
                (2, 'Granit', 'aktiv'),
                (3, 'Marmor', 'ruhend');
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

    def check_solution(self, query: str, chapter: int, task: int) -> Dict[str, Any]:
        """Überprüft ob eine SQL-Lösung korrekt ist"""
        success, result = self.execute_query(query)
        
        if not success:
            return {
                'correct': False,
                'message': result,
                'hint': 'Überprüfe deine SQL-Syntax!'
            }
        
        # Hier würde die spezifische Überprüfung je nach Aufgabe stattfinden
        task_solutions = self.get_task_solutions(chapter, task)
        
        # Debug-Ausgabe
        print(f"DEBUG - Kapitel {chapter}, Task {task}")
        print(f"DEBUG - Actual result: {result}")
        print(f"DEBUG - Task solutions: {task_solutions}")
        
        for solution in task_solutions:
            expected = solution['expected_result']
            print(f"DEBUG - Expected: {expected}")
            print(f"DEBUG - Comparison result: {self.compare_results(result, expected)}")
            
            if self.compare_results(result, expected):
                return {
                    'correct': True,
                    'message': solution['success_message'],
                    'points': solution['points'],
                    'result': result
                }
        
        return {
            'correct': False,
            'message': 'Das Ergebnis ist noch nicht ganz richtig.',
            'hint': task_solutions[0]['hint'] if task_solutions else 'Versuche es nochmal!',
            'result': result,
            'debug_info': f'Erwartet: {task_solutions[0]["expected_result"] if task_solutions else "Keine Lösung definiert"}, Erhalten: {result}'
        }
    
    def get_task_solutions(self, chapter: int, task: int) -> List[Dict[str, Any]]:
        """Definiert die erwarteten Lösungen für jede Aufgabe basierend auf Maja & Sophies Adventure"""
        solutions = {            # Kapitel 1: Die geheimnisvolle Karte
            (1, 1): [
                {
                    'expected_result': [{'name': 'Murmelwiese'}],
                    'success_message': '🎉 Perfekt! Der Orakel-Kristall zeigt: "Murmelwiese". Maja und Sophie schauen sich aufgeregt an!',
                    'points': 15,
                    'hint': 'Verwende SELECT name FROM orte WHERE symbol_auf_karte = \'Stern\';'
                },
                {
                    'expected_result': [{'symbol_auf_karte': 'Stern'}],
                    'success_message': '🎉 Klasse! Du hast das Symbol gefunden! Der gesuchte Ort mit dem Stern ist die Murmelwiese.',
                    'points': 10,
                    'hint': 'Du hast das Symbol gefunden. Versuche jetzt: SELECT name FROM orte WHERE symbol_auf_karte = \'Stern\';'
                }
            ],
            # Kapitel 2: Ein Blick auf das Ganze  
            (1, 2): [
                {
                    'expected_result': [{'id': 1, 'name': 'Murmelwiese', 'symbol_auf_karte': 'Stern', 'beschreibung': 'Eine wunderschöne Wiese voller bunter Blumen und summender Insekten', 'ist_sicher': 1}],
                    'success_message': '🌸 Wunderbar! Alle Details über die Murmelwiese werden sichtbar. Die Mädchen sind überwältigt von der Schönheit!',
                    'points': 15,
                    'hint': 'Nutze SELECT * FROM orte WHERE name = \'Murmelwiese\';'
                }
            ],
            # Kapitel 3: Wibilias erste Prüfung
            (1, 3): [
                {
                    'expected_result': [{'lagerort_name': 'Flüstergrotte'}],
                    'success_message': '🧙‍♀️ "Flüstergrotte!" ruft Wibilia begeistert. "Ihr seid wahre SQL-Zauberer!"',
                    'points': 20,
                    'hint': 'Suche in der Tabelle zutatenlager nach Mondstaub: SELECT lagerort_name FROM zutatenlager WHERE zutat = \'Mondstaub\';'
                }
            ],
            # Kapitel 4: Die doppelte Bedingung
            (1, 4): [
                {
                    'expected_result': [{'pflanzenname': 'Sonnenkraut'}],
                    'success_message': '🌿 Sonnenkraut! Das blaue Sonnenkraut hilft perfekt gegen Schluckauf. Wibilia ist beeindruckt!',
                    'points': 25,
                    'hint': 'Nutze AND um beide Bedingungen zu verknüpfen: SELECT pflanzenname FROM flora WHERE typ = \'Kraut\' AND farbe = \'blau\';'
                }
            ],
            # Kapitel 5: Entweder ... oder!
            (1, 5): [
                {
                    'expected_result': [{'name': 'Waldbeere'}, {'name': 'Sauerkirsche'}, {'name': 'Honigapfel'}],
                    'success_message': '🍓 Das Irrlicht freut sich über die Auswahl: "Süß oder sauer - beides ist lecker!" Es tanzt fröhlich weg.',
                    'points': 20,
                    'hint': 'Verwende OR für mehrere Möglichkeiten: SELECT name FROM früchte WHERE geschmack = \'süß\' OR geschmack = \'sauer\';'
                }
            ],            # Kapitel 6: Die Suche nach besonderen Beeren
            (1, 6): [
                {
                    'expected_result': [{'standort': 'Sonnenlichtung'}, {'standort': 'Mondscheintal'}, {'standort': 'Flüstergrotte'}],
                    'success_message': '🌟 Die Standorte sind gefunden! Wibilia kann ihren Wachstumstrank nun brauen.',
                    'points': 25,
                    'hint': 'Nutze IN für eine Liste: SELECT standort FROM flora WHERE pflanzenname IN (\'Sonnenkraut\', \'Sternenmoos\', \'Flüstergras\');'
                }
            ],
            # Kapitel 16: Die Inventur der Zaubersteine
            (16, 1): [
                {
                    'expected_result': [{'COUNT(*)': 3}],
                    'success_message': '🔮 Wibilia seufzt erleichtert: "Alle 3 Steine sind noch da! Der Niffler war wohl woanders."',
                    'points': 20,
                    'hint': 'Nutze COUNT(*) um alle Zeilen zu zählen: SELECT COUNT(*) FROM schatztruhe WHERE besitzer = \'Wibilia\';'
                }
            ],
            # Kapitel 38: Die Geburt einer neuen Blume
            (38, 1): [
                {
                    'expected_result': [{'affected_rows': 1}],
                    'success_message': '🌸 Wunderbar! Die Sternenlilie wurde erfolgreich in die Flora-Datenbank aufgenommen. Sie wird nun für immer im Wald leben!',
                    'points': 30,
                    'hint': 'Nutze INSERT INTO: INSERT INTO flora (pflanzenname, typ, farbe) VALUES (\'Sternenlilie\', \'Blume\', \'silber\');'
                }
            ],
            # Kapitel 39: Die Heilung des verfluchten Golems
            (39, 1): [
                {
                    'expected_result': [{'affected_rows': 1}],
                    'success_message': '🗿 Der Golem Bröckel strahlt vor Freude! "Danke, kleine Heldinnen! Ihr habt mir neues Leben geschenkt."',
                    'points': 30,
                    'hint': 'Nutze UPDATE SET: UPDATE wächter SET status = \'geheilt\' WHERE name = \'Bröckel\';'
                }
            ],
            # Kapitel 40: Das Löschen des Leidens
            (40, 1): [
                {
                    'expected_result': [{'affected_rows': 1}],
                    'success_message': '✨ Der Wald erstrahlt in hellem Licht! Der Fluch ist gebrochen, und alle Bewohner sind befreit. Maja und Sophie haben ihre Mission erfüllt!',
                    'points': 50,
                    'hint': 'Nutze DELETE FROM: DELETE FROM uralte_flueche WHERE fluch_name = \'Fluch des ewigen Grolls\';'
                }
            ]
        }
        
        return solutions.get((chapter, task), [])
    
    def compare_results(self, actual: List[Dict], expected: List[Dict]) -> bool:
        """Vergleicht zwei Ergebnislisten"""
        if len(actual) != len(expected):
            return False
        
        # Sortiere beide Listen für besseren Vergleich
        actual_sorted = sorted(actual, key=lambda x: str(x))
        expected_sorted = sorted(expected, key=lambda x: str(x))
        
        return actual_sorted == expected_sorted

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

@app.route('/api/check_solution', methods=['POST'])
def check_solution():
    data = request.json
    query = data.get('query', '')
    chapter = data.get('chapter', 1)
    task = data.get('task', 1)
    
    result = game.check_solution(query, chapter, task)
    
    return jsonify(result)

@app.route('/api/story/<int:chapter>')
def get_story(chapter):
    """Liefert die Geschichte für ein bestimmtes Kapitel basierend auf Maja & Sophies Adventure"""
    stories = {
        1: {
            'title': 'Kapitel 1: Die geheimnisvolle Karte',
            'text': '''An einem sonnigen Nachmittag entdecken die besten Freundinnen Maja und Sophie eine alte Pergamentrolle in einer Eiche im verwunschenen Fliederwald. Auf der Karte ist ein Pfad zu einem Stern gezeichnet, mit den Worten: "Wo die Logik spricht, das Dunkel bricht." 

Der Pfad führt sie zu einem Steinsockel, auf dem ein milchig-weißer Kristall ruht. Als sie ihn berühren, erwacht er zum Leben. "Ich bin der Orakel-Kristall", flüstert eine Stimme in ihren Köpfen. "Stellt mir Fragen in der alten Sprache, um eure Reise zu beginnen."

Sophie hat eine Idee: "Fragen wir ihn, wohin uns der Stern auf der Karte führen soll!"''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zeige uns den Namen des Ortes, der auf der Karte mit einem "Stern" markiert ist.',
                    'hint': 'Schaue in die Tabelle "orte" nach dem Ort mit symbol_auf_karte = "Stern"',
                    'sql_goal': 'SELECT ... FROM'
                },
                {
                    'id': 2, 
                    'description': 'Die Antwort lautet "Murmelwiese"! Dort angekommen sind Maja und Sophie überwältigt. "Ich wünschte, wir wüssten alles über diesen Ort", sagt Maja. Orakel, zeige uns alle Informationen über die "Murmelwiese".',
                    'hint': 'Nutze SELECT * um alle Spalten zu sehen: SELECT * FROM orte WHERE ...',
                    'sql_goal': 'SELECT *'
                },
                {
                    'id': 3,
                    'description': 'Auf der Murmelwiese treffen sie Wibilia Wackelzahn, eine quirlige Hexe! "Für meinen Trank brauche ich dringend Mondstaub. Findet heraus, in welcher Höhle ich ihn gelagert habe!"',
                    'hint': 'Suche in der Tabelle zutatenlager nach dem lagerort_name für "Mondstaub"',
                    'sql_goal': 'WHERE'
                },
                {
                    'id': 4,
                    'description': 'Wibilia ist beeindruckt! "Jetzt wird es kniffliger. Ich brauche ein Kraut, das blau ist. Nur das blaue Sonnenkraut hilft gegen Schluckauf!"',
                    'hint': 'Du brauchst zwei Bedingungen: typ UND farbe. Nutze AND',
                    'sql_goal': 'AND'
                },
                {
                    'id': 5,
                    'description': 'Ein Irrlicht versperrt den Weg. "Ich habe Hunger! Bringt mir eine Frucht. Es ist mir egal, ob sie süß oder sauer schmeckt!"',
                    'hint': 'Nutze OR für "entweder süß ODER sauer"',
                    'sql_goal': 'OR'
                },
                {
                    'id': 6,
                    'description': 'Wibilia schickt euch los um seltene Kräuter zu finden. "Ich brauche Sonnenkraut, Sternenmoos und Flüstergras für meinen Wachstumstrank!"',
                    'hint': 'Verwende IN um nach mehreren Werten zu suchen: WHERE name IN (...)',
                    'sql_goal': 'IN'
                }
            ]
        },        2: {
            'title': 'Kapitel 2: Ein Blick auf das Ganze',
            'text': '''Die Antwort des Kristalls lautet "Murmelwiese". Dort angekommen, sind Maja und Sophie überwältigt von den vielen bunten Blumen und summenden Insekten. "Ich wünschte, wir wüssten alles über diesen Ort", sagt Maja. Der Orakel-Kristall leuchtet auf und erklärt: "Ihr könnt mich anweisen, euch alle bekannten Details zu einem Thema zu zeigen."''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zeige uns alle Informationen, die du über die "Murmelwiese" hast.',
                    'hint': 'Nutze SELECT * um alle Spalten zu sehen: SELECT * FROM orte WHERE ...',
                    'sql_goal': 'SELECT *'
                }
            ]
        },
        3: {
            'title': 'Kapitel 3: Wibilias erste Prüfung',
            'text': '''Auf der Murmelwiese treffen sie eine quirlige, rothaarige Hexe. "Ich bin Wibilia Wackelzahn!", kichert sie. "Ihr wollt die Geheimnisse des Waldes lüften? Dann helft mir! Für meinen Trank brauche ich dringend 'Mondstaub'. Findet heraus, in welcher Höhle ich ihn gelagert habe!"''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, finde den Namen des Lagerorts für die Zutat "Mondstaub".',
                    'hint': 'Suche in der Tabelle zutatenlager nach dem lagerort_name für "Mondstaub"',
                    'sql_goal': 'WHERE'
                }
            ]
        },
        4: {
            'title': 'Kapitel 4: Die doppelte Bedingung',
            'text': '''Sie finden den Mondstaub in der "Flüstergrotte". Wibilia ist beeindruckt. "Nicht schlecht! Aber jetzt wird es kniffliger. Ich brauche noch etwas: ein Kraut, das blau ist. Nur das blaue Sonnenkraut hilft gegen Schluckauf!"''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, finde den Namen der Pflanze, die ein "Kraut" ist UND die Farbe "blau" hat.',
                    'hint': 'Du brauchst zwei Bedingungen: typ UND farbe. Nutze AND',
                    'sql_goal': 'AND'
                }
            ]
        },
        5: {
            'title': 'Kapitel 5: Entweder ... oder!',
            'text': '''Ein Irrlicht versperrt den Weg. "Ich habe Hunger!", fiept es. "Bringt mir eine Frucht vom Waldboden. Es ist mir egal, ob sie 'süß' oder 'sauer' schmeckt, Hauptsache, sie ist lecker!"''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zeige uns die Namen aller Früchte, deren Geschmack "süß" ODER "sauer" ist.',
                    'hint': 'Nutze OR für "entweder süß ODER sauer"',
                    'sql_goal': 'OR'
                }
            ]
        },
        6: {
            'title': 'Kapitel 6: Die Suche nach besonderen Beeren',
            'text': '''Wibilia schickt sie los, um eine Liste spezifischer, seltener Kräuter für einen Wachstumstrank zu finden.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zeige uns die Standorte der Kräuter "Sonnenkraut", "Sternenmoos" und "Flüstergras".',
                    'hint': 'Verwende IN um nach mehreren Werten zu suchen: WHERE name IN (...)',
                    'sql_goal': 'IN'
                }
            ]
        },
        7: {
            'title': 'Kapitel 7: Was wir nicht brauchen',
            'text': '''Ein Pfad ist von giftigen und harmlosen Pflanzen überwuchert. Sie müssen die giftigen identifizieren, indem sie alle Pflanzen anzeigen, die NICHT zu den bekannten harmlosen Arten gehören.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, liste alle Pflanzen auf diesem Pfad, deren Namen NICHT "Heilwurz" oder "Friedenslilie" sind.',
                    'hint': 'Nutze NOT IN um Werte auszuschließen',
                    'sql_goal': 'NOT IN'
                }
            ]
        },
        8: {
            'title': 'Kapitel 8: Die Pilze des Nebeltals',
            'text': '''Im Nebeltal wachsen magische Pilze, aber nur die mittelhohen haben die richtige Wirkung.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zeige uns alle Pilze, deren Höhe ZWISCHEN 10 AND 15 Zentimetern liegt.',
                    'hint': 'Nutze BETWEEN für Bereiche: WHERE höhe BETWEEN 10 AND 15',
                    'sql_goal': 'BETWEEN'
                }
            ]
        },
        9: {
            'title': 'Kapitel 9: Das Flüstern im Wind',
            'text': '''Ein Rätsel eines Windgeistes besagt: "Mein bester Freund ist ein Tier, dessen Name mit 'Feder' beginnt."''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, finde alle Kreaturen, deren Name mit "Feder" beginnt.',
                    'hint': 'Nutze LIKE mit %: WHERE name LIKE "Feder%"',
                    'sql_goal': 'LIKE'
                }
            ]
        },
        10: {
            'title': 'Kapitel 10: Die vergessenen Ruinen',
            'text': '''Sie erkunden eine Ruine und wollen wissen, welche Kammern noch unentdeckte Geheimnisse bergen.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zeige uns alle Kammern der Ruine, deren Spalte geheimnis_entdeckt_am leer ist.',
                    'hint': 'Nutze IS NULL für leere Werte',
                    'sql_goal': 'IS NULL'
                }
            ]
        },
        11: {
            'title': 'Kapitel 11: Die aktiven Wächter',
            'text': '''Ein Schutzzauber wird von Wächterstatuen aufrechterhalten. Sie müssen wissen, welche Wächter bereits aktiv sind.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, liste alle Wächter, deren Spalte aktivierungs_zeitpunkt NICHT leer ist.',
                    'hint': 'Nutze IS NOT NULL für nicht-leere Werte',
                    'sql_goal': 'IS NOT NULL'
                }
            ]
        },
        12: {
            'title': 'Kapitel 12: Die Vielfalt der Blumen',
            'text': '''Wibilia braucht für einen Regenbogen-Trank eine Blume von jeder Farbe, die auf der Sonnenlichtung wächst.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zeige uns alle einzigartigen Farben der Blumen auf der "Sonnenlichtung".',
                    'hint': 'Nutze DISTINCT um doppelte Werte zu entfernen',
                    'sql_goal': 'DISTINCT'
                }
            ]
        },
        13: {
            'title': 'Kapitel 13: Die schnellsten Wichtel',
            'text': '''Nach einem Wichtel-Rennen sollen Maja und Sophie die offizielle Rangliste erstellen, vom schnellsten zum langsamsten.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, sortiere alle Teilnehmer des Wichtel-Rennens aufsteigend nach ihrer laufzeit.',
                    'hint': 'Nutze ORDER BY ASC für aufsteigende Sortierung',
                    'sql_goal': 'ORDER BY ASC'
                }
            ]
        },
        14: {
            'title': 'Kapitel 14: Die ältesten Bäume',
            'text': '''Ein Baumgeist möchte seine drei ältesten Brüder ehren und bittet die Mädchen, sie zu identifizieren.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, sortiere die Bäume im "Alten Hain" absteigend nach ihrem lebensalter.',
                    'hint': 'Nutze ORDER BY DESC für absteigende Sortierung',
                    'sql_goal': 'ORDER BY DESC'
                }
            ]
        },
        15: {
            'title': 'Kapitel 15: Nur die Top 3',
            'text': '''Der Baumgeist ist von der langen Liste überfordert und bittet sie, ihm nur die drei ältesten zu nennen.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zeige uns nur die Top 3 der ältesten Bäume aus dem "Alten Hain".',
                    'hint': 'Nutze LIMIT 3 um nur die ersten 3 Ergebnisse zu zeigen',
                    'sql_goal': 'LIMIT'
                }
            ]
        },
        16: {
            'title': 'Kapitel 16: Die Inventur der Zaubersteine',
            'text': '''Wibilia ist sich sicher, dass ein diebischer Niffler einen ihrer Zaubersteine gestohlen hat. Sie müssen nachzählen.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zähle die exakte Anzahl aller Steine in Wibilias schatztruhe.',
                    'hint': 'Nutze COUNT(*) um alle Zeilen zu zählen',
                    'sql_goal': 'COUNT(*)'
                }
            ]
        },
        17: {
            'title': 'Kapitel 17: Die Zählung der leuchtenden Pilze',
            'text': '''In einer Höhle brauchen sie Licht. Sie müssen herausfinden, wie viele der Pilze eine Leuchtkraft besitzen.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zähle die Pilze in der "Dunkelgrotte", die einen Eintrag in der Spalte leuchtkraft_in_lumen haben.',
                    'hint': 'Nutze COUNT(spaltenname) um nur nicht-leere Werte zu zählen',
                    'sql_goal': 'COUNT(spalte)'
                }
            ]
        },
        18: {
            'title': 'Kapitel 18: Die magische Energie',
            'text': '''Ein altes Portal benötigt eine Gesamtenergiemenge von 1000 Einheiten. Sie müssen die Energie ihrer gesammelten Kristalle summieren.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, summiere die energiepunkte aller Kristalle in unserem Inventar.',
                    'hint': 'Nutze SUM(spaltenname) um Werte zu addieren',
                    'sql_goal': 'SUM()'
                }
            ]
        },
        19: {
            'title': 'Kapitel 19: Das Durchschnittsalter der Waldgeister',
            'text': '''Sie werden zu einem Rat der Waldgeister eingeladen und möchten aus Höflichkeit wissen, wie alt die Anwesenden im Durchschnitt sind.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, berechne das Durchschnittsalter aller Mitglieder des "Rat der Weisen".',
                    'hint': 'Nutze AVG(spaltenname) um den Durchschnitt zu berechnen',
                    'sql_goal': 'AVG()'
                }
            ]
        },
        20: {
            'title': 'Kapitel 20: Der kleinste Edelstein',
            'text': '''Ein Kobold hat den winzigsten Edelstein aus einer Mine gestohlen. Sie müssen seine Größe herausfinden, um ihn identifizieren zu können.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, finde die kleinste größe_in_mm unter allen Edelsteinen in der "Kristallmine".',
                    'hint': 'Nutze MIN(spaltenname) um den kleinsten Wert zu finden',
                    'sql_goal': 'MIN()'
                }
            ]
        },
        21: {
            'title': 'Kapitel 21: Der höchste Wasserfall',
            'text': '''Eine Legende besagt, dass der Eingang zu einem Feenreich hinter dem höchsten Wasserfall der Region liegt.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, was ist die maximale höhe_in_metern eines Wasserfalls im "Riesengebirge"?',
                    'hint': 'Nutze MAX(spaltenname) um den größten Wert zu finden',
                    'sql_goal': 'MAX()'
                }
            ]
        },
        22: {
            'title': 'Kapitel 22: Die Kreaturen nach Gattung',
            'text': '''Wibilia hat den Überblick verloren. Sie möchte wissen, wie viele Tiere sie von jeder Gattung in ihrem magischen Bestiarium hat.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zähle die Anzahl der Kreaturen für jede gattung.',
                    'hint': 'Nutze GROUP BY um nach Kategorien zu gruppieren',
                    'sql_goal': 'GROUP BY'
                }
            ]
        },
        23: {
            'title': 'Kapitel 23: Die ertragreichen Regionen',
            'text': '''Sie suchen nach einer seltenen Mondblume. Sie blüht nur in Gebieten, in denen es mehr als 5 magische Quellen gibt.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zeige uns die Waldregionen, die MEHR ALS 5 magische Quellen haben.',
                    'hint': 'Nutze HAVING mit COUNT(*) > 5 nach GROUP BY',
                    'sql_goal': 'HAVING'
                }
            ]
        },
        24: {
            'title': 'Kapitel 24: Wer isst was?',
            'text': '''Im Wald herrscht Unruhe, weil die Tiere das falsche Futter fressen. Maja und Sophie müssen eine Futterliste erstellen.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, verbinde die Tabelle kreaturen mit leibspeisen, um eine Liste zu erstellen, die zeigt, welche Kreatur welche Speise bevorzugt.',
                    'hint': 'Nutze INNER JOIN um Tabellen zu verbinden',
                    'sql_goal': 'INNER JOIN'
                }
            ]
        },
        25: {
            'title': 'Kapitel 25: Alle Gnome und ihre Werkzeuge',
            'text': '''Der Gnom-Vorarbeiter braucht eine Inventurliste. Er will alle Gnome sehen, und falls sie ein Werkzeug haben, soll dieses auch angezeigt werden.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, liste alle Gnome und ihre Werkzeuge auf. Zeige auch die Gnome an, die gerade kein Werkzeug besitzen.',
                    'hint': 'Nutze LEFT JOIN um alle Einträge der linken Tabelle zu behalten',
                    'sql_goal': 'LEFT JOIN'
                }
            ]
        },
        26: {
            'title': 'Kapitel 26: Alle Tränke und ihre Brauer',
            'text': '''Sie finden ein altes Rezeptbuch und wollen wissen, welche Tränke darin von bekannten Hexenmeistern stammen.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, liste alle Tränke aus dem Buch auf und zeige den Namen des Braumeisters, falls er in unserer Hexenmeister-Tabelle existiert.',
                    'hint': 'Nutze RIGHT JOIN um alle Einträge der rechten Tabelle zu behalten',
                    'sql_goal': 'RIGHT JOIN'
                }
            ]
        },
        27: {
            'title': 'Kapitel 27: Das große Festmahl',
            'text': '''Für ein Fest des Waldes müssen sie herausfinden, welche Gäste eingeladen sind und welche Speisen verfügbar sind, um alle möglichen Kombinationen und auch Gäste ohne Lieblingsspeise (und umgekehrt) zu sehen.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, erstelle eine vollständige Liste aller eingeladenen gäste und aller speisen und zeige ihre Zuordnungen, falls vorhanden.',
                    'hint': 'Nutze FULL OUTER JOIN für eine vollständige Verbindung',
                    'sql_goal': 'FULL OUTER JOIN'
                }
            ]
        },
        28: {
            'title': 'Kapitel 28: Die chaotische Magie',
            'text': '''Wibilias Zauberlehrling hat versehentlich jede Zutat mit jedem Zauberspruch kombiniert. Um das Chaos zu verstehen, müssen sie sich alle möglichen Kombinationen ansehen.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zeige uns das Ergebnis der Kreuzung aller zutaten mit allen zaubersprüchen.',
                    'hint': 'Nutze CROSS JOIN für alle Kombinationen',
                    'sql_goal': 'CROSS JOIN'
                }
            ]
        },
        29: {
            'title': 'Kapitel 29: Die Verbindung über den Namen',
            'text': '''Sie müssen die Tabellen orte und magie_signaturen verbinden. Glücklicherweise heißt die Verbindungspalte in beiden Tabellen ort_id.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, verbinde orte und magie_signaturen über ihre gemeinsame Spalte.',
                    'hint': 'Nutze JOIN ... USING wenn beide Tabellen die gleiche Spaltennamen haben',
                    'sql_goal': 'JOIN ... USING'
                }
            ]
        },
        30: {
            'title': 'Kapitel 30: Die explizite Verbindung',
            'text': '''Die Tabellen bewohner und haustiere sollen verbunden werden, aber die Spalten heißen bewohner.id und haustiere.besitzer_id.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, verbinde die Bewohner mit ihren Haustieren über ihre unterschiedlichen ID-Spalten.',
                    'hint': 'Nutze JOIN ... ON für explizite Verbindungsbedingungen',
                    'sql_goal': 'JOIN ... ON'
                }
            ]
        },
        31: {
            'title': 'Kapitel 31: Die überdurchschnittlich alten Kreaturen',
            'text': '''Sie müssen einen weisen Rat von einer Kreatur einholen, die älter ist als der Durchschnitt aller Waldbewohner.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, finde die Namen der Kreaturen, deren Lebensalter höher ist als das Durchschnittsalter.',
                    'hint': 'Nutze eine Subquery mit AVG() in der WHERE-Klausel',
                    'sql_goal': 'Subquery'
                }
            ]
        },
        32: {
            'title': 'Kapitel 32: Eine temporäre Sicht',
            'text': '''Eine komplexe Aufgabe erfordert die Analyse der Bewohner des Nordwaldes. Sie lernen, mit WITH zuerst die relevante Gruppe zu definieren.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, erstelle eine temporäre Sicht der Nordwaldbewohner und zeige mir dann die häufigste Gattung aus dieser Gruppe.',
                    'hint': 'Nutze WITH um eine temporäre Tabelle zu erstellen',
                    'sql_goal': 'WITH'
                }
            ]
        },
        33: {
            'title': 'Kapitel 33: Logik im Ergebnis',
            'text': '''Sie müssen eine Liste von Pflanzen für Wibilia erstellen und diese je nach Giftigkeit klar kennzeichnen.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, liste alle Pflanzen auf und füge eine Spalte "Risiko" hinzu: "Hoch" wenn giftig=1, "Gering" wenn giftig=0.',
                    'hint': 'Nutze CASE WHEN für bedingte Logik',
                    'sql_goal': 'CASE'
                }
            ]
        },
        34: {
            'title': 'Kapitel 34: Alle magischen Dinge',
            'text': '''Für eine Inventur müssen sie eine einzige Liste aller magischen Gegenstände erstellen, egal ob es sich um Steine aus der edelsteine-Tabelle oder Kräuter aus der kräuter-Tabelle handelt.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, erstelle eine kombinierte Liste der Namen aller magischen Edelsteine und aller magischen Kräuter.',
                    'hint': 'Nutze UNION um zwei Abfragen zu verbinden (ohne Duplikate)',
                    'sql_goal': 'UNION'
                }
            ]
        },
        35: {
            'title': 'Kapitel 35: Die komplette Inventur, mit Duplikaten',
            'text': '''Wibilia will die exakte Anzahl aller Gegenstände aus zwei verschiedenen Truhen wissen, auch wenn die gleichen Gegenstände in beiden Truhen liegen.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, liste alle Gegenstände aus truhe1 und truhe2 auf, ohne Duplikate zu entfernen.',
                    'hint': 'Nutze UNION ALL um alle Ergebnisse zu behalten',
                    'sql_goal': 'UNION ALL'
                }
            ]
        },
        36: {
            'title': 'Kapitel 36: Was haben sie gemeinsam?',
            'text': '''Ein Gnom und eine Fee streiten sich, wer die selteneren Blumen kennt. Maja und Sophie sollen die Blumen finden, die BEIDE kennen.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zeige uns die Schnittmenge der Blumen, die in der gnom_liste und der feen_liste stehen.',
                    'hint': 'Nutze INTERSECT um gemeinsame Werte zu finden',
                    'sql_goal': 'INTERSECT'
                }
            ]
        },
        37: {
            'title': 'Kapitel 37: Was ist einzigartig?',
            'text': '''Wibilia möchte ihre Zauberspruch-Sammlung erweitern und wissen, welche Sprüche der Magier Gilius kennt, die sie noch nicht in ihrem Buch hat.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, zeige alle Sprüche aus Gilius\' Buch, die NICHT in Wibilias Buch stehen.',
                    'hint': 'Nutze EXCEPT um Unterschiede zu finden',
                    'sql_goal': 'EXCEPT'
                }
            ]
        },
        38: {
            'title': 'Kapitel 38: Die Geburt einer neuen Blume',
            'text': '''Durch Magie züchten Maja und Sophie eine neue Blume, die "Sternenlilie". Damit sie im Wald überleben kann, muss sie in der offiziellen Flora-Datenbank registriert werden.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, wir haben eine neue Blume erschaffen! Füge eine neue Zeile in die flora-Tabelle ein: Name "Sternenlilie", Typ "Blume", Farbe "silber".',
                    'hint': 'Nutze INSERT INTO um neue Daten hinzuzufügen',
                    'sql_goal': 'INSERT INTO'
                }
            ]
        },
        39: {
            'title': 'Kapitel 39: Die Heilung des verfluchten Golems',
            'text': '''Sie finden einen traurigen Stein-Golem, dessen Zustand in der wächter-Tabelle als "verflucht" vermerkt ist. Nachdem sie ihm ein Heilmittel geben, dürfen sie seinen Zustand im Orakel-Kristall aktualisieren.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, wir haben den Golem "Bröckel" geheilt! Ändere seinen status in der wächter-Tabelle von "verflucht" auf "geheilt".',
                    'hint': 'Nutze UPDATE SET um bestehende Daten zu ändern',
                    'sql_goal': 'UPDATE'
                }
            ]
        },
        40: {
            'title': 'Kapitel 40: Das Löschen des Leidens',
            'text': '''Die Quelle des Fluchs ist ein Eintrag in der Tabelle uralte_flueche. Der geheilte Golem gibt ihnen die Erlaubnis, diesen Eintrag für immer zu entfernen und den Wald zu reinigen. Dies ist ihre letzte, mächtigste Tat.

Nach der Ausführung des Befehls leuchtet der ganze Wald auf. Der Orakel-Kristall bedankt sich bei Maja und Sophie. In einer Truhe finden sie das "Amulett der Freundschaft und des Wissens", das Symbol ihres unglaublichen Abenteuers. Sie haben nicht nur dem Wald geholfen, sondern auch eine mächtige neue Sprache gelernt.''',
            'tasks': [
                {
                    'id': 1,
                    'description': 'Orakel, der Fluch ist gebrochen! Lösche den Eintrag aus der uralte_flueche-Tabelle, dessen Name "Fluch des ewigen Grolls" ist.',
                    'hint': 'Nutze DELETE FROM um Daten zu entfernen',
                    'sql_goal': 'DELETE'
                }
            ]
        }
    }
    
    return jsonify(stories.get(chapter, {'title': 'Kapitel nicht gefunden', 'text': '', 'tasks': []}))

@app.route('/static/Bilder/<filename>')
def serve_image(filename):
    """Liefert Bilder aus dem Bilder-Ordner"""
    return send_from_directory('Bilder', filename)

@app.route('/bilder/<filename>')
def serve_image_alt(filename):
    """Alternative Bildroute für /bilder/"""
    return send_from_directory('Bilder', filename)

@app.route('/Bilder/<filename>')
def serve_image_capital(filename):
    """Bildroute für /Bilder/ (Großschreibung)"""
    return send_from_directory('Bilder', filename)

@app.route('/test')
def test():
    return "Flask Server läuft erfolgreich!"

@app.route('/api/tables')
def show_tables():
    """Zeigt alle Tabellen der Datenbank"""
    try:
        conn = sqlite3.connect('adventure.db')
        cursor = conn.cursor()
        
        # Hole alle Tabellennamen
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        result_html = """
        <!DOCTYPE html>
        <html lang="de">
        <head>
            <meta charset="UTF-8">
            <title>SQL Adventure - Datenbank Übersicht</title>
            <style>
                body { font-family: Arial; background: linear-gradient(135deg, #667eea, #764ba2); color: white; padding: 20px; }
                .table-container { background: rgba(255,255,255,0.1); border-radius: 10px; padding: 20px; margin: 20px 0; }
                table { width: 100%; border-collapse: collapse; background: rgba(255,255,255,0.2); border-radius: 5px; }
                th, td { padding: 10px; border: 1px solid rgba(255,255,255,0.3); text-align: left; }
                th { background: rgba(255,255,255,0.3); font-weight: bold; }
                h1, h2 { text-align: center; }
            </style>
        </head>
        <body>
            <h1>🗄️ SQL Adventure - Datenbank Übersicht</h1>
        """
        
        for table_name in tables:
            table = table_name[0]
            if table != 'sqlite_sequence':  # Systemtabelle ausschließen
                result_html += f"<div class='table-container'><h2>📋 Tabelle: {table}</h2>"
                
                # Zeige Tabellenstruktur
                cursor.execute(f"PRAGMA table_info({table});")
                columns = cursor.fetchall()
                
                result_html += "<h3>Spalten:</h3><table><tr><th>Name</th><th>Typ</th></tr>"
                for col in columns:
                    result_html += f"<tr><td>{col[1]}</td><td>{col[2]}</td></tr>"
                result_html += "</table>"
                
                # Zeige erste 5 Einträge
                cursor.execute(f"SELECT * FROM {table} LIMIT 5;")
                rows = cursor.fetchall()
                
                if rows:
                    result_html += "<h3>Beispieldaten (erste 5 Einträge):</h3><table><tr>"
                    for col in columns:
                        result_html += f"<th>{col[1]}</th>"
                    result_html += "</tr>"
                    
                    for row in rows:
                        result_html += "<tr>"
                        for item in row:
                            result_html += f"<td>{item}</td>"
                        result_html += "</tr>"
                    result_html += "</table>"
                
                result_html += "</div>"
        
        result_html += """
            <p style="text-align: center; margin-top: 30px;">
                <a href="/" style="color: #ffeb3b; text-decoration: none; font-size: 18px;">🏠 Zurück zur Startseite</a>
            </p>
        </body>
        </html>
        """
        
        conn.close()
        return result_html
        
    except Exception as e:
        return f"Fehler beim Laden der Datenbank: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
