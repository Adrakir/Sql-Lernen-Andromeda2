Spielplanung 🎮 SQL-Adventure: „Mission Andromeda – Rückflug ins Leben“

Protagonist: Lio, 17 Jahre, blond, schlank, auf einem fremden Planeten gestrandet
Werkzeug: Ein beschädigtes Tablet mit Zugriff auf die bordeigene SQL-Datenbank
Ziel: Reparatur des Raumschiffs, Versorgung sichern, Rückflug ermöglichen – ausschließlich mit SQL
📘 Kapitelübersicht (1–30)
Kapitel	Titel	Lernziel (SQL)	Inhalt
1	Absturzlog	SELECT, WHERE	Suche die Ursache des Absturzes
2	Energiestatus prüfen	SELECT, ORDER BY	Finde heraus, wie viel Energie verfügbar ist
3	Wasservorkommen finden	WHERE, BETWEEN	Analysiere Bodenproben nach Wasseranteil
4	Notnahrung identifizieren	JOIN, WHERE	Verknüpfe Flora- und Boden-Daten
5	Nährwert berechnen	SUM, GROUP BY	Berechne Gesamtenergie verfügbarer Pflanzen
6	Giftpflanzen erkennen	NOT, IN, JOIN	Entferne giftige Pflanzen aus Auswahl
7	Essbare Pflanzen sortieren	ORDER BY, LIMIT	Wähle beste Nahrung nach Energiegehalt
8	Inventar prüfen	SELECT, DISTINCT	Untersuche das verbliebene Inventar
9	Ersatzteile katalogisieren	GROUP BY, COUNT	Welche Teile fehlen mehrfach?
10	Systemfehler zuweisen	CASE, UPDATE	Markiere Fehlerquellen in Systemdiagnose
11	Energiequellen priorisieren	CASE, ORDER BY	Priorisiere Sonnen-, Wind-, Thermoenergie
12	Speicher reinigen	DELETE, WHERE	Lösche kaputte Logs aus Systemdatenbank
13	Fremdsignale orten	LIKE, SUBSTRING	Analysiere Signalmuster
14	Koordinaten verarbeiten	CAST, CONCAT	Erstelle Positionsangaben
15	Werkbank aktivieren	UPDATE, EXISTS	Aktiviere Werkbank bei Vorhandensein von Werkzeug
16	Werkzeuge bauen	INSERT, SELECT	Erstelle neue Werkzeuge aus Einzelteilen
17	Ersatzteilproduktion	JOIN, HAVING	Kombiniere Ressourcen für Ersatzteile
18	Luftfilter überprüfen	AVG, ROUND	Analyse der Luftqualität
19	Lebenszeichen auslesen	SELECT, MAX, MIN	Reagiere auf Signale unbekannter Lebensformen
20	Tagesplan generieren	CASE, IF, ELSE	Baue Entscheidungstabellen mit SQL
21	Notsignal versenden	CONCAT, INSERT	Erstelle und speichere Notruf
22	KI-Speicher reparieren	UPDATE, IS NULL	Reaktiviere deaktivierte KI-Einträge
23	Bewegung simulieren	RECURSIVE CTE	Berechne Weg vom Lager zur Energiequelle
24	Vorratsverbrauch prognostizieren	DATE, INTERVAL, GROUP BY	Vorratsschätzung nach Tagen
25	Flugroute zurück	RECURSIVE, PATH	Rekonstruiere Rückflug zur Erde
26	Fehlerhafte Daten korrigieren	UPDATE, SET, JOIN	Repariere fehlerhafte Logikverknüpfungen
27	Bordkommunikation prüfen	FULL OUTER JOIN, NULL-Handling	Prüfe Verbindungssysteme
28	Schutzschild aktivieren	IF EXISTS, UPDATE	Schutz aktivieren bei Bedrohung
29	Missionslog finalisieren	INSERT, TIMESTAMP	Speichere finalen Missionsbericht
30	Startfreigabe	Alles kombiniert	Führe alle Reparaturen zusammen und hebe ab
🧠 Lernstruktur

Jedes Kapitel:

    Erzählt ein Stück der Geschichte

    Gibt dem Spieler eine SQL-Challenge mit Datensätzen

    Hat ggf. mehrere Lösungsmöglichkeiten

    Ist lösbar mit reinen SQL-Kommandos

💾 Umsetzungsidee

    .sql-Dateien für jede Kapitelaufgabe (DDL + Beispiel-Daten)

    Markdown-Dokumentation für jedes Kapitel (Story + Aufgabe)

    Ein Terminal-Interface oder Adminer/SQLite WebApp reicht

    Ergebnisse werden durch SQL-Validierung geprüft (z. B. Sicht auf eine „Ergebnis“-Tabelle)

➕ Beispiel für Kapitel 4 (als Markdown-Vorschau)

## Kapitel 4 – Notnahrung identifizieren

**Story:**
Lio steht hungrig vor einer Auswahl unbekannter Pflanzen. Das Tablet enthält zwei Datenbanken:  
- `flora` (Spalten: id, name, essbar, giftig, standort_id)  
- `bodenproben` (Spalten: id, feuchtigkeit, nährstoff_level)

Er muss mit SQL herausfinden, **welche Pflanzen an seinem Standort essbar und sicher sind**.

**Ziel:**
Gib alle essbaren und nicht-giftigen Pflanzen mit passendem Standort aus.

**SQL-Hinweis:**
```sql
SELECT f.name 
FROM flora f
JOIN bodenproben b ON f.standort_id = b.id
WHERE f.essbar = true AND f.giftig = false;

SQL-Adventure: "Mission Andromeda – Rückflug ins Leben"

Didaktischer Hintergrund

Lernziel: Dieses SQL-Adventure-Spiel vermittelt Datenbankkenntnisse über ein erzählbasiertes Rollenspiel. Spieler:innen übernehmen die Rolle von Lio, einem 17-jährigen Auszubildenden, der nach einem Raumschiffabsturz auf einem fremden Planeten strandet. Mit einem Tablet und SQL-Zugriff ausgestattet, muss Lio mit Datenbanken interagieren, um zu überleben und schließlich zur Erde zurückzukehren. Alle Probleme werden ausschließlich durch SQL-Abfragen gelöst.

Einsatz im Unterricht:

Für Auszubildende im Bereich Fachinformatik (Anwendungsentwicklung / Daten- und Prozessanalyse)

Für Schüler:innen ab Klasse 10 im Informatik- oder Technikunterricht

Im Rahmen von Projektwochen, Lernfeldunterricht oder als Prüfungsvorbereitung

Fachkompetenzen:

Strukturierte Datenabfrage mit SQL (CRUD: Create, Read, Update, Delete)

Einsatz von Joins, Aggregatfunktionen, Bedingungen und Unterabfragen

Logik, Problemlösung und Fehleranalyse in Datenbanksystemen

Arbeiten mit relationalen Datenmodellen

Kompetenzorientierung:

Förderung des problemlösenden Denkens

Selbstständiges Arbeiten mit Datenbankstrukturen

Transfer von SQL-Wissen auf praxisnahe Szenarien

Gamifizierter Zugang zu komplexen Abfragen und realen Herausforderungen

Methodik:
Das Spiel ist in 30 Kapitel unterteilt, die jeweils eine eigenständige Datenbankaufgabe enthalten. Jede Aufgabe besteht aus:

einer kurzen erzählerischen Einführung (Story),

einer SQL-relevanten Datenstruktur (CREATE TABLE),

einem Ziel, das durch eine SQL-Abfrage erreicht werden soll,

und einer Beispielabfrage.

Lernende können die Aufgaben sequenziell oder gezielt nach SQL-Themen bearbeiten. Alternative Lösungen oder optimierte Varianten können im Unterricht diskutiert werden.

Hinweis: Jede Kapiteldatei kann auch einzeln als .sql oder .md verwendet werden. Optional kann eine interaktive Lernumgebung mit SQLite, Adminer oder einem Browser-SQL-Frontend eingerichtet werden.

SQL-Adventure: "Mission Andromeda – Rueckflug ins Leben"

Rahmenhandlung

Einleitung zur Geschichte

Mit einem lauten Krachen und einem plötzlichen Ruck reißt es Lio aus dem Schlaf. Ein heller Blitz flackert durch das Sichtfenster seiner Schlafkammer, dann fällt die Beleuchtung aus. Rauch dringt durch die Ritzen der Kabinentür, und der dumpfe Geruch von verbranntem Kunststoff liegt in der Luft. Der 17-jährige Kadett der Raumakademie taumelt aus seiner Schlafzelle und erkennt schnell: Irgendetwas ist furchtbar schiefgelaufen.

Als er durch das Wrack seines beschädigten Schiffs kriecht, wird ihm klar: Er ist auf einem fremden Planeten abgestürzt – allein. Die Notfallprotokolle sind deaktiviert, der Bordcomputer reagiert nicht, und sämtliche Steuerungssysteme sind offline. Nur ein einziges Gerät scheint noch zu funktionieren: das Notfall-Tablet.

Lio startet das Interface. Auf dem Bildschirm erscheinen tabellarische Systemdaten, Logs, Sensorwerte, ein SQL-Terminal. Die Bord-KI hat offenbar alle Systeminformationen als relationale Datenbank organisiert. Keine Touchmenüs, keine Sprachsteuerung – nur SQL.

Verwirrt, aber entschlossen, beginnt Lio mit der Analyse. Er kennt sich aus: Datenbankabfragen waren Teil seiner Ausbildung. Doch das ist kein Test. Das ist Realität.

Mit jedem korrekt ausgeführten SQL-Befehl deckt Lio einen Teil des Systemstatus auf. Er analysiert Logdateien, filtert beschädigte Module, untersucht Bodensensoren und Energiequellen, entschlüsselt Funkwellen und bereitet die Reparatur des Raumschiffs vor. Doch bald entdeckt er Hinweise auf eine vorherige Mission – rätselhafte Signale, verlassene Strukturen, sogar Spuren künstlicher Intelligenz.

Sein Ziel ist klar: überleben, Ressourcen sichern, das Raumschiff reparieren und den Rückflug zur Erde planen – ausschließlich durch Abfragen, Berechnungen und Verknüpfungen in SQL.

Mit Mut, Logik und technischer Finesse kämpft sich Lio durch 30 Kapitel voller Daten, Entscheidungen und Entdeckungen. Jedes Kommando bringt ihn einem alten Geheimnis und seiner Rückkehr näher – oder seinem endgültigen Ende auf Andromeda-7.

Doch das Raumschiff ist beschädigt, viele Funktionen ausgefallen, die Umwelt feindlich. Lio muss lernen, mit den Systemen zu kommunizieren – über SQL. Mit jedem korrekt ausgeführten Befehl deckt er einen Teil des Systemstatus auf, repariert Module, sichert Energiequellen, entschlüsselt fremde Signale und plant seinen Rückflug.

Doch nicht alles ist so, wie es scheint … Die Systeme verhalten sich widersprüchlich. In den Logs tauchen Hinweise auf eine frühere Mission auf. War Lio wirklich der Erste hier?

Mit Mut, Logik und Datenbankkenntnissen bahnt sich Lio seinen Weg durch 30 gefährliche, logikbasierte Herausforderungen. Jede Lösung bringt ihn seinem Ziel näher: die Rückkehr nach Hause.
Protagonist: Lio, 17 Jahre alt, blond, schlank – erwacht auf einem fremden Planeten nach einem Raumschiffabsturz. Nur ein Tablet mit Zugang zu einer SQL-Datenbank funktioniert noch. Ziel: Überleben, Ressourcen sichern, Raumschiff reparieren und den Heimweg zur Erde antreten – ausschließlich durch SQL-Kommandos.

Kapitelübersicht (1–30)

Kapitel

Titel

SQL-Techniken

Aufgabe / Ziel

1

Systemabsturz analysieren

SELECT, WHERE

Finde Ursache des Absturzes in Logdaten

2

Energiecheck

ORDER BY, LIMIT

Sortiere verfügbare Energiequellen nach Leistung

3

Wasservorkommen finden

BETWEEN, WHERE

Identifiziere Fundstellen mit hohem Wasseranteil

4

Notnahrung erkennen

JOIN, WHERE

Kombiniere Pflanzen mit Bodenwerten

5

Nährwertberechnung

SUM, GROUP BY

Berechne Nährwert verfügbarer Nahrung

6

Giftpflanzen filtern

NOT IN, EXISTS

Filtere gefährliche Pflanzen aus

7

Nahrung priorisieren

ORDER BY

Sortiere essbare Pflanzen nach Energiegehalt

8

Inventar sichten

DISTINCT, COUNT

Was ist im Lager noch vorhanden?

9

Ersatzteilliste erstellen

GROUP BY, COUNT

Welche Ersatzteile werden mehrfach benötigt?

10

Fehler lokalisieren

CASE, UPDATE

Markiere fehlerhafte Subsysteme

11

Energiequellen priorisieren

CASE, ORDER BY

Bewertung verfügbarer Energiearten

12

Speicherdaten bereinigen

DELETE, WHERE

Entferne beschädigte Logeinträge

13

Fremdsignale analysieren

LIKE, SUBSTRING

Entschlüssele empfangene Codes

14

Positionsdaten extrahieren

CAST, CONCAT

Berechne GPS-Koordinaten aus Sensorwerten

15

Werkbank aktivieren

EXISTS, UPDATE

Werkbank bereitstellen, wenn alle Module da

16

Werkzeug herstellen

INSERT, SELECT

Baue Werkzeuge aus Einzelteilen

17

Ersatzteilproduktion

JOIN, HAVING

Berechne Ressourcenverbrauch pro Teil

18

Luftanalyse

AVG, ROUND

Berechne Durchschnittswerte der Luftqualität

19

Lebensformen detektieren

MAX, MIN

Bewegung unbekannter Wesen erkennen

20

Tagesplan generieren

CASE, IF/THEN

Automatisierter Plan basierend auf Bedarf

21

Notruf vorbereiten

CONCAT, INSERT

Erstelle Signalnachricht und speichere sie

22

KI-Speicher reaktivieren

IS NULL, UPDATE

Repariere deaktivierte KI-Datenfelder

23

Wegsimulation

RECURSIVE CTE

Berechne kürzeste Route zur Energiequelle

24

Verbrauchsprognose

DATE, INTERVAL

Wie lange reichen Vorräte?

25

Rückflugroute berechnen

RECURSIVE JOIN

Plane Rückflug mit Tankstationen

26

Datenfehler korrigieren

UPDATE, JOIN

Repariere doppelte oder falsche Daten

27

Kommunikation testen

OUTER JOIN, IS NULL

Prüfe Verbindungsfehler zwischen Systemen

28

Schutz aktivieren

IF EXISTS, UPDATE

Aktiviere Schild bei erkannter Bedrohung

29

Missionslog speichern

TIMESTAMP, INSERT

Schließe Missionsbericht ab

30

Startfreigabe

Komplexabfrage

Führe finalen Start bei erfüllten Bedingungen durch

