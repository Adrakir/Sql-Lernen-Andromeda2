# 🚀 SQL-Spiele Schnellstart-Anleitung

## 🎮 Beide Spiele in 3 Minuten starten!

### ✅ Schritt 1: Erstes Spiel starten
```bash
# Terminal/Eingabeaufforderung öffnen
python app_final.py
```
**Resultat:** `* Running on http://127.0.0.1:5000` ✅

### ✅ Schritt 2: Zweites Spiel starten  
```bash
# NEUES Terminal öffnen (erstes offen lassen!)
python mission_andromeda.py
```
**Resultat:** `* Running on http://127.0.0.1:5002` ✅

### ✅ Schritt 3: Browser öffnen
**Zwei Tabs erstellen:**
- **Tab 1:** http://localhost:5000 (Wald-Adventure)
- **Tab 2:** http://localhost:5002 (Weltraum-Adventure)

---

## 🎯 Die beiden SQL-Abenteuer

### 🌸 Spiel 1: Maja & Sophie im Zauberwald
- **URL:** http://localhost:5000
- **Schwierigkeit:** ⭐⭐⭐ Fortgeschritten  
- **Dauer:** 4-6 Stunden (40 Kapitel)
- **Thema:** Märchenwald mit Hexe und Orakel-Kristall
- **SQL:** Alle Grundlagen bis fortgeschrittene JOINs

### 🚀 Spiel 2: Mission Andromeda im Weltraum
- **URL:** http://localhost:5002  
- **Schwierigkeit:** ⭐⭐ Mittel
- **Dauer:** 2-3 Stunden (19 Kapitel)
- **Thema:** Science-Fiction auf fremdem Planeten
- **SQL:** Grundlagen bis Aggregat-Funktionen

---

## 🎮 Empfohlene Spielweise

### 🎯 Für Anfänger
1. **Start:** Mission Andromeda (einfacher)
2. **Dann:** Maja & Sophie (herausfordernder)

### 🎯 Für Fortgeschrittene  
1. **Start:** Maja & Sophie (komplex)
2. **Entspannung:** Mission Andromeda (weniger komplex)

### 🎯 Für Klassenverbände
- **Beide parallel** verfügbar
- **Schüler wählen** je nach Interesse (Märchen vs. Sci-Fi)
- **Lehrer überwacht** beide Spiele gleichzeitig

---

## ⚠️ Häufige Probleme & Lösungen

### 🔧 "Python nicht gefunden"
```bash
# Alternative Befehle testen:
python3 app_final.py
py app_final.py
```

### 🔧 "Port bereits belegt"
```bash
# Laufende Prozesse beenden:
# Windows:
netstat -ano | findstr :5000
taskkill /PID [Nummer] /F

# Linux/Mac:
lsof -ti:5000 | xargs kill -9
```

### 🔧 "Spiel lädt nicht"
1. **Browser-Cache leeren** (Strg+F5)
2. **Anderes Browser-Tab** probieren
3. **Server neu starten** (Strg+C, dann erneut starten)

### 🔧 "Zwei Terminals?"
- **Windows:** Neue Eingabeaufforderung öffnen
- **VS Code:** Plus-Symbol im Terminal-Bereich
- **Mac/Linux:** Neues Terminal-Fenster (Cmd+N / Strg+Shift+N)

---

## 🛑 Spiele beenden

### 💾 Fortschritt wird automatisch gespeichert!
```bash
# In jedem Terminal einzeln:
Strg + C

# Oder Browser einfach schließen
```

---

## 🎓 Für Lehrkräfte

### 📊 Klassen-Setup
```bash
# IP-Adresse herausfinden:
ipconfig        # Windows  
ifconfig        # Mac/Linux

# Schüler verwenden dann:
http://[IHRE-IP]:5000    # Wald-Spiel
http://[IHRE-IP]:5002    # Weltraum-Spiel
```

### 📈 Fortschritt verfolgen
- Beide Spiele loggen SQL-Abfragen
- Kapitel-Fortschritt wird angezeigt
- Hilfe-Nutzung wird gezählt

---

## 🎉 Viel Spaß beim SQL-Lernen!

**🌟 Tipp:** Wechseln Sie zwischen den Spielen, wenn Sie eine Pause brauchen!

**📞 Support:** Bei Problemen schauen Sie in die ausführliche `README.md`
