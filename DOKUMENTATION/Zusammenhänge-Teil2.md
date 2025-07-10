Kapitel 1: Systemabsturz analysieren

Story: Lios erste Priorität ist zu verstehen, was passiert ist. In den Tiefen der Datenbank müssen die letzten Logeinträge vor dem Absturz gespeichert sein. Eine Spur im Datensalat könnte die Ursache für die Katastrophe enthüllen.
Lernziel: SELECT, WHERE
Aufgabe: Durchsuche die Systemlogs und finde die kritische Fehlermeldung, die den Absturz ausgelöst hat.
Tabellenstruktur:
SQL

CREATE TABLE system_logs (
  id INTEGER PRIMARY KEY,
  timestamp TEXT,
  subsystem TEXT,
  log_level TEXT,
  message TEXT
);

SQL-Herausforderung: Finde alle Logeinträge des Subsystems 'Antrieb' mit dem log_level 'CRITICAL'.
<br>
[Bild: Nahaufnahme des Tablet-Bildschirms, auf dem SQL-Code zu sehen ist. Im Hintergrund Lios angespanntes Gesicht, das sich im Display spiegelt.]

Kapitel 2: Energiecheck

Story: Stille. Die Notbatterien werden nicht ewig halten. Lio muss dringend herausfinden, welche Energiequellen den Absturz überstanden haben und wie viel Leistung sie noch liefern können. Die Solarpaneele? Die Thermogeneratoren?
Lernziel: ORDER BY, LIMIT
Aufgabe: Finde die stärkste, noch funktionierende Energiequelle.
Tabellenstruktur:
SQL

CREATE TABLE power_sources (
  id INTEGER PRIMARY KEY,
  source_name TEXT,
  status TEXT, -- 'online', 'offline', 'damaged'
  output_kw INTEGER
);

SQL-Herausforderung: Liste alle Energiequellen mit dem Status 'online' nach ihrer Leistung (output_kw) absteigend sortiert und gib nur die oberste aus.
<br>
[Bild: Lio steht vor einer Reihe von beschädigten Energiekonvertern. Eine einzige grüne LED leuchtet und wirft einen Schein auf sein hoffnungsvolles Gesicht.]

Kapitel 3: Wasservorkommen finden

Story: Sein Hals ist trocken. Die Wasservorräte an Bord sind fast aufgebraucht. Glücklicherweise hat das Schiff bei der Bruchlandung einige Bodenproben genommen. Lio muss die Daten der Sensoren analysieren, um eine Wasserquelle zu finden.
Lernziel: BETWEEN, WHERE
Aufgabe: Identifiziere Standorte mit einem vielversprechenden Wasseranteil.
Tabellenstruktur:
SQL

CREATE TABLE soil_samples (
  id INTEGER PRIMARY KEY,
  location_id TEXT,
  sample_depth_m INTEGER,
  moisture_percent INTEGER
);

SQL-Herausforderung: Finde alle location_id, deren Feuchtigkeit (moisture_percent) zwischen 70 und 90 Prozent liegt.
<br>
[Bild: Eine Panoramaaufnahme der fremden Wüste. Im Vordergrund bohrt ein kleiner Roboterarm des Schiffswracks in den Boden. Auf Lios Tablet wird eine Datenzeile grün hervorgehoben.]

Kapitel 4: Notnahrung erkennen

Story: Hunger nagt an Lio. Der Planet ist voller fremdartiger Pflanzen. Der Scanner des Schiffes hat eine Datenbank der lokalen Flora erstellt, aber um sicherzugehen, muss er diese Informationen mit den Bodendaten abgleichen.
Lernziel: JOIN, WHERE
Aufgabe: Finde heraus, welche essbaren Pflanzen an einem sicheren Standort wachsen.
Tabellenstruktur:
SQL

CREATE TABLE flora (
  id INTEGER PRIMARY KEY,
  plant_name TEXT,
  is_edible BOOLEAN,
  is_poisonous BOOLEAN,
  location_id TEXT
);
CREATE TABLE locations (
  id TEXT PRIMARY KEY,
  soil_quality TEXT -- 'rich', 'poor', 'toxic'
);

SQL-Herausforderung: Verknüpfe die Tabellen flora und locations. Gib die Namen aller Pflanzen aus, die essbar und nicht giftig sind und an einem Standort mit soil_quality = 'rich' wachsen.
<br>
[Bild: Lio kniet vor einer seltsamen, leuchtenden Pflanze und vergleicht sie mit den Daten auf seinem Tablet.]

Kapitel 5: Nährwertberechnung

Story: Lio hat eine Liste essbarer Pflanzen. Aber welche gibt ihm die meiste Energie für die bevorstehenden Reparaturen? Er muss die gesammelten Nährwertdaten summieren, um eine strategische Entscheidung zu treffen.
Lernziel: SUM, GROUP BY
Aufgabe: Berechne die Gesamtenergie, die aus den verschiedenen Pflanzenarten verfügbar ist.
Tabellenstruktur:
SQL

CREATE TABLE edible_plants (
  id INTEGER PRIMARY KEY,
  plant_name TEXT,
  energy_kcal INTEGER,
  type TEXT -- 'Frucht', 'Wurzel', 'Blatt'
);

SQL-Herausforderung: Gruppiere die Pflanzen nach ihrem type und berechne die Summe der Kalorien (energy_kcal) für jeden Typ.
<br>
[Bild: Lio hält eine leuchtend blaue, fremdartige Frucht in der Hand. Auf dem Tablet neben ihm ist ein Balkendiagramm zu sehen, das die Energiewerte verschiedener Nahrungstypen anzeigt.]

Kapitel 6: Giftpflanzen filtern

Story: Lio hat gelernt, dass einige Pflanzen essbar sind. Doch es gibt auch gefährliche Doppelgänger. Eine falsche Entscheidung könnte fatal sein. Er muss seine Liste der essbaren Pflanzen mit einer bekannten Liste toxischer Gewächse abgleichen, um jede Gefahr auszuschließen.
Lernziel: NOT IN, EXISTS
Aufgabe: Erstelle eine saubere Liste essbarer Pflanzen, die garantiert nicht in der Gefahrendatenbank auftauchen.
Tabellenstruktur:
SQL

CREATE TABLE potential_food (
  plant_id INTEGER PRIMARY KEY,
  plant_name TEXT
);
CREATE TABLE toxic_plants (
  toxic_id INTEGER PRIMARY KEY,
  plant_name TEXT
);

SQL-Herausforderung: Wähle alle plant_name aus potential_food aus, deren Namen NICHT in der Tabelle toxic_plants vorkommen.
<br>
[Bild: Lios Tablet zeigt zwei Listen nebeneinander. Rote Linien streichen mehrere Einträge aus der linken Liste, die in der rechten Liste auftauchen.]

Kapitel 7: Nahrung priorisieren

Story: Sicher ist sicher. Lio hat nun eine Liste mit garantiert ungiftiger Nahrung. Aber seine Energiereserven sind niedrig. Er muss seine Sammel-Exkursionen so effizient wie möglich gestalten. Welche Pflanze liefert den größten Ertrag pro Aufwand?
Lernziel: ORDER BY
Aufgabe: Sortiere die sicheren, essbaren Pflanzen nach ihrem Energiegehalt, um die beste Wahl zu treffen.
Tabellenstruktur:
SQL

CREATE TABLE safe_food_list (
  id INTEGER PRIMARY KEY,
  plant_name TEXT,
  energy_kcal INTEGER
);

SQL-Herausforderung: Liste alle Pflanzen aus der safe_food_list absteigend nach ihrem energy_kcal-Wert.
<br>
[Bild: Lio packt einen Rucksack. Auf seinem Tablet ist eine sortierte Liste zu sehen, deren oberster Eintrag fett markiert ist: „Kristallknolle | 850 kcal“.]

Kapitel 8: Inventar sichten

Story: Nach der Sicherung von Nahrung und Wasser ist es Zeit für eine Bestandsaufnahme. Was hat den Absturz überlebt? Lio öffnet die Datenbank des Frachtraums, um zu sehen, welche Werkzeuge und Materialien ihm zur Verfügung stehen. Die Liste ist ein Chaos aus doppelten Einträgen und beschädigten Gütern.
Lernziel: DISTINCT, COUNT
Aufgabe: Finde heraus, welche unterschiedlichen Gegenstände im Inventar vorhanden sind und wie viele davon.
Tabellenstruktur:
SQL

CREATE TABLE cargo_hold (
  id INTEGER PRIMARY KEY,
  item_name TEXT,
  status TEXT -- 'intact', 'damaged'
);

SQL-Herausforderung: Zähle, wie viele intakte Exemplare von jedem item_name vorhanden sind. Zeige nur die unterschiedlichen Gegenstände.
<br>
[Bild: Lio leuchtet mit einer Taschenlampe in den dunklen, unordentlichen Frachtraum. Auf seinem Tablet erscheint eine saubere, aggregierte Liste.]

Kapitel 9: Ersatzteilliste erstellen

Story: Die Systemdiagnose hat eine lange Liste von Fehlern ausgespuckt, die auf fehlende Ersatzteile zurückzuführen sind. Lio muss herausfinden, welche Teile am dringendsten benötigt werden, insbesondere jene, die für mehrere Reparaturen erforderlich sind.
Lernziel: GROUP BY, COUNT
Aufgabe: Finde heraus, welche Ersatzteile mehr als einmal benötigt werden, um die Reparaturen zu priorisieren.
Tabellenstruktur:
SQL

CREATE TABLE required_parts (
  id INTEGER PRIMARY KEY,
  system_to_repair TEXT,
  part_name TEXT
);

SQL-Herausforderung: Gruppiere die required_parts nach part_name und zeige nur die Teile an, deren Anzahl größer als 1 ist.
<br>
[Bild: Ein Hologramm eines komplexen Maschinenteils schwebt über Lios Tablet. Daneben steht die Zahl „3“, die anzeigt, wie oft es benötigt wird.]

Kapitel 10: Fehler lokalisieren

Story: Viele Subsysteme melden Fehler, aber die Logeinträge sind nicht eindeutig. Lio beschließt, eine Priorisierung direkt in die Datenbank zu schreiben, um den Überblick zu behalten. Er will kritische Fehler sofort als solche markieren.
Lernziel: CASE, UPDATE
Aufgabe: Markiere fehlerhafte Subsysteme basierend auf ihrer Fehlermeldung, um ihre Priorität zu ändern.
Tabellenstruktur:
SQL

CREATE TABLE system_status (
  id INTEGER PRIMARY KEY,
  subsystem TEXT,
  status_code INTEGER,
  priority TEXT
);

SQL-Herausforderung: Aktualisiere die Tabelle system_status. Setze die priority auf 'CRITICAL', wenn der status_code über 9000 ist, ansonsten auf 'NORMAL'.
<br>
[Bild: Eine lange Liste von Systemen auf dem Tablet. Lio führt einen Befehl aus, und mehrere Zeilen färben sich sofort rot.]

Kapitel 11: Energiequellen priorisieren

Story: Die Energieversorgung ist instabil. Lio muss entscheiden, welche Energiequelle er für die lebenserhaltenden Systeme und welche für die Reparaturen nutzt. Er braucht eine klare, priorisierte Liste.
Lernziel: CASE, ORDER BY
Aufgabe: Bewerte die verfügbaren Energiearten und sortiere sie nach ihrer Zuverlässigkeit und Leistung.
Tabellenstruktur:
SQL

CREATE TABLE power_grid (
  id INTEGER PRIMARY KEY,
  source TEXT,
  stability TEXT, -- 'stable', 'unstable', 'critical'
  output_kw INTEGER
);

SQL-Herausforderung: Gib eine Liste aller Energiequellen aus. Ordne sie zuerst nach Stabilität (stable > unstable > critical) und dann nach Leistung absteigend. Verwende eine CASE-Anweisung, um der Stabilität einen numerischen Wert für die Sortierung zuzuweisen.
<br>
[Bild: Lio steht vor einem Schaltpult und leitet mit einem physischen Schalter Energie um. Sein Tablet zeigt die priorisierte Liste, die seine Entscheidung leitet.]

Kapitel 12: Speicherdaten bereinigen

Story: Die Datenbank ist voller nutzloser Logdateien von vor dem Absturz. Dieser Datenmüll verlangsamt das Tablet und verbraucht wertvollen Speicherplatz. Lio muss aufräumen.
Lernziel: DELETE, WHERE
Aufgabe: Entferne alle veralteten und beschädigten Logeinträge.
Tabellenstruktur:
SQL

CREATE TABLE diagnostic_logs (
  id INTEGER PRIMARY KEY,
  log_date TEXT,
  message TEXT
);

SQL-Herausforderung: Lösche alle Einträge aus diagnostic_logs, deren log_date vor dem Absturzdatum ('2025-06-20') liegt.
<br>
[Bild: Eine Fortschrittsanzeige auf dem Tablet zeigt „Deleting rows...“. Der freie Speicherplatz erhöht sich sichtbar.]

Kapitel 13: Fremdsignale analysieren

Story: Plötzlich knackt es im Empfänger. Ein wiederkehrendes Signal, schwach und verzerrt. Es ist kein bekanntes Protokoll. Ist es eine Rettungskapsel? Eine automatisierte Sonde? Oder etwas völlig anderes? Lio muss das Signalmuster analysieren, um seinen Ursprung zu identifizieren.
Lernziel: LIKE, SUBSTRING
Aufgabe: Entschlüssele die empfangenen Codes, indem du nach einem bekannten Muster suchst und die Kennung extrahierst.
Tabellenstruktur:
SQL

CREATE TABLE signals (
  id INTEGER PRIMARY KEY,
  timestamp TEXT,
  raw_signal TEXT
);

SQL-Herausforderung: Extrahiere die ersten 8 Zeichen (SUBSTRING) als 'sender_id' aus allen Signalen, die die Zeichenkette 'ANDROMEDA' enthalten (LIKE).
<br>
[Bild: Eine Visualisierung von Schallwellen auf Lios Tablet. Eine bestimmte Sequenz leuchtet auf, während Lio konzentriert auf den Bildschirm starrt.]

Kapitel 14: Positionsdaten extrahieren

Story: Um eine Karte der Umgebung zu erstellen, muss Lio die rohen numerischen Sensorwerte in ein lesbares Koordinatenformat umwandeln. Nur so kann er wichtige Orte wie die Wasserquelle oder das Ersatzteillager wiederfinden.
Lernziel: CAST, CONCAT
Aufgabe: Berechne und formatiere GPS-Koordinaten aus den separaten Sensorwerten.
Tabellenstruktur:
SQL

CREATE TABLE sensor_readings (
  id INTEGER PRIMARY KEY,
  pos_x REAL,
  pos_y REAL
);

SQL-Herausforderung: Gib die Positionen als einen einzigen String im Format 'X: [pos_x], Y: [pos_y]' aus. Wandle (CAST) die REAL-Werte bei Bedarf in Text um.
<br>
[Bild: Auf Lios Tablet entsteht langsam eine 2D-Karte der Umgebung, auf der verschiedene Punkte mit ihren neuen Koordinaten markiert sind.]

Kapitel 15: Werkbank aktivieren

Story: Lio hat alle notwendigen Module für die Reparatur der Werkbank gefunden. Doch das System hat eine Sicherheitssperre: Die Werkbank lässt sich nur aktivieren, wenn die Datenbank bestätigt, dass wirklich alle Module als 'vorhanden' markiert sind.
Lernziel: EXISTS, UPDATE
Aufgabe: Aktiviere die Werkbank, aber nur, wenn die Bedingung erfüllt ist, dass keine fehlenden Module mehr existieren.
Tabellenstruktur:
SQL

CREATE TABLE workbench_modules (
  module_name TEXT,
  is_present BOOLEAN
);
CREATE TABLE workbench (
  id INTEGER PRIMARY KEY,
  status TEXT -- 'inactive', 'active'
);

SQL-Herausforderung: Aktualisiere den status der workbench auf 'active', aber nur, wenn kein Eintrag in workbench_modules mit is_present = FALSE existiert.
<br>
[Bild: Lio legt das letzte Modul in die Werkbank ein. Er tippt den Befehl ein, und die Werkbank erwacht mit einem Surren und Aufleuchten zum Leben.]

Kapitel 16: Werkzeug herstellen

Story: Die Werkbank ist aktiv! Lio kann endlich die dringend benötigten Werkzeuge herstellen. Sein erstes Ziel: ein Universal-Schraubenschlüssel. Er kann ihn aber nur dann in die Werkzeug-Datenbank eintragen, wenn die benötigten Einzelteile im Inventar vorhanden sind.
Lernziel: INSERT, SELECT
Aufgabe: Füge ein neues Werkzeug in die Datenbank ein, basierend auf dem Vorhandensein von Rohmaterialien.
Tabellenstruktur:
SQL

CREATE TABLE inventory (
  item_name TEXT,
  quantity INTEGER
);
CREATE TABLE tools (
  tool_name TEXT
);

SQL-Herausforderung: Füge den 'Universal-Schraubenschlüssel' in die tools-Tabelle ein, aber nur, wenn im inventory mindestens 5 'Metallplatten' und 2 'Griffe' vorhanden sind.
<br>
[Bild: Der mechanische Arm der Werkbank fügt ein neu gefertigtes Werkzeug zusammen. Auf Lios Tablet erscheint die Bestätigung: „1 row inserted.“]

Kapitel 17: Ersatzteilproduktion

Story: Lio muss nun komplexe Ersatzteile produzieren. Jedes Teil benötigt unterschiedliche Mengen an Rohstoffen. Er muss herausfinden, welche Teile er mit den vorhandenen Ressourcen überhaupt herstellen kann.
Lernziel: JOIN, HAVING
Aufgabe: Finde alle Ersatzteile, für deren Herstellung genügend Rohstoffe im Lager sind.
Tabellenstruktur:
SQL

CREATE TABLE recipes (
  part_name TEXT,
  required_material TEXT,
  quantity_needed INTEGER
);
CREATE TABLE inventory (
  material_name TEXT,
  quantity_available INTEGER
);

SQL-Herausforderung: Gib die part_name aus recipes aus, für die gilt, dass für JEDES benötigte Material (JOIN) die verfügbare Menge (quantity_available) größer oder gleich der benötigten Menge (quantity_needed) ist. Nutze GROUP BY und HAVING zur Überprüfung.
<br>
[Bild: Eine schematische Darstellung eines Ersatzteils auf dem Tablet. Alle benötigten Komponenten leuchten grün auf, was die Herstellbarkeit signalisiert.]

Kapitel 18: Luftanalyse

Story: Ein leises Zischen. Lio bemerkt, dass die Luft im Schiff dünner wird. Er muss die Luftqualitätssensoren überprüfen und den durchschnittlichen Sauerstoffgehalt berechnen, um zu wissen, wie viel Zeit ihm bleibt, das Leck zu finden.
Lernziel: AVG, ROUND
Aufgabe: Berechne den durchschnittlichen Sauerstoffgehalt und runde das Ergebnis.
Tabellenstruktur:
SQL

CREATE TABLE air_quality_sensors (
  sensor_id TEXT,
  location TEXT,
  oxygen_level REAL
);

SQL-Herausforderung: Berechne den Durchschnittswert (AVG) von oxygen_level über alle Sensoren und runde ihn (ROUND) auf zwei Nachkommastellen.
<br>
[Bild: Lio blickt besorgt auf eine digitale Anzeige an der Wand, die langsam sinkende Werte zeigt. Sein Tablet zeigt den berechneten Durchschnittswert mit einer roten Warnung daneben.]

Kapitel 19: Lebensformen detektieren

Story: Die Bewegungssensoren an der Außenhülle schlagen aus. Sind es nur Meteoritenstaub und Wind, oder bewegt sich da draußen etwas? Lio muss die minimalen und maximalen Entfernungen der erfassten Objekte analysieren, um die Art der Bedrohung einzuschätzen.
Lernziel: MAX, MIN
Aufgabe: Finde die kleinste und größte Distanz, in der eine Bewegung registriert wurde.
Tabellenstruktur:
SQL

CREATE TABLE motion_log (
  id INTEGER PRIMARY KEY,
  timestamp TEXT,
  distance_m INTEGER
);

SQL-Herausforderung: Finde den kleinsten (MIN) und den größten (MAX) Wert in der Spalte distance_m.
<br>
[Bild: Lio starrt auf eine Radar-Anzeige, auf der mehrere Punkte aufblitzen. Einer davon ist bedrohlich nah am Schiffswrack.]

Kapitel 20: Tagesplan generieren

Story: Um nicht im Chaos zu versinken, beschließt Lio, seine Aufgaben zu strukturieren. Je nach Dringlichkeit und Tageszeit sollen unterschiedliche Aufgaben Priorität haben. Er will eine Logik in der Datenbank erstellen, die ihm einen klaren Plan für den Tag vorgibt.
Lernziel: CASE, IF/ELSE Logik
Aufgabe: Erstelle eine dynamische Aufgabenliste, die morgens Reparaturen und nachmittags Ressourcensuche priorisiert.
Tabellenstruktur:
SQL

CREATE TABLE tasks (
  id INTEGER PRIMARY KEY,
  description TEXT,
  time_of_day TEXT, -- 'morning', 'afternoon'
  category TEXT -- 'repair', 'exploration'
);

SQL-Herausforderung: Gib eine Liste aller Aufgaben aus. Füge eine Spalte 'priority' hinzu, die mit CASE den Wert 'High' für Reparaturen am Morgen und 'Medium' für alle anderen Aufgaben setzt. Sortiere nach dieser Priorität.
<br>
[Bild: Eine To-Do-Liste auf dem Tablet, die sich automatisch sortiert hat. Der oberste Punkt lautet: „PRIORITY: HIGH - Rumpfleck abdichten“.]

Kapitel 21: Notruf vorbereiten

Story: Auch wenn die Chancen gering sind, will Lio einen Notruf vorbereiten, der automatisch gesendet wird, sobald die Hauptantenne wieder Strom hat. Er muss die Nachricht aus seiner ID, seiner Position und einem Hilferuf zusammensetzen.
Lernziel: CONCAT, INSERT
Aufgabe: Erstelle eine formatierte Notrufnachricht und speichere sie in der Sende-Warteschlange.
Tabellenstruktur:
SQL

CREATE TABLE message_queue (
  id INTEGER PRIMARY KEY,
  recipient TEXT,
  message_content TEXT,
  sent BOOLEAN DEFAULT FALSE
);

SQL-Herausforderung: Füge eine neue Nachricht in die message_queue ein. Der Inhalt (message_content) soll aus 'SOS von Kadett Lio-849 an Position ' und den aktuellen Koordinaten zusammengesetzt (CONCAT oder ||) sein.
<br>
[Bild: Lio blickt hoffnungsvoll auf die große, beschädigte Kommunikationsantenne des Schiffes. Auf seinem Tablet steht die fertig formatierte SOS-Nachricht.]

Kapitel 22: KI-Speicher reaktivieren

Story: Lio versucht, auf die Archive der Schiffs-KI zuzugreifen, aber viele Einträge sind leer – die Verknüpfungen scheinen nach dem Absturz verloren gegangen zu sein. Er muss diese leeren Felder mit einem Standardwert füllen, um die KI-Diagnose wieder lauffähig zu machen.
Lernziel: IS NULL, UPDATE
Aufgabe: Repariere die KI-Datenbank, indem du alle leeren Antwortfelder mit einem Platzhaltertext füllst.
Tabellenstruktur:
SQL

CREATE TABLE ai_core_data (
  id INTEGER PRIMARY KEY,
  query TEXT,
  response TEXT
);

SQL-Herausforderung: Aktualisiere alle Zeilen in ai_core_data, in denen die response NULL ist, und setze den Wert auf 'Daten beschädigt. Erneute Analyse erforderlich.'.
<br>
[Bild: Ein Netzwerk-Diagramm der KI auf dem Tablet. Viele Knoten sind rot (NULL). Nachdem der Befehl ausgeführt wird, werden sie gelb ('beschädigt').]

Kapitel 23: Wegsimulation

Story: Lio muss dringend ein Ersatzteil von einem Außenlager zur Energiequelle transportieren. Der Weg ist uneben und gefährlich. Um Energie und Zeit zu sparen, muss er die kürzeste Route durch das Trümmerfeld finden, das die KI als Wegenetz in der Datenbank abgebildet hat.
Lernziel: RECURSIVE CTE
Aufgabe: Berechne den kürzesten Weg vom Lager zur Energiequelle.
Tabellenstruktur:
SQL

CREATE TABLE pathways (
  start_node TEXT,
  end_node TEXT,
  distance_m INTEGER
);

SQL-Herausforderung: Schreibe eine rekursive Abfrage, die alle möglichen Pfade von 'Lager_A' zu 'Energiequelle_1' findet und den Pfad mit der geringsten Gesamtdistanz ausgibt.


[Bild: Eine topografische Karte auf dem Tablet, auf der eine leuchtende Linie den optimalen Pfad zwischen zwei Punkten anzeigt.]

Kapitel 24: Verbrauchsprognose

Story: Die Reparaturen verbrauchen mehr Energie und Ressourcen als gedacht. Lio muss dringend eine Prognose erstellen: Wie lange werden seine Vorräte an Energiezellen noch reichen, wenn der Verbrauch so weitergeht?
Lernziel: DATE, INTERVAL, GROUP BY
Aufgabe: Schätze basierend auf dem bisherigen Tagesverbrauch, wie viele Tage die Vorräte noch halten.
Tabellenstruktur:
SQL

CREATE TABLE resource_usage (
  usage_date DATE,
  resource_type TEXT,
  amount_used INTEGER
);

SQL-Herausforderung: Berechne den durchschnittlichen täglichen Verbrauch an 'Energiezellen' in den letzten 7 Tagen und teile den Gesamtvorrat von 500 durch diesen Durchschnitt, um die verbleibenden Tage zu schätzen.


[Bild: Lio blickt besorgt auf einen Stapel Energiezellen. Auf dem Tablet daneben steht das Ergebnis: „Verbleibende Tage: 3.4“.]

Kapitel 25: Rückflugroute berechnen

Story: Die Hoffnung kehrt zurück. Die Navigationssysteme sind teilweise online. Lio kann auf Sternenkarten zugreifen, die mögliche Routenpunkte zurück zur Erde enthalten. Er muss die Route mit den wenigsten Sprüngen finden, um Treibstoff zu sparen.
Lernziel: RECURSIVE JOIN
Aufgabe: Plane den Rückflug zur Erde, indem du die kürzeste Kette von Navigationspunkten findest.
Tabellenstruktur:
SQL

CREATE TABLE star_routes (
  origin_system TEXT,
  destination_system TEXT
);

SQL-Herausforderung: Nutze eine rekursive Abfrage, um den Pfad mit den wenigsten Schritten von 'Andromeda-7' (seinem Standort) nach 'Sol' (Sonnensystem) zu finden.


[Bild: Eine Sternenkarte leuchtet auf Lios Tablet. Eine dünne, grüne Linie verbindet seinen aktuellen Standort über mehrere Zwischenstationen mit einem hellen Punkt, der als „Sol“ beschriftet ist.]

Kapitel 26: Datenfehler korrigieren

Story: Bei der Reaktivierung der Systeme sind durch Spannungsschwankungen doppelte Einträge im Konfigurationsspeicher entstanden. Diese Redundanzen könnten beim Start zu fatalen Konflikten führen. Lio muss die Datenbank bereinigen.
Lernziel: UPDATE, JOIN (oder Subquery)
Aufgabe: Repariere fehlerhafte, doppelte Logikverknüpfungen, indem du Duplikate löschst.
Tabellenstruktur:
SQL

CREATE TABLE system_config (
  id INTEGER PRIMARY KEY,
  parameter_key TEXT,
  value TEXT
);

SQL-Herausforderung: Lösche alle Einträge aus system_config, die einen doppelten parameter_key haben. Behalte dabei nur den Eintrag mit der jeweils niedrigsten id.
<br>
[Bild: Eine Liste von Konfigurationsdateien. Lio führt einen Befehl aus, und mehrere rot markierte, doppelte Zeilen verschwinden.]

Kapitel 27: Bordkommunikation prüfen

Story: Die Module müssen miteinander reden können. Lio muss einen vollständigen Check der internen Kommunikationsverbindungen durchführen. Gibt es Module, die isoliert sind und keine Verbindung zu anderen haben?
Lernziel: FULL OUTER JOIN, NULL-Handling
Aufgabe: Finde alle Module, die entweder keine ausgehenden oder keine eingehenden Verbindungen haben.
Tabellenstruktur:
SQL

CREATE TABLE modules (
  module_name TEXT PRIMARY KEY
);
CREATE TABLE connections (
  source_module TEXT,
  target_module TEXT
);

SQL-Herausforderung: Finde alle module_name, die in der modules-Tabelle existieren, aber entweder als source_module oder als target_module in der connections-Tabelle nie auftauchen.
<br>
[Bild: Ein Netzwerkdiagramm auf dem Tablet zeigt alle Module als Knoten. Ein Knoten am Rand leuchtet rot auf – er hat keine Verbindungslinien.]

Kapitel 28: Schutzschild aktivieren

Story: Das fremde Signal wird stärker. Bewegungssensoren schlagen an. Etwas nähert sich dem Wrack, und es ist groß. Lio muss das letzte funktionierende Verteidigungssystem aktivieren: den Teilschutzschild. Aber nur, wenn die Bedrohung als bestätigt gilt.
Lernziel: IF EXISTS, UPDATE
Aufgabe: Aktiviere das Schutzschild, aber nur, wenn eine bestätigte Bedrohung in der Datenbank existiert.
Tabellenstruktur:
SQL

CREATE TABLE threat_analysis (
  id INTEGER PRIMARY KEY,
  threat_type TEXT,
  is_confirmed BOOLEAN
);
CREATE TABLE defense_systems (
  system_name TEXT PRIMARY KEY,
  status TEXT -- 'offline', 'active'
);

SQL-Herausforderung: Aktualisiere den Status des 'Schutzschild' in der Tabelle defense_systems auf 'active', aber nur, wenn in threat_analysis ein Eintrag mit is_confirmed = true existiert.
<br>
[Bild: Lio blickt nervös durch das rissige Sichtfenster. Draussen erhebt sich ein gewaltiger Schatten. Seine Hand schwebt über der Enter-Taste des Tablets, auf dem der UPDATE-Befehl zu sehen ist.]

Kapitel 29: Missionslog finalisieren

Story: Die Bedrohung war nur ein harmloser Gesteinssturm. Das Schiff ist bereit. Bevor er den Start wagt, will Lio seine Erlebnisse für die Nachwelt festhalten. Er verfasst einen letzten Logbucheintrag und versieht ihn mit einem offiziellen Zeitstempel.
Lernziel: INSERT, TIMESTAMP
Aufgabe: Speichere einen finalen Missionsbericht mit dem aktuellen Zeitstempel in der Log-Datenbank.
Tabellenstruktur:
SQL

CREATE TABLE mission_log (
  id INTEGER PRIMARY KEY,
  log_entry TEXT,
  entry_timestamp TEXT
);

SQL-Herausforderung: Füge einen neuen Eintrag in das mission_log ein: 'Alle Systeme repariert. Bereite Rückflug zur Erde vor. Lio.' Verwende CURRENT_TIMESTAMP, um die aktuelle Zeit einzufügen.
<br>
[Bild: Lio sitzt nachdenklich vor seinem Tablet, auf dem der fertige Logeintrag zu sehen ist. Im Hintergrund sieht man das aufgeräumte und schwach beleuchtete Cockpit.]

Kapitel 30: Startfreigabe

Story: Es ist geschafft. Die Systeme sind repariert, die Energie stabil, die Vorräte aufgefüllt und eine Route nach Hause berechnet. Jeder einzelne Schritt wurde durch eine SQL-Abfrage ermöglicht. Nun steht Lio vor dem finalen Befehl. Eine letzte, komplexe Abfrage, die alle System-Checks zusammenführt und die Startsequenz auslöst. Sein Herz hämmert. Dies ist kein Simulator mehr.
Lernziel: Alles kombiniert
Aufgabe: Führe eine finale Überprüfung aller kritischen Systeme durch. Wenn alle Systeme 'bereit' melden, gib den Start frei.
Tabellenstruktur:
SQL

CREATE TABLE pre_flight_check (
  system_name TEXT PRIMARY KEY,
  status TEXT -- 'ready', 'error', 'offline'
);
CREATE TABLE launch_control (
  launch_approved BOOLEAN DEFAULT FALSE
);

SQL-Herausforderung: Setze launch_approved in der Tabelle launch_control auf TRUE, aber nur, wenn kein einziges System in pre_flight_check einen anderen Status als 'ready' hat.
<br>
[Bild: Das Raumschiff steigt in den violetten Himmel auf. Unten auf dem Planeten sieht man die Spuren von Lios Kampf ums Überleben. Am Horizont geht eine fremde Sonne auf und taucht alles in ein hoffnungsvolles Licht.]