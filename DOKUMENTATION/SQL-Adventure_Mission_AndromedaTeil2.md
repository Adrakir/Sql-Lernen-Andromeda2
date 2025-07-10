
# SQL-Adventure: "Mission Andromeda – Rueckflug ins Leben"

## Rahmenhandlung
**Protagonist:** Lio, 17 Jahre alt, blond, schlank – erwacht auf einem fremden Planeten nach einem Raumschiffabsturz. Nur ein Tablet mit Zugang zu einer SQL-Datenbank funktioniert noch. Ziel: Überleben, Ressourcen sichern, Raumschiff reparieren und den Heimweg zur Erde antreten – ausschließlich durch SQL-Kommandos.

---

## Kapiteluebersicht (1–30)

| Kapitel | Titel | SQL-Techniken | Aufgabe / Ziel |
|--------|-------|----------------|-----------------|
| 1 | Systemabsturz analysieren | SELECT, WHERE | Finde Ursache des Absturzes in Logdaten |
| 2 | Energiecheck | ORDER BY, LIMIT | Sortiere verfügbare Energiequellen nach Leistung |
| 3 | Wasservorkommen finden | BETWEEN, WHERE | Identifiziere Fundstellen mit hohem Wasseranteil |
| 4 | Notnahrung erkennen | JOIN, WHERE | Kombiniere Pflanzen mit Bodenwerten |
| 5 | Nährwertberechnung | SUM, GROUP BY | Berechne Nährwert verfügbarer Nahrung |
| 6 | Giftpflanzen filtern | NOT IN, EXISTS | Filtere gefährliche Pflanzen aus |
| 7 | Nahrung priorisieren | ORDER BY | Sortiere essbare Pflanzen nach Energiegehalt |
| 8 | Inventar sichten | DISTINCT, COUNT | Was ist im Lager noch vorhanden? |
| 9 | Ersatzteilliste erstellen | GROUP BY, COUNT | Welche Ersatzteile werden mehrfach benötigt? |
| 10 | Fehler lokalisieren | CASE, UPDATE | Markiere fehlerhafte Subsysteme |
| 11 | Energiequellen priorisieren | CASE, ORDER BY | Bewertung verfügbarer Energiearten |
| 12 | Speicherdaten bereinigen | DELETE, WHERE | Entferne beschädigte Logeinträge |
| 13 | Fremdsignale analysieren | LIKE, SUBSTRING | Entschlüssele empfangene Codes |
| 14 | Positionsdaten extrahieren | CAST, CONCAT | Berechne GPS-Koordinaten aus Sensorwerten |
| 15 | Werkbank aktivieren | EXISTS, UPDATE | Werkbank bereitstellen, wenn alle Module da |
| 16 | Werkzeug herstellen | INSERT, SELECT | Baue Werkzeuge aus Einzelteilen |
| 17 | Ersatzteilproduktion | JOIN, HAVING | Berechne Ressourcenverbrauch pro Teil |
| 18 | Luftanalyse | AVG, ROUND | Berechne Durchschnittswerte der Luftqualität |
| 19 | Lebensformen detektieren | MAX, MIN | Bewegung unbekannter Wesen erkennen |
| 20 | Tagesplan generieren | CASE, IF/THEN | Automatisierter Plan basierend auf Bedarf |
| 21 | Notruf vorbereiten | CONCAT, INSERT | Erstelle Signalnachricht und speichere sie |
| 22 | KI-Speicher reaktivieren | IS NULL, UPDATE | Repariere deaktivierte KI-Datenfelder |
| 23 | Wegsimulation | RECURSIVE CTE | Berechne kürzeste Route zur Energiequelle |
| 24 | Verbrauchsprognose | DATE, INTERVAL | Wie lange reichen Vorräte? |
| 25 | Rückflugroute berechnen | RECURSIVE JOIN | Plane Rückflug mit Tankstationen |
| 26 | Datenfehler korrigieren | UPDATE, JOIN | Repariere doppelte oder falsche Daten |
| 27 | Kommunikation testen | OUTER JOIN, IS NULL | Prüfe Verbindungsfehler zwischen Systemen |
| 28 | Schutz aktivieren | IF EXISTS, UPDATE | Aktiviere Schild bei erkannter Bedrohung |
| 29 | Missionslog speichern | TIMESTAMP, INSERT | Schließe Missionsbericht ab |
| 30 | Startfreigabe | Komplexabfrage | Führe finalen Start bei erfüllten Bedingungen durch |

---


# SQL-Adventure: "Mission Andromeda – Rueckflug ins Leben"

## Rahmenhandlung
**Protagonist:** Lio, 17 Jahre alt, blond, schlank – erwacht auf einem fremden Planeten nach einem Raumschiffabsturz. Nur ein Tablet mit Zugang zu einer SQL-Datenbank funktioniert noch. Ziel: Überleben, Ressourcen sichern, Raumschiff reparieren und den Heimweg zur Erde antreten – ausschließlich durch SQL-Kommandos.

---

# SQL-Adventure: "Mission Andromeda – Rueckflug ins Leben"

## Rahmenhandlung

**Protagonist:** Lio, 17 Jahre alt, blond, schlank – erwacht auf einem fremden Planeten nach einem Raumschiffabsturz. Nur ein Tablet mit Zugang zu einer SQL-Datenbank funktioniert noch. Ziel: Überleben, Ressourcen sichern, Raumschiff reparieren und den Heimweg zur Erde antreten – ausschließlich durch SQL-Kommandos.

---

## Kapitelübersicht (1–30)

| Kapitel | Titel                       | SQL-Techniken       | Aufgabe / Ziel                                      |
| ------- | --------------------------- | ------------------- | --------------------------------------------------- |
| 1       | Systemabsturz analysieren   | SELECT, WHERE       | Finde Ursache des Absturzes in Logdaten             |
| 2       | Energiecheck                | ORDER BY, LIMIT     | Sortiere verfügbare Energiequellen nach Leistung    |
| 3       | Wasservorkommen finden      | BETWEEN, WHERE      | Identifiziere Fundstellen mit hohem Wasseranteil    |
| 4       | Notnahrung erkennen         | JOIN, WHERE         | Kombiniere Pflanzen mit Bodenwerten                 |
| 5       | Nährwertberechnung          | SUM, GROUP BY       | Berechne Nährwert verfügbarer Nahrung               |
| 6       | Giftpflanzen filtern        | NOT IN, EXISTS      | Filtere gefährliche Pflanzen aus                    |
| 7       | Nahrung priorisieren        | ORDER BY            | Sortiere essbare Pflanzen nach Energiegehalt        |
| 8       | Inventar sichten            | DISTINCT, COUNT     | Was ist im Lager noch vorhanden?                    |
| 9       | Ersatzteilliste erstellen   | GROUP BY, COUNT     | Welche Ersatzteile werden mehrfach benötigt?        |
| 10      | Fehler lokalisieren         | CASE, UPDATE        | Markiere fehlerhafte Subsysteme                     |
| 11      | Energiequellen priorisieren | CASE, ORDER BY      | Bewertung verfügbarer Energiearten                  |
| 12      | Speicherdaten bereinigen    | DELETE, WHERE       | Entferne beschädigte Logeinträge                    |
| 13      | Fremdsignale analysieren    | LIKE, SUBSTRING     | Entschlüssele empfangene Codes                      |
| 14      | Positionsdaten extrahieren  | CAST, CONCAT        | Berechne GPS-Koordinaten aus Sensorwerten           |
| 15      | Werkbank aktivieren         | EXISTS, UPDATE      | Werkbank bereitstellen, wenn alle Module da         |
| 16      | Werkzeug herstellen         | INSERT, SELECT      | Baue Werkzeuge aus Einzelteilen                     |
| 17      | Ersatzteilproduktion        | JOIN, HAVING        | Berechne Ressourcenverbrauch pro Teil               |
| 18      | Luftanalyse                 | AVG, ROUND          | Berechne Durchschnittswerte der Luftqualität        |
| 19      | Lebensformen detektieren    | MAX, MIN            | Bewegung unbekannter Wesen erkennen                 |
| 20      | Tagesplan generieren        | CASE, IF/THEN       | Automatisierter Plan basierend auf Bedarf           |
| 21      | Notruf vorbereiten          | CONCAT, INSERT      | Erstelle Signalnachricht und speichere sie          |
| 22      | KI-Speicher reaktivieren    | IS NULL, UPDATE     | Repariere deaktivierte KI-Datenfelder               |
| 23      | Wegsimulation               | RECURSIVE CTE       | Berechne kürzeste Route zur Energiequelle           |
| 24      | Verbrauchsprognose          | DATE, INTERVAL      | Wie lange reichen Vorräte?                          |
| 25      | Rückflugroute berechnen     | RECURSIVE JOIN      | Plane Rückflug mit Tankstationen                    |
| 26      | Datenfehler korrigieren     | UPDATE, JOIN        | Repariere doppelte oder falsche Daten               |
| 27      | Kommunikation testen        | OUTER JOIN, IS NULL | Prüfe Verbindungsfehler zwischen Systemen           |
| 28      | Schutz aktivieren           | IF EXISTS, UPDATE   | Aktiviere Schild bei erkannter Bedrohung            |
| 29      | Missionslog speichern       | TIMESTAMP, INSERT   | Schließe Missionsbericht ab                         |
| 30      | Startfreigabe               | Komplexabfrage      | Führe finalen Start bei erfüllten Bedingungen durch |

---

## Kapitel 1–30: Details

### Kapitel 1 – Systemabsturz analysieren

**Story:** Nach dem Aufwachen durchsucht Lio das beschädigte Tablet. Die letzte Systemmeldung ist kryptisch. Er muss herausfinden, warum das Schiff abgestürzt ist.

**Tabellenstruktur:**

```sql
CREATE TABLE logs (
  id INTEGER PRIMARY KEY,
  zeit TIMESTAMP,
  subsystem TEXT,
  message TEXT
);
```

**Ziel:** Finde alle Einträge, die auf einen Fehler im Antriebssystem hinweisen.
**Beispielabfrage:**

```sql
SELECT * FROM logs 
WHERE subsystem = 'Antrieb' AND message LIKE '%Fehler%';
```

---

### Kapitel 2 – Energiecheck

**Story:** Das Tablet zeigt Energiemodule. Lio muss wissen, welches die meisten Ressourcen liefert.

**Tabellenstruktur:**

```sql
CREATE TABLE energiequellen (
  id INTEGER PRIMARY KEY,
  quelle TEXT,
  leistung INTEGER
);
```

**Ziel:** Sortiere alle Energiequellen nach ihrer Leistung absteigend.
**Beispielabfrage:**

```sql
SELECT * FROM energiequellen 
ORDER BY leistung DESC;
```

---

### Kapitel 3 – Wasservorkommen finden

**Story:** Lio braucht Wasser. Sensoren haben Bodenproben genommen. Er sucht hohe Feuchtigkeit.

**Tabellenstruktur:**

```sql
CREATE TABLE bodenproben (
  id INTEGER PRIMARY KEY,
  standort TEXT,
  feuchtigkeit INTEGER
);
```

**Ziel:** Zeige alle Standorte mit Feuchtigkeit zwischen 60 und 100.
**Beispielabfrage:**

```sql
SELECT standort FROM bodenproben
WHERE feuchtigkeit BETWEEN 60 AND 100;
```

---

### Kapitel 4 – Notnahrung erkennen

**Story:** Pflanzen wurden gescannt. Einige sind essbar, andere giftig. Lio will sicher essen.

**Tabellenstruktur:**

```sql
CREATE TABLE flora (
  id INTEGER PRIMARY KEY,
  name TEXT,
  essbar BOOLEAN,
  giftig BOOLEAN,
  standort TEXT
);
```

**Ziel:** Gib alle essbaren und ungiftigen Pflanzen aus.
**Beispielabfrage:**

```sql
SELECT name FROM flora
WHERE essbar = TRUE AND giftig = FALSE;
```

---

### Kapitel 5 – Nährwertberechnung

**Story:** Lio will effizient essen. Er kennt nun Pflanzen mit Energieangaben.

**Tabellenstruktur:**

```sql
CREATE TABLE nahrung (
  id INTEGER PRIMARY KEY,
  name TEXT,
  energie INTEGER
);
```

**Ziel:** Berechne die Gesamtenergie aller Nahrungsmittel.
**Beispielabfrage:**

```sql
SELECT SUM(energie) AS gesamtenergie FROM nahrung;
```

---

### Kapitel 6 – Giftpflanzen filtern
**Story:** Einige Pflanzen auf dem Planeten sind täuschend schön – aber giftig. Lio braucht eine sichere Liste.

**Tabellenstruktur:**
```sql
CREATE TABLE pflanzenanalyse (
  id INTEGER PRIMARY KEY,
  name TEXT,
  giftig BOOLEAN,
  essbar BOOLEAN
);
```

**Ziel:** Finde alle essbaren Pflanzen, die nicht giftig sind.
**Beispielabfrage:**
```sql
SELECT name FROM pflanzenanalyse
WHERE essbar = TRUE AND giftig = FALSE;
```

---

### Kapitel 7 – Nahrung priorisieren
**Story:** Lio hat mehrere Pflanzen zur Auswahl. Welche liefert die meiste Energie?

**Tabellenstruktur:**
```sql
CREATE TABLE essensliste (
  id INTEGER PRIMARY KEY,
  name TEXT,
  energie INTEGER
);
```

**Ziel:** Liste alle Nahrungsmittel absteigend nach Energie.
**Beispielabfrage:**
```sql
SELECT name, energie FROM essensliste
ORDER BY energie DESC;
```

---

### Kapitel 8 – Inventar sichten
**Story:** Lio durchsucht das Lager nach Verwendbarem. Er muss wissen, was noch da ist.

**Tabellenstruktur:**
```sql
CREATE TABLE inventar (
  id INTEGER PRIMARY KEY,
  artikel TEXT,
  menge INTEGER
);
```

**Ziel:** Zeige alle unterschiedlichen Artikel mit ihrer Anzahl.
**Beispielabfrage:**
```sql
SELECT artikel, COUNT(*) AS anzahl FROM inventar
GROUP BY artikel;
```

---

### Kapitel 9 – Ersatzteilliste erstellen
**Story:** Um das Schiff zu reparieren, braucht Lio einen Überblick über benötigte Bauteile.

**Tabellenstruktur:**
```sql
CREATE TABLE fehlteile (
  id INTEGER PRIMARY KEY,
  teil TEXT
);
```

**Ziel:** Gruppiere und zähle alle fehlenden Teile nach Typ.
**Beispielabfrage:**
```sql
SELECT teil, COUNT(*) AS anzahl FROM fehlteile
GROUP BY teil;
```

---

### Kapitel 10 – Fehler lokalisieren
**Story:** Die Selbstdiagnose des Bordcomputers listet verdächtige Module. Welche Systeme sind defekt?

**Tabellenstruktur:**
```sql
CREATE TABLE systemstatus (
  id INTEGER PRIMARY KEY,
  system TEXT,
  status TEXT
);
```

**Ziel:** Setze alle Systeme mit Status 'defekt' auf 'in Bearbeitung'.
**Beispielabfrage:**
```sql
UPDATE systemstatus
SET status = 'in Bearbeitung'
WHERE status = 'defekt';
```

### Kapitel 11 – Energiequellen priorisieren
**Story:** Das Raumschiff braucht eine stabile Stromversorgung. Lio muss die zuverlässigsten Quellen auswählen und priorisieren.

**Tabellenstruktur:**
```sql
CREATE TABLE energiequellen (
  id INTEGER PRIMARY KEY,
  quelle TEXT,
  status TEXT,
  leistung INTEGER
);
```

**Ziel:** Gib eine Liste der Energiequellen aus, gruppiert nach Status, mit Priorisierung nach Leistung.
**Beispielabfrage:**
```sql
SELECT quelle,
       CASE 
         WHEN status = 'aktiv' THEN 1
         WHEN status = 'instabil' THEN 2
         ELSE 3
       END AS prioritaet
FROM energiequellen
ORDER BY prioritaet, leistung DESC;
```

---

### Kapitel 12 – Speicherdaten bereinigen
**Story:** Viele Systemlogs sind beschädigt oder veraltet. Lio möchte die Datenbank bereinigen, damit neue Logs Platz haben.

**Tabellenstruktur:**
```sql
CREATE TABLE systemlogs (
  id INTEGER PRIMARY KEY,
  logdatum DATE,
  fehlercode TEXT
);
```

**Ziel:** Lösche alle Logs, die älter als 30 Tage sind.
**Beispielabfrage:**
```sql
DELETE FROM systemlogs
WHERE logdatum < DATE('now', '-30 days');
```

---

### Kapitel 13 – Fremdsignale analysieren
**Story:** Lio empfängt seltsame Codes, vielleicht von anderen Lebewesen oder alten Sonden. Er muss Teile der Signale entschlüsseln.

**Tabellenstruktur:**
```sql
CREATE TABLE funksignale (
  id INTEGER PRIMARY KEY,
  code TEXT
);
```

**Ziel:** Extrahiere die Signalkennung (z. B. ersten 5 Zeichen) aus jedem Code.
**Beispielabfrage:**
```sql
SELECT SUBSTR(code, 1, 5) AS kennung FROM funksignale;
```

---

### Kapitel 14 – Positionsdaten extrahieren
**Story:** Um sich besser zu orientieren, benötigt Lio die exakten Koordinaten aus den Sensorwerten.

**Tabellenstruktur:**
```sql
CREATE TABLE sensordaten (
  id INTEGER PRIMARY KEY,
  x REAL,
  y REAL,
  z REAL
);
```

**Ziel:** Gib Koordinaten in der Form "X:x/Y:y/Z:z" für jeden Eintrag aus.
**Beispielabfrage:**
```sql
SELECT 'X:' || x || '/Y:' || y || '/Z:' || z AS koordinaten FROM sensordaten;
```

---

### Kapitel 15 – Werkbank aktivieren
**Story:** Lio hat Teile gefunden – aber die Werkbank bleibt inaktiv. Nur wenn alle Module vorhanden sind, lässt sie sich starten.

**Tabellenstruktur:**
```sql
CREATE TABLE module (
  id INTEGER PRIMARY KEY,
  name TEXT,
  vorhanden BOOLEAN
);

CREATE TABLE werkbank (
  status TEXT
);
```

**Ziel:** Aktiviere die Werkbank nur, wenn alle Module vorhanden sind.
**Beispielabfrage:**
```sql
UPDATE werkbank
SET status = 'aktiv'
WHERE NOT EXISTS (
  SELECT 1 FROM module WHERE vorhanden = FALSE
);
```
## Kapitel 16 – Werkzeug herstellen
**Story:** Mit aktivierter Werkbank kann Lio endlich Werkzeuge bauen – wenn er die richtigen Teile hat.

**Tabellenstruktur:**
```sql
CREATE TABLE teile (
  id INTEGER PRIMARY KEY,
  name TEXT,
  typ TEXT
);

CREATE TABLE werkzeuge (
  id INTEGER PRIMARY KEY,
  name TEXT
);
```

**Ziel:** Füge ein neues Werkzeug „Multischlüssel“ ein, falls alle notwendigen Teile vom Typ 'Schlüssel' vorhanden sind.
**Beispielabfrage:**
```sql
INSERT INTO werkzeuge (name)
SELECT 'Multischlüssel'
WHERE EXISTS (
  SELECT 1 FROM teile WHERE typ = 'Schlüssel'
);
```

---

### Kapitel 17 – Ersatzteilproduktion
**Story:** Lio erkennt: Einzelteile allein reichen nicht. Er muss sie kombinieren, um benötigte Ersatzteile herzustellen.

**Tabellenstruktur:**
```sql
CREATE TABLE rohstoffe (
  id INTEGER PRIMARY KEY,
  bezeichnung TEXT,
  menge INTEGER
);

CREATE TABLE rezepturen (
  id INTEGER PRIMARY KEY,
  produkt TEXT,
  rohstoff TEXT,
  menge_pro_stueck INTEGER
);
```

**Ziel:** Finde alle Produkte, für die genügend Rohstoffe vorhanden sind (mindestens 3 Stück pro Teil).
**Beispielabfrage:**
```sql
SELECT r.produkt 
FROM rezepturen r
JOIN rohstoffe rs ON r.rohstoff = rs.bezeichnung
GROUP BY r.produkt
HAVING MIN(rs.menge / r.menge_pro_stueck) >= 3;
```

---

### Kapitel 18 – Luftanalyse
**Story:** Lio überprüft die Atmosphäre. Zu hohe Schadstoffwerte wären lebensgefährlich.

**Tabellenstruktur:**
```sql
CREATE TABLE luftwerte (
  id INTEGER PRIMARY KEY,
  sensor TEXT,
  wert REAL
);
```

**Ziel:** Berechne den durchschnittlichen Messwert aller Sensoren.
**Beispielabfrage:**
```sql
SELECT ROUND(AVG(wert), 2) AS durchschnitt FROM luftwerte;
```

---

### Kapitel 19 – Lebensformen detektieren
**Story:** Bewegungen in der Nähe. Lio möchte wissen, ob andere Wesen den Planeten bewohnen.

**Tabellenstruktur:**
```sql
CREATE TABLE bewegungssensoren (
  id INTEGER PRIMARY KEY,
  zeitpunkt DATETIME,
  entfernung INTEGER
);
```

**Ziel:** Finde die größte und kleinste registrierte Entfernung.
**Beispielabfrage:**
```sql
SELECT MAX(entfernung) AS max_distanz, MIN(entfernung) AS min_distanz FROM bewegungssensoren;
```

---

### Kapitel 20 – Tagesplan generieren
**Story:** Lio will seine Energie sinnvoll nutzen. Ein Tagesplan soll Aufgaben priorisieren, je nach Uhrzeit und Bedarf.

**Tabellenstruktur:**
```sql
CREATE TABLE aufgaben (
  id INTEGER PRIMARY KEY,
  beschreibung TEXT,
  prioritaet INTEGER,
  uhrzeit TIME
);
```

**Ziel:** Generiere eine Liste aller Aufgaben, gruppiert nach Priorität und sortiert nach Uhrzeit.
**Beispielabfrage:**
```sql
SELECT * FROM aufgaben
ORDER BY prioritaet ASC, uhrzeit ASC;


### Kapitel 21 – Notruf vorbereiten
**Story:** Lio möchte ein automatisiertes Notrufsignal senden. Es muss formatiert und gespeichert werden.

**Tabellenstruktur:**
```sql
CREATE TABLE notrufe (
  id INTEGER PRIMARY KEY,
  meldung TEXT,
  gesendet BOOLEAN DEFAULT FALSE
);
```

**Ziel:** Erzeuge einen formatierten Notruftext und speichere ihn in der Datenbank.
**Beispielabfrage:**
```sql
INSERT INTO notrufe (meldung)
VALUES ('NOTFALL – Position unbekannt – Energie knapp – Bitte Hilfe!');
```

---

### Kapitel 22 – KI-Speicher reaktivieren
**Story:** Das Bord-KI-Modul ist ausgefallen. Es fehlen Einträge, die wiederhergestellt werden müssen.

**Tabellenstruktur:**
```sql
CREATE TABLE ki_daten (
  id INTEGER PRIMARY KEY,
  befehl TEXT,
  antwort TEXT
);
```

**Ziel:** Setze alle fehlenden Antworten auf einen Standardwert.
**Beispielabfrage:**
```sql
UPDATE ki_daten
SET antwort = 'Bitte erneut eingeben'
WHERE antwort IS NULL;
```

---

### Kapitel 23 – Wegsimulation
**Story:** Lio muss zur nächsten Energiequelle gelangen. Ein Algorithmus berechnet den kürzesten Pfad.

**Tabellenstruktur:**
```sql
CREATE TABLE routen (
  start TEXT,
  ziel TEXT
);
```

**Ziel:** Berechne alle möglichen Pfade von "Basislager" bis "Energiequelle".
**Beispielabfrage:**
```sql
WITH RECURSIVE pfad(start, ziel, tiefe) AS (
  SELECT start, ziel, 1 FROM routen WHERE start = 'Basislager'
  UNION ALL
  SELECT p.ziel, r.ziel, p.tiefe + 1
  FROM pfad p
  JOIN routen r ON p.ziel = r.start
)
SELECT * FROM pfad WHERE ziel = 'Energiequelle';
```

---

### Kapitel 24 – Verbrauchsprognose
**Story:** Die Vorräte werden knapp. Lio muss den zukünftigen Verbrauch einschätzen.

**Tabellenstruktur:**
```sql
CREATE TABLE verbrauch (
  id INTEGER PRIMARY KEY,
  tag DATE,
  menge INTEGER
);
```

**Ziel:** Zeige den Durchschnittsverbrauch pro Tag und wie lange der Vorrat von 100 Einheiten reicht.
**Beispielabfrage:**
```sql
SELECT ROUND(100.0 / AVG(menge), 1) AS tage_reichweite FROM verbrauch;
```

---

### Kapitel 25 – Rückflugroute berechnen
**Story:** Es gibt mehrere mögliche Rückrouten zur Erde. Lio plant eine Route mit möglichst wenigen Zwischenstopps.

**Tabellenstruktur:**
```sql
CREATE TABLE flugrouten (
  von TEXT,
  nach TEXT
);
```

**Ziel:** Ermittle die kürzeste Route von "Planet_X1" bis "Erde".
**Beispielabfrage:**
```sql
WITH RECURSIVE rueckweg(von, nach, schritte) AS (
  SELECT von, nach, 1 FROM flugrouten WHERE von = 'Planet_X1'
  UNION ALL
  SELECT r.nach, f.nach, r.schritte + 1
  FROM rueckweg r
  JOIN flugrouten f ON r.nach = f.von
)
SELECT * FROM rueckweg WHERE nach = 'Erde'
ORDER BY schritte ASC LIMIT 1;
```

---

## Kapitel 26–30: Details

### Kapitel 26 – Datenfehler korrigieren
**Story:** Einige Systemeinträge sind doppelt oder widersprüchlich. Lio will sie bereinigen, bevor sie Schaden anrichten.

**Tabellenstruktur:**
```sql
CREATE TABLE systemeintraege (
  id INTEGER PRIMARY KEY,
  kennung TEXT,
  status TEXT
);
```

**Ziel:** Korrigiere doppelte Kennungen, sodass nur der Eintrag mit dem niedrigsten `id` bestehen bleibt.
**Beispielabfrage:**
```sql
DELETE FROM systemeintraege
WHERE id NOT IN (
  SELECT MIN(id) FROM systemeintraege GROUP BY kennung
);
```

---

### Kapitel 27 – Kommunikation testen
**Story:** Lio testet die Verbindung zwischen allen Bordmodulen. Fehlerhafte oder fehlende Verbindungen sollen erkannt werden.

**Tabellenstruktur:**
```sql
CREATE TABLE module (
  id INTEGER PRIMARY KEY,
  name TEXT
);

CREATE TABLE verbindungen (
  modul_a TEXT,
  modul_b TEXT
);
```

**Ziel:** Zeige alle Module, die in keiner Verbindung vorkommen.
**Beispielabfrage:**
```sql
SELECT name FROM module
WHERE name NOT IN (
  SELECT modul_a FROM verbindungen
  UNION
  SELECT modul_b FROM verbindungen
);
```

---

### Kapitel 28 – Schutz aktivieren
**Story:** Die Sensoren melden eine mögliche Bedrohung. Lio will das Schutzsystem aktivieren, falls die Gefahr real ist.

**Tabellenstruktur:**
```sql
CREATE TABLE gefahrenanalyse (
  id INTEGER PRIMARY KEY,
  typ TEXT,
  bestaetigt BOOLEAN
);

CREATE TABLE schutzsystem (
  status TEXT
);
```

**Ziel:** Aktiviere das Schutzsystem nur, wenn eine bestätigte Gefahr vorliegt.
**Beispielabfrage:**
```sql
UPDATE schutzsystem
SET status = 'aktiv'
WHERE EXISTS (
  SELECT 1 FROM gefahrenanalyse WHERE bestaetigt = TRUE
);
```

---

### Kapitel 29 – Missionslog speichern
**Story:** Lio möchte seine Reise dokumentieren. Ein finaler Logeintrag wird mit aktuellem Zeitstempel gespeichert.

**Tabellenstruktur:**
```sql
CREATE TABLE missionslog (
  id INTEGER PRIMARY KEY,
  eintrag TEXT,
  zeit TIMESTAMP
);
```

**Ziel:** Füge einen neuen Eintrag mit aktuellem Zeitstempel ein.
**Beispielabfrage:**
```sql
INSERT INTO missionslog (eintrag, zeit)
VALUES ('Mission abgeschlossen – Rückflug vorbereitet', CURRENT_TIMESTAMP);
```

---

### Kapitel 30 – Startfreigabe
**Story:** Alle Systeme sind bereit. Der Countdown läuft. Jetzt muss alles geprüft und der Start freigegeben werden.

**Tabellenstruktur:**
```sql
CREATE TABLE systemcheck (
  id INTEGER PRIMARY KEY,
  modul TEXT,
  status TEXT
);

CREATE TABLE startvorgang (
  freigegeben BOOLEAN
);
```

**Ziel:** Gib den Start nur frei, wenn alle Module den Status „bereit“ haben.
**Beispielabfrage:**
```sql
UPDATE startvorgang
SET freigegeben = TRUE
WHERE NOT EXISTS (
  SELECT 1 FROM systemcheck WHERE status != 'bereit'
);
```

---

🎉 **Mission erfolgreich abgeschlossen!** Lio hebt ab und macht sich auf den Weg zurück zur Erde.
