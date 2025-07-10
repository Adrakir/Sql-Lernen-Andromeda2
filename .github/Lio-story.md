Mission Andromeda: Rückflug ins Leben

Einleitung: Das ohrenbetäubende Schweigen


Das Erwachen war kein sanftes Aufgleiten aus dem Traum, sondern ein brutaler Aufprall in der Realität. Ein einziges, markerschütterndes Kreischen von zerreissendem Metall, gefolgt von einem Ruck, der Lio in die Gurte seiner Kältekammer presste, riss ihn aus dem tiefen, künstlichen Schlaf. Rote Warnleuchten blitzten stroboskopartig durch die Dunkelheit und malten panische Muster an die Wände. Rauch, beissend und schwer, drang durch die Ritzen der Schottwand. Es roch nach verbrannter Elektronik und Ozon.

Der 17-jährige Kadett der Raumakademie, Lio, schnallte sich ab und stolperte auf wackeligen Beinen aus seiner Kammer. Die Gänge seines Ausbildungsschiffes, der „Pioneer“, waren ein Albtraum aus verbogenen Streben, herabhängenden Kabeln, die wie tote Lianen von der Decke baumelten, und einem unheimlichen, flackernden Notlicht. Das tiefe, beruhigende Summen des Antimaterie-Antriebs war verschwunden. An seine Stelle war ein ohrenbetäubendes Schweigen getreten, das nur vom Knistern der letzten überlasteten Schaltkreise und seinem eigenen, panischen Atem durchbrochen wurde.

Er kämpfte sich zum Cockpit vor. Durch das gesprungene Panzerglas des Hauptsichtfensters sah er es. Keine funkelnden Sterne, keine nebulösen Gaswolken, keine heimatliche Raumstation. Nur eine endlose, rote Wüstenlandschaft unter einem fahlen, kränklich-violetten Himmel. Ein fremder Planet.

Er war allein. Gestrandet.

Die Hauptsysteme waren tot. Die Kommunikation war ein Rauschen im Äther. Die KI, das Herz des Schiffes, war stumm. Die Panik drohte ihn zu überwältigen, eine kalte Hand, die sich um seine Lunge schloss. Doch dann fiel sein Blick auf einen schwachen, bläulichen Schimmer. Sein Standard-Ausbildungs-Tablet, das mit einem letzten Rest Notstrom an der Ladebucht hing. Er riss es aus der Halterung. Der Bildschirm flackerte zum Leben. Keine grafische Oberfläche, keine freundliche KI-Stimme. Nur eine spartanische, grün leuchtende Kommandozeile. Darunter eine einzige Zeile:

DATABASE CONNECTION ESTABLISHED. ALL SYSTEMS LOGGED TO RELATIONAL TABLES. AWAITING SQL COMMAND.

Die Bord-KI hatte in ihrem Todeskampf alles, was sie noch an Daten auslesen konnte, in eine riesige Datenbank geschrieben. Logs, Sensorwerte, Inventarlisten, Systemzustände – alles war da, aber nur in Form von Tabellen, Zeilen und Spalten. Für Lio, dessen Kenntnisse in Structured Query Language bisher nur aus trockenen Simulator-Prüfungen bestanden, wurde diese Kommandozeile zur einzigen Verbindung zur Welt, zum einzigen Werkzeug, das zwischen ihm und dem sicheren Tod stand. Sein Ziel war klar: überleben, das Schiff reparieren und einen Weg zurück zur Erde finden. Seine Mission, der Rückflug ins Leben, hatte begonnen.

Kapitel 1: Absturzlog – Die Suche nach dem Warum
Die erste Frage, die in Lios Verstand brannte, war lauter als jede Alarmsirene: Warum? War es ein Pilotenfehler? Ein technischer Defekt? Ein Angriff? Die Ungewissheit war unerträglich. Er musste es wissen. Mit zitternden Fingern tippte er seine erste, lebenswichtige Abfrage in das kalte Glas des Tablets. Er erinnerte sich an die Struktur der Log-Datenbank: system_logs mit den Spalten timestamp, subsystem, log_level und message. Er musste die Nadel im Heuhaufen finden, den einen Eintrag, der alles erklärt.

SELECT * FROM system_logs WHERE log_level = 'CRITICAL';

Eine Liste flimmerte über den Schirm, doch sie war zu lang. Dutzende von Systemen hatten im Chaos des Absturzes kritische Fehler gemeldet. Er musste präziser sein. Der Absturz fühlte sich an wie ein Versagen des Hauptantriebs. Er verfeinerte seine Suche.

SELECT message FROM system_logs WHERE subsystem = 'Antrieb' AND log_level = 'CRITICAL' ORDER BY timestamp DESC LIMIT 1;

Ein einziger Satz erschien auf dem Bildschirm, der letzte kritische Eintrag des Antriebssystems, Sekunden vor dem Aufprall:

"Antimaterie-Injektor-Dichtung 7C gebrochen. Überhitzung ausser Kontrolle. Kern-Notabschaltung eingeleitet."

Es war kein Angriff. Kein Pilotenfehler. Es war ein winziges, fehlerhaftes Bauteil, eine Dichtung, die versagt und eine Kettenreaktion ausgelöst hatte. Die Erkenntnis brachte keinen Trost, aber Klarheit. Und mit Klarheit kam ein Funken Entschlossenheit. Er wusste nun, wo er mit der Reparatur beginnen musste. Aber zuerst musste er sicherstellen, dass er den nächsten Tag überhaupt erleben würde.

Kapitel 2: Energiestatus prüfen – Ein Licht in der Dunkelheit
Das Notlicht im Cockpit flackerte und erlosch. Die Stille wurde noch tiefer, noch bedrohlicher. Die Notbatterien waren fast leer. Ohne Energie würde die Lebenserhaltung bald folgen. Lio wusste, dass das Schiff über mehrere Energiequellen verfügte: die Haupt-Solarpaneele, die thermoelektrischen Generatoren, die kinetische Energie aus der Rotation und die Notbatterien. Welche davon hatten den Absturz überlebt?

Er öffnete die Tabelle power_sources. Sie enthielt die Spalten source_name, status und output_kw. Ein schneller SELECT * zeigte ein deprimierendes Bild: Die meisten Systeme waren als 'offline' oder 'damaged' markiert. Doch einige waren noch 'online'. Um seine nächsten Schritte zu planen, musste er wissen, welche Quelle die zuverlässigste war. Er brauchte eine Rangliste.

SELECT source_name, output_kw FROM power_sources WHERE status = 'online' ORDER BY output_kw DESC;

Die Antwort erschien sofort.

Solarpaneel_Backbord_04 | 7.2

Notbatterie_A | 0.8

Thermo-Konverter_Rumpf | 0.3

Ein einziges Solarpanel, das bei der Bruchlandung offenbar zufällig in Richtung der fremden Sonne geschleudert wurde, lieferte noch eine brauchbare Menge Energie. Es war nicht viel, aber es war genug. Genug, um die wichtigsten Systeme am Leben zu halten. Genug, um das Tablet zu laden. Genug für einen Funken Hoffnung. Lio leitete die gesamte verfügbare Energie dieses einen Panels auf die Lebenserhaltung und die Kommando-Konsole um. Er hatte Zeit gekauft. Aber die nächste Krise wartete schon.

Kapitel 3: Wasservorkommen finden – Suche in der Wüste
Sein Mund war trocken wie das rote Geröll vor dem Fenster. Die Anzeigen der Lebenserhaltung waren eindeutig: Die Wasservorräte an Bord waren durch ein Leck fast vollständig entwichen. Er hatte vielleicht noch genug für einen Tag. Die Panik, die er nach dem Absturz verspürt hatte, kehrte als leises, nagendes Gefühl zurück.

Doch er erinnerte sich an ein Notfallprotokoll des Schiffes: Bei einer unplanmässigen Landung sollten automatisch externe Sonden in den Boden getrieben werden, um Proben zu nehmen. Wenn es hier Wasser gab, dann musste die Datenbank es wissen. Er fand die Tabelle soil_samples mit den Spalten location_id, sample_depth_m und der entscheidenden Spalte moisture_percent.

Er brauchte einen Standort mit einer hohen Wasserkonzentration. Nicht nur eine Spur von Feuchtigkeit, sondern eine echte Quelle. Er entschied sich, nach Werten in einem vielversprechenden Bereich zu suchen.

SELECT location_id, moisture_percent FROM soil_samples WHERE moisture_percent BETWEEN 70 AND 90;

Sein Herz hämmerte, während der Befehl ausgeführt wurde. War dieser Planet eine trockene Hölle? Würde er verdursten? Dann erschien das Ergebnis. Eine einzige Zeile.

Location_ID: Delta-7 | Moisture_Percent: 85

Delta-7. Nur 300 Meter vom Wrack entfernt, wie eine andere Abfrage schnell ergab. In einer Tiefe von nur zwei Metern gab es eine hohe Konzentration von Wasser. Ob es trinkbar war, war eine andere Frage, aber es war da. Lio spürte einen Adrenalinstoss. Er konnte überleben. Er musste nur dorthin gelangen. Aber der Marsch durch die fremde Umgebung würde Energie kosten. Energie, die er nur durch Nahrung wieder auffüllen konnte.

Kapitel 4: Notnahrung identifizieren – Eine gefährliche Mahlzeit
Der Hunger war nun ein ständiger Begleiter, ein dumpfer Schmerz in seiner Magengegend. Durch das Panzerglas sah er eine Vielzahl von seltsamen, an die Trockenheit angepassten Pflanzen. Einige sahen aus wie verdrehte, knorrige Kakteen, andere wie fleischige, am Boden kriechende Farne. Welche davon waren essbar? Welche waren pures Gift?

Der Bioscanner des Schiffes hatte bei der Landung eine erste Analyse der lokalen Flora vorgenommen und zwei Tabellen angelegt. Die erste war flora mit den Spalten plant_name, is_edible, is_poisonous und location_id. Die zweite war locations, die den Nährstoffgehalt des Bodens an jedem Standort bewertete. Lios Logik war einfach: Eine essbare Pflanze, die auf nährstoffreichem Boden wächst, war seine beste Chance. Er musste die beiden Tabellen miteinander verbinden.

SELECT f.plant_name FROM flora f JOIN locations l ON f.location_id = l.id WHERE f.is_edible = TRUE AND f.is_poisonous = FALSE AND l.soil_quality = 'rich';

Der JOIN-Befehl war der Schlüssel. Er verknüpfte die Informationen aus zwei getrennten Wissensdomänen zu einer einzigen, handlungsrelevanten Erkenntnis. Das Ergebnis war eine kurze Liste von drei Pflanzennamen: "Purpurkristallwurzel", "Sonnenkappe" und "Steinblatt".

Er hatte nun ein Ziel. Wasser bei Delta-7 und essbare Pflanzen in der Nähe. Doch bevor er sich auf den Weg machte, wollte er sichergehen. Er musste die Nährwerte kennen und die gefährlichsten Pflanzen absolut ausschliessen. Sein Überleben hing von der Präzision seiner nächsten Abfragen ab.

(Fortsetzung folgt auf den nächsten Seiten)

Kapitel 5: Nährwert berechnen – Kalorien für das Überleben
Lio wusste nun, was er essen konnte, aber nicht, was ihm am meisten nützen würde. Jeder Schritt ausserhalb des Schiffes war ein Risiko und verbrauchte kostbare Energie. Er musste seine Ausflüge so effizient wie möglich gestalten. In den Scandaten fand er eine weitere Tabelle, plant_nutrition, die seine Liste essbarer Pflanzen mit Kalorienangaben versah. Er musste die Gesamtenergie berechnen, die ihm zur Verfügung stand, und herausfinden, welcher Pflanzentyp – Wurzel, Frucht oder Blatt – der ergiebigste war.

Er formulierte eine Abfrage, um seine Optionen zu summieren und zu gruppieren.

SELECT type, SUM(energy_kcal) AS total_energy FROM plant_nutrition WHERE plant_name IN ('Purpurkristallwurzel', 'Sonnenkappe', 'Steinblatt') GROUP BY type;

Das Ergebnis war aufschlussreich. Die Purpurkristallwurzeln, kategorisiert als 'Wurzel', lieferten bei weitem die meiste Energie. Die Sonnenkappen, eine Art Pilz, waren moderat, und die Steinblätter kaum der Mühe wert. Sein Plan wurde klarer: Er würde sich auf die Suche nach den Wurzeln konzentrieren. Die Berechnung gab ihm eine strategische Grundlage, eine Möglichkeit, seine knappen Ressourcen – seine eigene Kraft – optimal einzusetzen.

Kapitel 6: Giftpflanzen erkennen – Paranoia und Präzision
Ein nagender Zweifel blieb. Was, wenn der Scanner unzuverlässig war? Was, wenn eine giftige Pflanze einer essbaren zum Verwechseln ähnlich sah? Ein Fehler wäre sein letzter. Er fand in den Missionsdaten der KI einen alten Eintrag über Andromeda-7. Eine frühere, unbemannte Sonde hatte eine Liste extrem toxischer Pflanzen erstellt, die für Menschen schon bei Berührung gefährlich sein konnten. Er musste seine Liste der sicheren Nahrungsmittel mit dieser "schwarzen Liste" abgleichen.

Er nutzte einen NOT IN-Subquery, um jede Pflanze aus seiner Auswahl zu entfernen, die auf der Liste der Giftpflanzen stand.

SELECT plant_name FROM safe_food_list WHERE plant_name NOT IN (SELECT plant_name FROM toxic_plants);

Zu seiner Erleichterung blieb seine Liste unverändert. Die Purpurkristallwurzel und die anderen waren nicht auf der Gefahrenliste. Doch die Übung selbst war entscheidend. Sie lehrte ihn, paranoid zu sein, Daten zu verifizieren und niemals einer einzigen Quelle zu vertrauen. Es war eine Lektion in Datenintegrität, die über Leben und Tod entschied.

Kapitel 7: Essbare Pflanzen sortieren – Die optimale Mahlzeit
Mit der verifizierten Liste in der Hand traf Lio die letzte Vorbereitung für seinen ersten Ausflug. Er wollte nicht nur irgendeine Nahrung, er wollte die beste. Die mit dem höchsten Energiegehalt pro Stück. Er schrieb eine einfache, aber entscheidende Abfrage, um seine Sammel-Prioritäten festzulegen.

SELECT plant_name, energy_kcal FROM safe_food_list ORDER BY energy_kcal DESC;

Ganz oben auf der Liste stand die "Purpurkristallwurzel" mit 850 kcal pro Exemplar. Weit abgeschlagen folgte die "Sonnenkappe". Das "Steinblatt" war kaum mehr als ein Snack. Sein Ziel war nun sonnenklar. Er zog seinen Schutzanzug an, griff nach einem Sammelbehälter und trat mit klopfendem Herzen durch die Luftschleuse. Die fremde, rote Sonne brannte vom violetten Himmel. Die Mission "Nahrungssuche" hatte begonnen.

Kapitel 8: Inventar prüfen – Bestandsaufnahme im Chaos
Der Ausflug war erfolgreich. Gestärkt durch die seltsam süsslich schmeckende Wurzel und mit frischem Wasser im Tank, wandte sich Lio der eigentlichen Aufgabe zu: der Reparatur des Schiffes. Der erste Schritt war eine schonungslose Bestandsaufnahme. Der Frachtraum war ein einziges Trümmerfeld. Kisten waren aufgeplatzt, Werkzeuge und Ersatzteile lagen wild verstreut.

Die Datenbank des Frachtraums, cargo_hold, war ein ebenso grosses Chaos, voller redundanter Einträge für jeden einzelnen Gegenstand. Er musste herausfinden, welche einzigartigen Gegenstände er besass.

SELECT DISTINCT item_name FROM cargo_hold WHERE status = 'intact';

Der Befehl DISTINCT war wie ein Besen, der durch die unordentlichen Daten fegte. Statt hunderten von Zeilen erhielt er eine saubere Liste von etwa 50 verschiedenen, noch intakten Gegenständen. Darunter waren Hydro-Schraubenschlüssel, Titanplatten und Fusionsschweissgeräte. Es war nicht viel, aber es war ein Anfang. Er hatte eine Grundlage, auf der er aufbauen konnte.

Kapitel 9: Ersatzteile katalogisieren – Der Berg an Arbeit
Die Systemdiagnose des Schiffes war eine Litanei des Versagens. Dutzende von Subsystemen meldeten Fehler und forderten Ersatzteile an. Um einen Überblick zu bekommen, musste Lio die Anforderungen zusammenfassen. Welche Teile wurden am häufigsten benötigt? Das würde seine Priorität für die Produktion bestimmen.

Die Tabelle required_parts listete jedes benötigte Teil für jede einzelne Reparatur auf. Er nutzte GROUP BY und COUNT, um die Anforderungen zu bündeln.

SELECT part_name, COUNT(part_name) AS needed_count FROM required_parts GROUP BY part_name ORDER BY needed_count DESC;

Das Ergebnis war ernüchternd. Ganz oben auf der Liste standen "Antimaterie-Injektor-Dichtung 7C" mit einer Anzahl von 4 – das Teil, dessen Versagen den Absturz überhaupt erst verursacht hatte. Dahinter folgten Plasmaleiter und Kühlmittelpumpen. Der Berg an Arbeit schien unüberwindbar. Doch die Liste gab ihm auch ein klares Ziel. Er wusste, was er herstellen musste. Er musste nur noch herausfinden, wie.

Kapitel 10: Systemfehler zuweisen – Ordnung im Kopf
Die schiere Menge an Fehlermeldungen war überwältigend. Lio merkte, dass er eine Methode brauchte, um den Überblick zu behalten. Er beschloss, die Datenbank selbst als To-Do-Liste zu verwenden und den Status der Fehler direkt in den Tabellen zu ändern. Er wollte die kritischsten Fehler als solche markieren.

In der Tabelle system_diagnostics fand er die Spalte status_code. Aus seiner Ausbildung wusste er, dass Codes über 9000 auf ein katastrophales Versagen hindeuteten. Er nutzte eine CASE-Anweisung in einem UPDATE-Befehl, um eine neue Spalte priority zu aktualisieren.

UPDATE system_diagnostics SET priority = CASE WHEN status_code > 9000 THEN 'CRITICAL' ELSE 'NORMAL' END;

Als er den Befehl ausführte, fühlte es sich an, als würde er Licht ins Dunkel bringen. Er hatte die Daten nicht nur gelesen, sondern sie aktiv verändert, sie mit Bedeutung angereichert. Die Datenbank war nicht mehr nur ein Logbuch des Versagens, sondern wurde zu seinem Werkzeug für das Krisenmanagement.

Kapitel 11: Energiequellen priorisieren – Eine strategische Entscheidung
Die Energieversorgung war zwar stabil, aber schwach. Er konnte nicht alles gleichzeitig betreiben. Die Lebenserhaltung, die Werkbank, die Aussen-Scanner – alles verbrauchte Strom. Er musste eine Priorisierung vornehmen, welche Energiequelle er für welche Aufgabe anzapfte.

Er analysierte die Tabelle power_grid, die Stabilität und Leistung der Quellen enthielt. Er wollte eine klare Rangliste: Stabile Quellen zuerst, dann instabile, und innerhalb dieser Kategorien die leistungsstärksten oben. Wieder war CASE in Kombination mit ORDER BY das perfekte Werkzeug.

SELECT source, stability, output_kw FROM power_grid ORDER BY CASE stability WHEN 'stable' THEN 1 WHEN 'unstable' THEN 2 ELSE 3 END, output_kw DESC;

Das Ergebnis war eine perfekt geordnete Liste, die seine Entscheidungen leitete. Die stabile Solarenergie für die Lebenserhaltung. Die instabile, aber stärkere Thermo-Energie für die energieintensive Werkbank, bei der ein kurzer Ausfall nicht katastrophal wäre. SQL war für ihn nicht mehr nur eine Abfragesprache; es war eine Sprache für strategische Entscheidungen.

Kapitel 12: Speicher reinigen – Platz für Neues schaffen
Sein Tablet wurde immer langsamer. Jede Abfrage dauerte einen Wimpernschlag zu lange. Eine schnelle Diagnose zeigte das Problem: Die Datenbank war zugemüllt mit Tausenden von veralteten Log-Einträgen aus der Zeit vor dem Absturz. Dieser Datenballast musste weg, um Platz für die wichtigen, neuen Diagnosedaten der Reparaturen zu schaffen.

Es war ein befreiendes Gefühl, den DELETE-Befehl zu tippen.

DELETE FROM diagnostic_logs WHERE log_date < '2025-06-20'; (Das fiktive Absturzdatum)

Der Befehl lief einige Sekunden. Als er fertig war, meldete das System: 54,382 rows deleted. Das Tablet reagierte sofort spürbar schneller. Es war ein einfacher Akt der Datenhygiene, aber er fühlte sich an wie das Ausmisten seines eigenen Kopfes. Er hatte Platz geschaffen – für die Zukunft, für die Lösung der vor ihm liegenden Probleme.

(Fortsetzung folgt auf den nächsten Seiten)

Kapitel 13: Fremdsignale orten – Eine Stimme in der Stille
In der neu gewonnenen Stille seines aufgeräumten Systems hörte er es. Ein leises, rhythmisches Knacken im Langstrecken-Kommunikator. Es war kein zufälliges Rauschen. Es war ein Signal. Schwach, verzerrt, aber unverkennbar künstlich. Sein Herz setzte einen Schlag aus. War er doch nicht allein?

Er leitete den Rohdatenstrom in eine neue Tabelle, signals. Der Inhalt war ein Kauderwelsch aus Zeichen und Zahlen. Doch Lio ahnte, dass sich darin ein Muster verbergen musste. Er erinnerte sich an die String-Funktionen von SQL. Mit LIKE konnte er nach bekannten Mustern suchen.

SELECT raw_signal FROM signals WHERE raw_signal LIKE '%ID:%';

Er hatte Glück. Einige der Signale enthielten die Kennung "ID:". Das war ein Anfang. Nun musste er diese Kennung extrahieren, um den Absender zu identifizieren. Die SUBSTRING-Funktion war dafür ideal.

SELECT SUBSTRING(raw_signal, POSITION('ID:' IN raw_signal), 10) AS sender_id FROM signals WHERE raw_signal LIKE '%ID:%';

Das Ergebnis liess ihm das Blut in den Adern gefrieren. Es war immer dieselbe Kennung: ID:AND-7-B. Andromeda-7-B. Er war auf Andromeda-7. War dies eine zweite Sonde? Ein anderes Schiff? Die Erkenntnis, dass etwas oder jemand anderes auf diesem Planeten war, änderte alles. Die Einsamkeit wich einer neuen, unbekannten Furcht, aber auch einer brennenden Neugier.

Kapitel 14: Koordinaten verarbeiten – Die Karte des Unbekannten
Das Signal schien aus einer festen Position zu kommen. Lio musste diesen Ort auf seiner Karte vermerken. Die Sensordaten lieferten ihm rohe X- und Y-Koordinaten als separate numerische Werte. Um sie als lesbare Beschriftung auf seiner Karte zu verwenden, musste er sie in einen einzigen Text-String umwandeln.

Die Befehle CAST und CONCAT waren wie für diese Aufgabe geschaffen. CAST würde die Zahlen in Text umwandeln, CONCAT (oder die ||-Operatoren) würde sie mit Beschriftungen zusammenfügen.

SELECT 'X: ' || CAST(pos_x AS TEXT) || ', Y: ' || CAST(pos_y AS TEXT) AS coordinates FROM signal_location;

Auf seiner improvisierten Karte auf dem Tablet-Display platzierte er nun einen neuen, pulsierenden roten Punkt. Er hatte einen Namen für das Unbekannte und einen Ort. Die Welt ausserhalb seines Wracks wurde plötzlich grösser und komplexer. Er war nicht mehr nur ein Gestrandeter, der nach Hause wollte. Er war ein Entdecker am Rande eines potenziell gewaltigen Geheimnisses.

Kapitel 15: Werkbank aktivieren – Der Funke der Schöpfung
Um den Reparaturen und dem Geheimnis des Signals nachzugehen, brauchte er Werkzeuge. Bessere Werkzeuge. Die grosse, automatisierte Werkbank des Schiffes war sein grösster Trumpf, doch sie war nach dem Absturz stillgelegt worden. Die Diagnostik zeigte, dass mehrere Steuerungsmodule fehlten. Lio hatte sie in den letzten Tagen mühsam aus den Trümmern geborgen.

Nun waren alle Module wieder an ihrem Platz. Doch ein Sicherheitsprotokoll verhinderte die Aktivierung. Die Werkbank würde nur starten, wenn die Datenbank bestätigte, dass kein einziges Modul mehr als fehlend gemeldet wurde. Dies war eine Aufgabe für EXISTS.

UPDATE workbench SET status = 'active' WHERE NOT EXISTS (SELECT 1 FROM workbench_modules WHERE is_present = FALSE);

Der Befehl war eine Wette. Hatte er alle Module gefunden? War die Datenbank aktuell? Er drückte auf "Ausführen". Einen Moment lang passierte nichts. Dann ein leises Summen. Ein tiefes, vibrierendes Geräusch, das durch den Boden des Schiffes lief. Blaue Lichter flackerten entlang der Werkbank auf, einer nach dem anderen, wie bei einer Kettenreaktion. Die Maschine erwachte zum Leben. Es war der Klang der Hoffnung. Der Klang der Schöpfung. Lio konnte nun nicht mehr nur finden und sammeln. Er konnte bauen.

Kapitel 16: Werkzeuge bauen – Aus Teilen wird ein Ganzes
Die Werkbank lief. Das Geräusch der laufenden Maschinen war wie Musik in Lios Ohren. Sein erstes Projekt: ein Multifunktions-Schraubenschlüssel, der für die Reparatur der Antriebsdichtungen unerlässlich war. Das Rezept in der Datenbank war einfach: 5 Titan-Legierungsplatten und 2 Polymer-Griffe.

Er konnte den Befehl zur Produktion aber nur geben, wenn die Datenbank bestätigte, dass die Teile im Inventar vorhanden waren. Er schrieb eine INSERT-Anweisung, die ihre Werte aus einer SELECT-Anweisung bezog, die wiederum nur dann ein Ergebnis lieferte, wenn die Bedingung erfüllt war.

INSERT INTO tools (tool_name) SELECT 'Multi-Schlüssel' FROM inventory WHERE item_name = 'Titan-Platte' AND quantity >= 5 AND EXISTS (SELECT 1 FROM inventory WHERE item_name = 'Polymer-Griff' AND quantity >= 2);

Als der Befehl erfolgreich ausgeführt wurde, erwachte der mechanische Arm der Werkbank. Mit präzisen Bewegungen griff er nach den Rohmaterialien. Funken sprühten, als er das Metall formte. Minuten später lag ein brandneues, perfekt gefertigtes Werkzeug in der Ausgabeklappe. Lio nahm es in die Hand. Es war schwer, kühl und real. Es war das erste, was er seit dem Absturz erschaffen hatte. Ein Symbol für den Fortschritt. Ein Werkzeug, um seine Zukunft zu schmieden.

Kapitel 17: Ersatzteilproduktion – Die Logik der Ressourcen
Werkzeuge waren der erste Schritt, doch für die grossen Reparaturen brauchte Lio komplexe Ersatzteile. Die Injektor-Dichtungen, Kühlpumpen, Plasmaleiter. Jedes dieser Teile hatte ein eigenes "Rezept" in der Datenbank, das eine Liste von Rohstoffen und deren benötigte Mengen enthielt.

Sein Problem war, dass er nur eine begrenzte Menge an Rohstoffen hatte. Er musste herausfinden, welche der überlebenswichtigen Ersatzteile er mit seinem aktuellen Inventar überhaupt produzieren konnte. Dies war eine Aufgabe, die einen einfachen JOIN überstieg. Er musste die verfügbaren Mengen mit den benötigten Mengen für jede Komponente eines Rezepts vergleichen. Der HAVING-Befehl, der eine Filterung nach einer GROUP BY-Aggregation ermöglicht, war hier der Schlüssel.

SELECT r.part_name FROM recipes r JOIN inventory i ON r.required_material = i.material_name GROUP BY r.part_name HAVING MIN(i.quantity_available / r.quantity_needed) >= 1;

Diese Abfrage war die bisher komplexeste, die er geschrieben hatte. Sie listete ihm genau die Teile auf, für die alle Komponenten in ausreichender Menge vorhanden waren. Zu seiner grossen Erleichterung erschien die "Antimaterie-Injektor-Dichtung 7C" auf der Liste. Er konnte das Teil herstellen, das ihn fast das Leben gekostet hätte. Der Weg zur Reparatur des Antriebs war frei.

Kapitel 18: Luftanalyse – Der schleichende Tod
Mitten in die Konzentration der Produktionsplanung hinein hörte er es wieder. Ein leises, fast unmerkliches Zischen. Es kam aus Richtung der vorderen Ladeluke. Ein Blick auf die Atmosphäre-Anzeige bestätigte seine Befürchtung: Der Sauerstoffgehalt an Bord sank. Langsam, aber stetig. Die Schiffshülle hatte ein weiteres, winziges Leck.

Panik stieg in ihm auf. Wie viel Zeit hatte er? Er musste den durchschnittlichen Sauerstoffgehalt aller Sensoren im Schiff berechnen, um ein Gesamtbild zu bekommen.

SELECT ROUND(AVG(oxygen_level), 2) AS average_oxygen FROM air_quality_sensors;

Das Ergebnis war alarmierend: 19.25%. Weit unter dem sicheren Wert von 21%. Die Zahl war nicht nur eine Zahl; sie war ein Countdown. Jeder Atemzug, den er tat, machte die Luft an Bord dünner. Die Reparatur des Antriebs musste warten. Sein neues, oberstes Ziel war es, das Leck zu finden und abzudichten. Ein Wettlauf gegen die Zeit und das Vakuum hatte begonnen.

Kapitel 19: Lebenszeichen auslesen – Die Bedrohung nähert sich
Als wäre die Situation nicht schon angespannt genug, schlug plötzlich ein neuer Alarm an. Die externen Bewegungssensoren. Ein Objekt näherte sich dem Wrack. Langsam, aber unaufhaltsam. War es das, was das Signal ausgesendet hatte?

Lio öffnete die Sensordaten. Die Tabelle motion_log war eine einfache Liste von Zeitstempeln und Entfernungen. Um die Natur des Objekts einzuschätzen, musste er wissen, wie gross sein Bewegungsradius war. Er brauchte die minimale und die maximale erfasste Entfernung.

SELECT MIN(distance_m) AS closest_approach, MAX(distance_m) AS furthest_point FROM motion_log;

Die Zahlen, die auf dem Bildschirm erschienen, liessen ihn erstarren. Die maximale Entfernung betrug mehrere Kilometer, aber die minimale Entfernung war nur noch 150 Meter. Und sie wurde immer geringer. Was auch immer da draussen war, es war gross, es war nah, und es kam direkt auf ihn zu. Die Bedrohung war nicht mehr nur abstrakt. Sie hatte eine Position, eine Richtung und sie war fast da.

Kapitel 20: Tagesplan generieren – Logik gegen Chaos
Ein Leck in der Hülle. Ein unbekanntes, sich näherndes Objekt. Ein kaputter Antrieb. Die Aufgaben türmten sich vor Lio auf und drohten ihn zu erdrücken. Panik wäre jetzt der sichere Tod. Er musste einen klaren Kopf bewahren, seine Aufgaben priorisieren und eine nach der anderen abarbeiten. Er beschloss, die CASE-Anweisung zu nutzen, um eine dynamische To-Do-Liste zu erstellen, die ihm half, die Kontrolle zu behalten.

Er erstellte eine Abfrage, die seinen Aufgaben basierend auf ihrer Kategorie und Dringlichkeit eine Prioritätsstufe zuwies.

SELECT task_description, CASE WHEN category = 'Life Support' THEN 1 WHEN category = 'External Threat' THEN 2 ELSE 3 END AS priority FROM tasks ORDER BY priority;

Die Ausgabe war eine geordnete, unmissverständliche Liste:

Abdichtung des Rumpfes bei Sektion 4

Analyse des sich nähernden Objekts

Produktion der Antriebs-Dichtungen

Die SQL-Abfrage hatte das Chaos in seinem Kopf in eine geordnete Struktur verwandelt. Er hatte einen Plan. Es war nicht viel, aber in seiner Situation war ein Plan alles.

(Fortsetzung folgt auf den nächsten Seiten)

Kapitel 21: Notsignal versenden – Eine Flaschenpost an die Sterne
Bevor er sich den beiden unmittelbaren Gefahren stellte, tat Lio etwas, das ein Akt purer, verzweifelter Hoffnung war. Er wollte einen Notruf vorbereiten. Eine automatisierte Nachricht, die ununterbrochen gesendet würde, sobald die Hauptkommunikationsantenne wieder Strom hatte. Wenn er scheitern sollte, wenn das Leck nicht zu stopfen oder die Bedrohung nicht abzuwehren war, dann sollte das Universum wenigstens wissen, dass er hier gewesen war.

Er musste eine Nachricht zusammenstellen, die seine Kennung, seine letzte bekannte Position und einen Hilferuf enthielt. Er nutzte CONCAT, um die einzelnen Teile zu einer einzigen, aussagekräftigen Nachricht zu verbinden und sie mit INSERT in die Sende-Warteschlange zu stellen.

INSERT INTO message_queue (message_content) VALUES (CONCAT('SOS. Kadett Lio-849. Gestrandet auf Andromeda-7. Schiff schwer beschädigt. Unbekanntes Objekt nähert sich. Lebenserhaltung versagt. Bitte um Hilfe. SOS.'));

Der Befehl wurde ohne Fehler ausgeführt. Irgendwo in den stillen Speichermodulen des Schiffes wartete nun seine Nachricht, seine digitale Flaschenpost, darauf, vielleicht eines Tages von jemandem gehört zu werden. Mit diesem kleinen Stück Absicherung wandte er sich wieder den Problemen zu, die ihn umbrachten.

Kapitel 22: KI-Speicher reparieren – Weckruf an eine tote Göttin
Um das sich nähernde Objekt zu identifizieren, brauchte er mehr als nur rohe Sensordaten. Er brauchte die analytischen Fähigkeiten der Bord-KI. Doch die KI war seit dem Absturz grösstenteils stumm. Ihre Datenbank, ai_core_data, war voller Fehler. Viele Abfragen lieferten keine Antwort, weil die entsprechenden Felder leer waren – NULL. Diese leeren Felder verursachten Abstürze in den Analyseprogrammen.

Lio musste diese leeren Felder füllen, um das System wieder stabil zu bekommen. Er entschied sich für einen radikalen Ansatz: Er würde jede leere Antwort mit einem Standardwert überschreiben.

UPDATE ai_core_data SET response = 'DATA CORRUPTED' WHERE response IS NULL;

Der Befehl lief und aktualisierte Tausende von Zeilen. Als er fertig war, versuchte Lio erneut, auf die KI zuzugreifen. Er fragte: "Analysiere die Signatur des externen Objekts." Statt eines Absturzes kam eine Antwort. Sie war bruchstückhaft, aber sie war eine Antwort. ...kristalline Struktur... hohe Energieabgabe... nicht-biologisch... aggressiv... Die KI war nicht mehr tot, sie war nur noch schwer verwundet. Und sie hatte ihm gerade gesagt, dass das Ding da draussen kein Tier war. Es war etwas anderes. Etwas Gefährliches.

Kapitel 23: Bewegung simulieren – Flucht nach vorn
Die KI lieferte eine weitere, alarmierende Information: Die Energiequelle des Objekts störte die Schiffssysteme. Je näher es kam, desto instabiler wurde sein eigener, schwacher Reaktor. Die KI schlug eine riskante Lösung vor: Lio sollte das Schiff verlassen und zu einer externen geothermischen Quelle marschieren, die er zuvor kartiert hatte. Dort könnte er eine unabhängige Energiequelle anzapfen, um die Schilde zu laden.

Der Weg dorthin war jedoch ein Labyrinth aus tiefen Schluchten und steilen Klippen. Ein falscher Schritt würde seinen Tod bedeuten. Er musste den absolut kürzesten Weg finden. Dies war eine klassische Aufgabe für eine rekursive Abfrage, eine RECURSIVE CTE, die alle möglichen Pfade durch das Wegenetz der Karte berechnen und den kürzesten auswählen konnte.

WITH RECURSIVE path(start_node, end_node, route) AS (...) SELECT route FROM path WHERE end_node = 'Geothermal_Vent_01' ORDER BY length(route) LIMIT 1;

Die Abfrage spuckte eine komplexe Kette von Koordinaten aus. Es war sein Weg. Mit seinem Helm unter dem Arm und einem schweren Energiewandler auf dem Rücken trat Lio erneut aus der Luftschleuse. Er floh nicht vor der Bedrohung, er bewegte sich auf sie zu, um die Mittel zu holen, sie zu bekämpfen.

Kapitel 24: Vorratsverbrauch prognostizieren – Der Countdown läuft
Der Marsch zur geothermischen Quelle und die Installation des Energiewandlers kosteten ihn fast drei Tage. Drei Tage, in denen er von seinen konzentrierten Notrationen lebte. Zurück im Schiff, mit der neuen, starken Energiequelle, die langsam die Schildkondensatoren auflud, warf er einen Blick auf seine Vorräte. Der Anblick war erschreckend.

Er musste wissen, wie schlimm es wirklich war. Er musste eine Prognose erstellen. Basierend auf dem Verbrauch der letzten Tage, wie lange würden seine Vorräte noch reichen? Er nutzte die Datumsfunktionen von SQL, um den Verbrauch der letzten Woche zu analysieren.

SELECT AVG(amount_used) FROM resource_usage WHERE resource_type = 'Ration Pack' AND usage_date >= DATE('now', '-7 days');

Der durchschnittliche Verbrauch war alarmierend hoch. Mit dem Ergebnis dieser Abfrage rechnete er schnell im Kopf. Er hatte noch Vorräte für vielleicht vier, maximal fünf Tage. Der Countdown, der mit dem Luftleck begonnen hatte, war nun zu einem unerbittlichen Timer geworden. In weniger als einer Woche musste er dieses Schiff repariert und startklar haben, sonst würde er auf diesem Felsen verhungern, selbst wenn er alle anderen Gefahren überlebte.

Kapitel 25: Flugroute zurück – Der Weg nach Hause
Die Verzweiflung der letzten Prognose wich einer kalten, fieberhaften Entschlossenheit. Es gab keine Zeit mehr für Zögern. Alle Systeme mussten auf ein einziges Ziel ausgerichtet werden: den Start. Die wichtigste Berechnung stand ihm noch bevor – die Route zurück zur Erde.

Die Navigationsdatenbank enthielt eine riesige Sternenkarte mit Tausenden von möglichen Sprungpunkten zwischen den Systemen. Ein direkter Flug war unmöglich; er würde mehrere Sprünge benötigen. Jeder Sprung kostete eine immense Menge an Treibstoff. Er brauchte die Route mit den absolut wenigsten Zwischenstopps. Genau wie bei der Wegsimulation auf dem Planeten war dies eine Aufgabe für eine rekursive Abfrage, nur in einem unvorstellbar grösseren Massstab.

WITH RECURSIVE flight_path(origin, destination, stops) AS (...) SELECT stops FROM flight_path WHERE destination = 'Sol' ORDER BY length(stops) LIMIT 1;

Sein Tablet ächzte unter der Last der Berechnung. Minutenlang schien der Bildschirm eingefroren. Lio wagte kaum zu atmen. Dann, endlich, das Ergebnis. Eine Kette von sieben Sternensystemen, die wie eine rettende Lichterkette zwischen seiner Position und dem hell leuchtenden Punkt namens 'Sol' auf der holografischen Karte aufleuchtete. Andromeda-7 -> Cygnus-X1 -> Kepler-186 -> ... -> Proxima Centauri -> Sol.

Er hatte einen Weg. Er hatte einen Weg nach Hause. Nun musste er nur noch sicherstellen, dass sein Schiff diesen Weg auch überstehen würde.

Kapitel 26: Fehlerhafte Daten korrigieren – Die letzte Säuberung
Bei den letzten Diagnoseläufen vor dem Start stiess Lio auf ein heimtückisches Problem. In den Konfigurationsdateien der Flugsteuerung gab es doppelte Einträge. Vermutlich durch Spannungsschwankungen während der Reparaturen entstanden. Zwei widersprüchliche Befehle für dasselbe System zur selben Zeit wären beim Start eine Katastrophe. Er musste diese Duplikate bereinigen und sicherstellen, dass nur der ursprüngliche, korrekte Eintrag übrig blieb.

Er identifizierte die Duplikate und schrieb eine DELETE-Anweisung, die eine Subquery nutzte, um die ID des jeweils ersten (und damit originalen) Eintrags zu ermitteln und alle anderen zu löschen.

DELETE FROM system_config WHERE id NOT IN (SELECT MIN(id) FROM system_config GROUP BY parameter_key);

Es war eine chirurgische Operation an den Daten. Ein präziser, riskanter Schnitt. Als der Befehl erfolgreich durchlief, atmete er auf. Die Systeme waren nun nicht nur funktional, sie waren auch sauber. Die logische Integrität der Datenbank war wiederhergestellt.

Kapitel 27: Bordkommunikation prüfen – Sprechen alle miteinander?
Ein letzter Test. Funktionieren die Verbindungen zwischen den Systemen? Der Antrieb musste mit der Navigation sprechen, die Lebenserhaltung mit den Sensoren. Ein einzelnes, isoliertes Modul könnte den gesamten Start sabotieren. Er musste nach "Waisen" suchen – Module, die in der Konfiguration existierten, aber in keiner aktiven Verbindung auftauchten.

Ein FULL OUTER JOIN war das Werkzeug der Wahl. Er würde ihm alle Module aus beiden Tabellen (modules und connections) anzeigen und dort NULL-Werte eintragen, wo keine Übereinstimmung gefunden wurde. Genau nach diesen NULL-Werten suchte er.

SELECT m.module_name FROM modules m FULL OUTER JOIN connections c ON m.module_name = c.source_module OR m.module_name = c.target_module WHERE c.source_module IS NULL AND c.target_module IS NULL;

Die Abfrage lieferte ein einziges, kritisches Ergebnis: NAV_BACKUP. Das Notfall-Navigationssystem war nicht mit dem Hauptsystem verbunden. Ein schneller manueller Eingriff und eine physische Kabelbrücke lösten das Problem. Nun waren alle Lichter im Diagnose-Board grün. Alle Systeme waren verbunden. Er war bereit.

Kapitel 28: Schutzschild aktivieren – Die letzte Konfrontation
In dem Moment, als das letzte System online ging, schrillte der Alarm erneut, lauter und dringlicher als je zuvor. Die externe Bedrohung. Das kristalline Objekt hatte seinen langsamen Anflug beendet und raste nun mit unglaublicher Geschwindigkeit auf das Wrack zu. Es war ein Angriff.

Die Energie, die er von der geothermischen Quelle gesammelt hatte, war vollständig in die Schildkondensatoren geflossen. Sie waren bei 100%. Lio riss den Blick vom Diagnose-Bildschirm zum Hauptfenster. Das Objekt war eine schillernde, furchterregende Masse aus scharfen Kanten und pulsierendem Licht. Es füllte bereits den gesamten Himmel aus.

Sein Finger schwebte über der Aktivierungskonsole. Sein letzter SQL-Befehl war eine Sicherheitsabfrage, die das Schild nur aktivierte, wenn die KI die Bedrohung als bestätigt (is_confirmed = TRUE) markiert hatte.

UPDATE defense_systems SET status = 'active' WHERE system_name = 'Schild' AND EXISTS (SELECT 1 FROM threat_analysis WHERE is_confirmed = TRUE);

Er schlug auf "Ausführen". Im selben Augenblick, als die Abfrage durchlief, manifestierte sich eine hauchdünne, wabernde Schicht aus blauer, sechseckiger Energie um das Schiff. Sekundenbruchteile später prallte das kristalline Objekt mit einer stillen, aber gewaltigen Explosion aus Licht auf das Schild. Das gesamte Schiff erzitterte, doch es hielt. Das Schild hielt. Die Kreatur, zurückgeschleudert und sichtlich beschädigt, zog sich langsam zurück. Lio hatte die Konfrontation überlebt. Der Weg war endgültig frei.

(Fortsetzung folgt auf der finalen Seite)

Kapitel 29: Missionslog finalisieren – Ein Zeugnis für die Sterne
Das Adrenalin wich einer tiefen, umfassenden Erschöpfung. Die Bedrohung war verschwunden, die Stille kehrte zurück. Das Schiff war ganz, die Systeme liefen. Er hatte es geschafft.

Bevor er die Startsequenz einleitete, nahm er sich einen letzten, ruhigen Moment. Er öffnete das offizielle Missionslogbuch des Schiffes. Die letzten Einträge waren die automatischen, panischen Meldungen während des Absturzes. Lio wollte seine eigene Geschichte hinzufügen. Ein Zeugnis seines Überlebens, ein Bericht für die Akademie, für die Nachwelt, oder vielleicht nur für sich selbst.

Er formulierte einen einfachen INSERT-Befehl und nutzte die CURRENT_TIMESTAMP-Funktion, um den exakten Zeitpunkt seines Eintrags festzuhalten.

INSERT INTO mission_log (entry_timestamp, message) VALUES (CURRENT_TIMESTAMP, 'Kadett Lio-849. Mission 14-B fehlgeschlagen. Absturz auf Andromeda-7 überlebt. Schiff eigenhändig repariert. Starte Rückflug zur Erde. Mission... erfolgreich.');

Er las die Worte noch einmal. "Mission erfolgreich." Es fühlte sich unwirklich an. Ein einzelner Datensatz, eingefügt in eine Tabelle, aber für ihn war es der Schlusspunkt unter dem dunkelsten und zugleich grössten Kapitel seines jungen Lebens.

Kapitel 30: Startfreigabe – Der letzte Befehl
Er setzte sich in den Pilotensitz. Der Sitz war kalt und fühlte sich fremd an. Er legte seine Hände auf die Steuerkonsole. Alles, was er in den letzten Wochen getan, gelernt und überlebt hatte, lief auf diesen einen Moment, auf diesen einen letzten Befehl hinaus.

Die Startsequenz des Schiffes war durch eine letzte, unumstössliche Sicherheitsabfrage geschützt. Sie würde den Start nur freigeben, wenn eine finale Abfrage, die den Status aller kritischen Module in der pre_flight_check-Tabelle überprüfte, ausnahmslos 'bereit' zurückgab.

Sein Herz hämmerte gegen seine Rippen. Hatte er etwas übersehen? Einen kleinen Fehler in der letzten Datenbereinigung? Einen losen Konnektor? Er tippte den Befehl, seine Finger schwebten einen Moment lang über der Enter-Taste. Dann drückte er sie.

UPDATE launch_control SET launch_approved = TRUE WHERE NOT EXISTS (SELECT 1 FROM pre_flight_check WHERE status != 'bereit');

Die Abfrage lief. Es war die längste Sekunde seines Lebens.

Dann erschien die Bestätigung auf dem Hauptbildschirm. Ein einziges Wort in grossen, leuchtend grünen Buchstaben.

STARTVORGANG: FREIGEGEBEN

Ein tiefes Rumpeln durchdrang das Schiff. Die Triebwerke, die so lange still gewesen waren, erwachten mit einem ohrenbetäubenden, brüllenden Crescendo zum Leben. Lio wurde in seinen Sitz gepresst, eine gewaltige Kraft drückte auf seinen Körper. Durch das Hauptfenster sah er, wie die rote, staubige Oberfläche des Planeten, der sein Gefängnis und sein Lehrmeister gewesen war, unter ihm zurückwich.

Das Schiff stieg höher und höher, durchbrach die dünne, violette Atmosphäre und schoss in die stille, unendliche Schwärze des Alls. Unter ihm wurde Andromeda-7 zu einer kleinen, roten Kugel. Vor ihm lagen die Sterne. Und irgendwo zwischen ihnen, unvorstellbar weit entfernt, aber nun wieder erreichbar, lag sein Zuhause.

Lio lächelte. Der Rückflug ins Leben hatte begonnen.