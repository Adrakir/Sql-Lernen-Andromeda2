#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
SQL Adventure Game Collection - Hauptmenü
Zentrale Startseite für alle 3 SQL-Lernspiele
"""

from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__, static_folder='static', static_url_path='/static')

@app.route('/')
def main_menu():
    """Hauptmenü mit Auswahl aller SQL-Spiele"""
    return render_template('main_menu.html')

@app.route('/bilder/<path:filename>')
def serve_images(filename):
    """Serviert Bilder aus dem Bilder-Ordner"""
    return send_from_directory('Bilder', filename)

@app.route('/bilder2/<path:filename>')
def serve_images2(filename):
    """Serviert Bilder aus dem Bilder2-Ordner"""
    return send_from_directory('Bilder2', filename)

@app.route('/bilder3/<path:filename>')
def serve_images3(filename):
    """Serviert Bilder aus dem Bilder3-Ordner"""
    return send_from_directory('Bilder3', filename)

if __name__ == '__main__':
    print("🎮 SQL Adventure Game Collection")
    print("=" * 50)
    print("🌟 Drei spannende SQL-Lernspiele für Schüler!")
    print("")
    print("📍 Hauptmenü: http://localhost:3000")
    print("")
    print("🎯 Verfügbare Spiele:")
    print("   1. Maja & Sophie (Hexe Wald) - Port 5000")
    print("   2. Maja & Sophie (Spiel 1) - Port 5001") 
    print("   3. Mission Andromeda (Elara) - Port 5002")
    print("")
    print("🛑 Zum Beenden: Strg+C drücken")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=3000)
