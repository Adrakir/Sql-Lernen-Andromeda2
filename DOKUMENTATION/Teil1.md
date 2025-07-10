Spiel: Maja & Sophie: Abenteuer im SQL-Wald

Kapitel 1: Die geheimnisvolle Karte
SQL-Lernziel: SELECT ... FROM
Die Geschichte: An einem sonnigen Nachmittag entdecken die besten Freundinnen Maja und Sophie eine alte Pergamentrolle in einer Eiche im verwunschenen Fliederwald. Auf der Karte ist ein Pfad zu einem Stern gezeichnet, mit den Worten: "Wo die Logik spricht, das Dunkel bricht." Der Pfad führt sie zu einem Steinsockel, auf dem ein milchig-weißer Kristall ruht. Als sie ihn berühren, erwacht er zum Leben. "Ich bin der Orakel-Kristall", flüstert eine Stimme in ihren Köpfen. "Stellt mir Fragen in der alten Sprache, um eure Reise zu beginnen." Sophie hat eine Idee: "Fragen wir ihn, wohin uns der Stern auf der Karte führen soll!"
Die Aufgabe:
Kontext: Der Kristall zeigt eine Tabelle namens orte mit den Spalten id, name, und symbol_auf_karte.
Prompt: "Orakel, zeige uns den Namen des Ortes, der auf der Karte mit einem 'Stern' markiert ist."
Die Lösung:
SQL

SELECT name FROM orte WHERE symbol_auf_karte = 'Stern';
Kapitel 2: Ein Blick auf das Ganze
SQL-Lernziel: SELECT *
Die Geschichte: Die Antwort des Kristalls lautet "Murmelwiese". Dort angekommen, sind Maja und Sophie überwältigt von den vielen bunten Blumen und summenden Insekten. "Ich wünschte, wir wüssten alles über diesen Ort", sagt Maja. Der Orakel-Kristall leuchtet auf und erklärt: "Ihr könnt mich anweisen, euch alle bekannten Details zu einem Thema zu zeigen."
Die Aufgabe:
Kontext: Der Kristall kann auf die Tabelle orte zugreifen.
Prompt: "Orakel, zeige uns alle Informationen, die du über die 'Murmelwiese' hast."
Die Lösung:
SQL

SELECT * FROM orte WHERE name = 'Murmelwiese';
Kapitel 3: Wibilias erste Prüfung
SQL-Lernziel: WHERE
Die Geschichte: Auf der Murmelwiese treffen sie eine quirlige, rothaarige Hexe. "Ich bin Wibilia Wackelzahn!", kichert sie. "Ihr wollt die Geheimnisse des Waldes lüften? Dann helft mir! Für meinen Trank brauche ich dringend 'Mondstaub'. Findet heraus, in welcher Höhle ich ihn gelagert habe!"
Die Aufgabe:
Kontext: Die Tabelle zutatenlager hat die Spalten zutat, lagerort_typ, lagerort_name.
Prompt: "Orakel, finde den Namen des Lagerorts für die Zutat 'Mondstaub'."
Die Lösung:
SQL

SELECT lagerort_name FROM zutatenlager WHERE zutat = 'Mondstaub';
Kapitel 4: Die doppelte Bedingung
SQL-Lernziel: AND
Die Geschichte: Sie finden den Mondstaub in der "Flüstergrotte". Wibilia ist beeindruckt. "Nicht schlecht! Aber jetzt wird es kniffliger. Ich brauche noch etwas: ein Kraut, das blau ist. Nur das blaue Sonnenkraut hilft gegen Schluckauf!"
Die Aufgabe:
Kontext: Die Tabelle flora enthält die Spalten pflanzenname, typ ('Kraut', 'Blume', 'Pilz') und farbe.
Prompt: "Orakel, finde den Namen der Pflanze, die ein 'Kraut' ist UND die Farbe 'blau' hat."
Die Lösung:
SQL

SELECT pflanzenname FROM flora WHERE typ = 'Kraut' AND farbe = 'blau';
Kapitel 5: Entweder ... oder!
SQL-Lernziel: OR
Die Geschichte: Ein Irrlicht versperrt den Weg. "Ich habe Hunger!", fiept es. "Bringt mir eine Frucht vom Waldboden. Es ist mir egal, ob sie 'süß' oder 'sauer' schmeckt, Hauptsache, sie ist lecker!"
Die Aufgabe:
Kontext: Die Tabelle früchte hat die Spalten name und geschmack.
Prompt: "Orakel, zeige uns die Namen aller Früchte, deren Geschmack 'süß' ODER 'sauer' ist."
Die Lösung:
SQL

SELECT name FROM früchte WHERE geschmack = 'süß' OR geschmack = 'sauer';

Teil 1: Die Grundlagen des Waldes (Fortsetzung)
Kapitel 6: Die Suche nach besonderen Beeren (IN)

Geschichte: Wibilia schickt sie los, um eine Liste spezifischer, seltener Kräuter für einen Wachstumstrank zu finden.
Prompt: "Orakel, zeige uns die Standorte der Kräuter 'Sonnenkraut', 'Sternenmoos' und 'Flüstergras'."
Lösung: SELECT standort FROM flora WHERE pflanzenname IN ('Sonnenkraut', 'Sternenmoos', 'Flüstergras');
Kapitel 7: Was wir nicht brauchen (NOT IN)

Geschichte: Ein Pfad ist von giftigen und harmlosen Pflanzen überwuchert. Sie müssen die giftigen identifizieren, indem sie alle Pflanzen anzeigen, die NICHT zu den bekannten harmlosen Arten gehören.
Prompt: "Orakel, liste alle Pflanzen auf diesem Pfad, deren Namen NICHT 'Heilwurz' oder 'Friedenslilie' sind."
Lösung: SELECT pflanzenname FROM pfad_flora WHERE pflanzenname NOT IN ('Heilwurz', 'Friedenslilie');
Kapitel 8: Die Pilze des Nebeltals (BETWEEN)

Geschichte: Im Nebeltal wachsen magische Pilze, aber nur die mittelhohen haben die richtige Wirkung.
Prompt: "Orakel, zeige uns alle Pilze, deren Höhe ZWISCHEN 10 AND 15 Zentimetern liegt."
Lösung: SELECT pilzname FROM pilze WHERE höhe BETWEEN 10 AND 15;
Kapitel 9: Das Flüstern im Wind (LIKE)

Geschichte: Ein Rätsel eines Windgeistes besagt: "Mein bester Freund ist ein Tier, dessen Name mit 'Feder' beginnt."
Prompt: "Orakel, finde alle Kreaturen, deren Name mit 'Feder' beginnt."
Lösung: SELECT name FROM kreaturen WHERE name LIKE 'Feder%';
Kapitel 10: Die vergessenen Ruinen (IS NULL)

Geschichte: Sie erkunden eine Ruine und wollen wissen, welche Kammern noch unentdeckte Geheimnisse bergen.
Prompt: "Orakel, zeige uns alle Kammern der Ruine, deren Spalte geheimnis_entdeckt_am leer ist."
Lösung: SELECT kammer_name FROM ruinen_kammern WHERE geheimnis_entdeckt_am IS NULL;
Kapitel 11: Die aktiven Wächter (IS NOT NULL)

Geschichte: Ein Schutzzauber wird von Wächterstatuen aufrechterhalten. Sie müssen wissen, welche Wächter bereits aktiv sind.
Prompt: "Orakel, liste alle Wächter, deren Spalte aktivierungs_zeitpunkt NICHT leer ist."
Lösung: SELECT wächter_name FROM wächterstatuen WHERE aktivierungs_zeitpunkt IS NOT NULL;
Kapitel 12: Die Vielfalt der Blumen (DISTINCT)

Geschichte: Wibilia braucht für einen Regenbogen-Trank eine Blume von jeder Farbe, die auf der Sonnenlichtung wächst.
Prompt: "Orakel, zeige uns alle einzigartigen Farben der Blumen auf der 'Sonnenlichtung'."
Lösung: SELECT DISTINCT farbe FROM blumen WHERE standort = 'Sonnenlichtung';
Kapitel 13: Die schnellsten Wichtel (ORDER BY ASC)

Geschichte: Nach einem Wichtel-Rennen sollen Maja und Sophie die offizielle Rangliste erstellen, vom schnellsten zum langsamsten.
Prompt: "Orakel, sortiere alle Teilnehmer des Wichtel-Rennens aufsteigend nach ihrer laufzeit."
Lösung: SELECT name, laufzeit FROM wichtel_rennen ORDER BY laufzeit ASC;
Kapitel 14: Die ältesten Bäume (ORDER BY DESC)

Geschichte: Ein Baumgeist möchte seine drei ältesten Brüder ehren und bittet die Mädchen, sie zu identifizieren.
Prompt: "Orakel, sortiere die Bäume im 'Alten Hain' absteigend nach ihrem alter."
Lösung: SELECT baumname, alter FROM bäume WHERE hain = 'Alter Hain' ORDER BY alter DESC;
Kapitel 15: Nur die Top 3 (LIMIT)

Geschichte: Der Baumgeist ist von der langen Liste überfordert und bittet sie, ihm nur die drei ältesten zu nennen.
Prompt: "Orakel, zeige uns nur die Top 3 der ältesten Bäume aus dem 'Alten Hain'."
Lösung: SELECT baumname, alter FROM bäume WHERE hain = 'Alter Hain' ORDER BY alter DESC LIMIT 3;
Teil 2: Die Kunst der Zusammenfassung
Kapitel 16: Die Inventur der Zaubersteine (COUNT(*))

Geschichte: Wibilia ist sich sicher, dass ein diebischer Niffler einen ihrer Zaubersteine gestohlen hat. Sie müssen nachzählen.
Prompt: "Orakel, zähle die exakte Anzahl aller Steine in Wibilias schatztruhe."
Lösung: SELECT COUNT(*) FROM schatztruhe WHERE besitzer = 'Wibilia';
Kapitel 17: Die Zählung der leuchtenden Pilze (COUNT(spalte))

Geschichte: In einer Höhle brauchen sie Licht. Sie müssen herausfinden, wie viele der Pilze eine Leuchtkraft besitzen.
Prompt: "Orakel, zähle die Pilze in der 'Dunkelgrotte', die einen Eintrag in der Spalte leuchtkraft_in_lumen haben."
Lösung: SELECT COUNT(leuchtkraft_in_lumen) FROM pilze WHERE höhle = 'Dunkelgrotte';
Kapitel 18: Die magische Energie (SUM())

Geschichte: Ein altes Portal benötigt eine Gesamtenergiemenge von 1000 Einheiten. Sie müssen die Energie ihrer gesammelten Kristalle summieren.
Prompt: "Orakel, summiere die energiepunkte aller Kristalle in unserem Inventar."
Lösung: SELECT SUM(energiepunkte) FROM inventar WHERE typ = 'Kristall';
Kapitel 19: Das Durchschnittsalter der Waldgeister (AVG())

Geschichte: Sie werden zu einem Rat der Waldgeister eingeladen und möchten aus Höflichkeit wissen, wie alt die Anwesenden im Durchschnitt sind.
Prompt: "Orakel, berechne das Durchschnittsalter aller Mitglieder des 'Rat der Weisen'."
Lösung: SELECT AVG(alter) FROM waldgeister WHERE rat = 'Rat der Weisen';
Kapitel 20: Der kleinste Edelstein (MIN())

Geschichte: Ein Kobold hat den winzigsten Edelstein aus einer Mine gestohlen. Sie müssen seine Größe herausfinden, um ihn identifizieren zu können.
Prompt: "Orakel, finde die kleinste größe_in_mm unter allen Edelsteinen in der 'Kristallmine'."
Lösung: SELECT MIN(größe_in_mm) FROM edelsteine WHERE mine = 'Kristallmine';
Kapitel 21: Der höchste Wasserfall (MAX())

Geschichte: Eine Legende besagt, dass der Eingang zu einem Feenreich hinter dem höchsten Wasserfall der Region liegt.
Prompt: "Orakel, was ist die maximale höhe_in_metern eines Wasserfalls im 'Riesengebirge'?"
Lösung: SELECT MAX(höhe_in_metern) FROM wasserfälle WHERE gebiet = 'Riesengebirge';
Kapitel 22: Die Kreaturen nach Gattung (GROUP BY)

Geschichte: Wibilia hat den Überblick verloren. Sie möchte wissen, wie viele Tiere sie von jeder Gattung in ihrem magischen Bestiarium hat.
Prompt: "Orakel, zähle die Anzahl der Kreaturen für jede gattung."
Lösung: SELECT gattung, COUNT(*) FROM kreaturen GROUP BY gattung;
Kapitel 23: Die ertragreichen Regionen (HAVING)

Geschichte: Sie suchen nach einer seltenen Mondblume. Sie blüht nur in Gebieten, in denen es mehr als 5 magische Quellen gibt.
Prompt: "Orakel, zeige uns die Waldregionen, die MEHR ALS 5 magische Quellen haben."
Lösung: SELECT region FROM quellen GROUP BY region HAVING COUNT(*) > 5;
Teil 3: Die vernetzte Welt
Kapitel 24: Wer isst was? (INNER JOIN)

Geschichte: Im Wald herrscht Unruhe, weil die Tiere das falsche Futter fressen. Maja und Sophie müssen eine Futterliste erstellen.
Prompt: "Orakel, verbinde die Tabelle kreaturen mit leibspeisen, um eine Liste zu erstellen, die zeigt, welche Kreatur welche Speise bevorzugt."
Lösung: SELECT k.name, l.speise FROM kreaturen k JOIN leibspeisen l ON k.id = l.kreatur_id;
Kapitel 25: Alle Gnome und ihre Werkzeuge (LEFT JOIN)

Geschichte: Der Gnom-Vorarbeiter braucht eine Inventurliste. Er will alle Gnome sehen, und falls sie ein Werkzeug haben, soll dieses auch angezeigt werden.
Prompt: "Orakel, liste alle Gnome und ihre Werkzeuge auf. Zeige auch die Gnome an, die gerade kein Werkzeug besitzen."
Lösung: SELECT g.name, w.werkzeug_name FROM gnome g LEFT JOIN werkzeuge w ON g.id = w.gnom_id;
Kapitel 26: Alle Tränke und ihre Brauer (RIGHT JOIN)

Geschichte: Sie finden ein altes Rezeptbuch und wollen wissen, welche Tränke darin von bekannten Hexenmeistern stammen.
Prompt: "Orakel, liste alle Tränke aus dem Buch auf und zeige den Namen des Braumeisters, falls er in unserer Hexenmeister-Tabelle existiert."
Lösung: SELECT h.name, t.trank_name FROM hexenmeister h RIGHT JOIN tränke t ON h.id = t.braumeister_id;
Kapitel 27: Das große Festmahl (FULL OUTER JOIN)

Geschichte: Für ein Fest des Waldes müssen sie herausfinden, welche Gäste eingeladen sind und welche Speisen verfügbar sind, um alle möglichen Kombinationen und auch Gäste ohne Lieblingsspeise (und umgekehrt) zu sehen.
Prompt: "Orakel, erstelle eine vollständige Liste aller eingeladenen gäste und aller speisen und zeige ihre Zuordnungen, falls vorhanden."
Lösung: SELECT g.name, s.speise FROM gäste g FULL OUTER JOIN speisen s ON g.lieblingsspeise_id = s.id;
Kapitel 28: Die chaotische Magie (CROSS JOIN)

Geschichte: Wibilias Zauberlehrling hat versehentlich jede Zutat mit jedem Zauberspruch kombiniert. Um das Chaos zu verstehen, müssen sie sich alle möglichen Kombinationen ansehen.
Prompt: "Orakel, zeige uns das Ergebnis der Kreuzung aller zutaten mit allen zaubersprüchen."
Lösung: SELECT zutat.name, spruch.name FROM zutaten CROSS JOIN zaubersprüche;
Kapitel 29: Die Verbindung über den Namen (JOIN ... USING)

Geschichte: Sie müssen die Tabellen orte und magie_signaturen verbinden. Glücklicherweise heißt die Verbindungspalte in beiden Tabellen ort_id.
Prompt: "Orakel, verbinde orte und magie_signaturen über ihre gemeinsame Spalte."
Lösung: SELECT * FROM orte JOIN magie_signaturen USING (ort_id);
Kapitel 30: Die explizite Verbindung (JOIN ... ON)

Geschichte: Die Tabellen bewohner und haustiere sollen verbunden werden, aber die Spalten heißen bewohner.id und haustiere.besitzer_id.
Prompt: "Orakel, verbinde die Bewohner mit ihren Haustieren über ihre unterschiedlichen ID-Spalten."
Lösung: SELECT b.name, h.tier_name FROM bewohner b JOIN haustiere h ON b.id = h.besitzer_id;
Teil 4: Logik für Fortgeschrittene
Kapitel 31: Die überdurchschnittlich alten Kreaturen (Subquery)

Geschichte: Sie müssen einen weisen Rat von einer Kreatur einholen, die älter ist als der Durchschnitt aller Waldbewohner.
Prompt: "Orakel, finde die Namen der Kreaturen, deren Alter höher ist als das Durchschnittsalter."
Lösung: SELECT name FROM kreaturen WHERE alter > (SELECT AVG(alter) FROM kreaturen);
Kapitel 32: Eine temporäre Sicht (WITH)

Geschichte: Eine komplexe Aufgabe erfordert die Analyse der Bewohner des Nordwaldes. Sie lernen, mit WITH zuerst die relevante Gruppe zu definieren.
Prompt: "Orakel, erstelle eine temporäre Sicht der Nordwaldbewohner und zeige mir dann die häufigste Gattung aus dieser Gruppe."
Lösung: WITH nordwald_bewohner AS (SELECT * FROM kreaturen WHERE region = 'Nordwald') SELECT gattung, COUNT(*) FROM nordwald_bewohner GROUP BY gattung ORDER BY COUNT(*) DESC LIMIT 1;
Kapitel 33: Logik im Ergebnis (CASE)

Geschichte: Sie müssen eine Liste von Pflanzen für Wibilia erstellen und diese je nach Giftigkeit klar kennzeichnen.
Prompt: "Orakel, liste alle Pflanzen auf und füge eine Spalte 'Risiko' hinzu: 'Hoch' wenn giftig=1, 'Gering' wenn giftig=0."
Lösung: SELECT pflanzenname, CASE WHEN giftig = 1 THEN 'Hoch' ELSE 'Gering' END AS risiko FROM pflanzen;
Kapitel 34: Alle magischen Dinge (UNION)

Geschichte: Für eine Inventur müssen sie eine einzige Liste aller magischen Gegenstände erstellen, egal ob es sich um Steine aus der edelsteine-Tabelle oder Kräuter aus der kräuter-Tabelle handelt.
Prompt: "Orakel, erstelle eine kombinierte Liste der Namen aller magischen Edelsteine und aller magischen Kräuter."
Lösung: SELECT name FROM edelsteine WHERE magisch = 1 UNION SELECT name FROM kräuter WHERE magisch = 1;
Kapitel 35: Die komplette Inventur, mit Duplikaten (UNION ALL)

Geschichte: Wibilia will die exakte Anzahl aller Gegenstände aus zwei verschiedenen Truhen wissen, auch wenn die gleichen Gegenstände in beiden Truhen liegen.
Prompt: "Orakel, liste alle Gegenstände aus truhe1 und truhe2 auf, ohne Duplikate zu entfernen."
Lösung: SELECT gegenstand FROM truhe1 UNION ALL SELECT gegenstand FROM truhe2;
Kapitel 36: Was haben sie gemeinsam? (INTERSECT)

Geschichte: Ein Gnom und eine Fee streiten sich, wer die selteneren Blumen kennt. Maja und Sophie sollen die Blumen finden, die BEIDE kennen.
Prompt: "Orakel, zeige uns die Schnittmenge der Blumen, die in der gnom_liste und der feen_liste stehen."
Lösung: SELECT blumenname FROM gnom_liste INTERSECT SELECT blumenname FROM feen_liste;
Kapitel 37: Was ist einzigartig? (EXCEPT)

Geschichte: Wibilia möchte ihre Zauberspruch-Sammlung erweitern und wissen, welche Sprüche der Magier Gilius kennt, die sie noch nicht in ihrem Buch hat.
Prompt: "Orakel, zeige alle Sprüche aus Gilius' Buch, die NICHT in Wibilias Buch stehen."
Lösung: SELECT spruchname FROM gilius_buch EXCEPT SELECT spruchname FROM wibilia_buch;
Teil 5: Die Welt verändern
Kapitel 38: Die Geburt einer neuen Blume (INSERT INTO)

Geschichte: Durch Magie züchten Maja und Sophie eine neue Blume, die "Sternenlilie". Damit sie im Wald überleben kann, muss sie in der offiziellen Flora-Datenbank registriert werden.
Prompt: "Orakel, wir haben eine neue Blume erschaffen! Füge eine neue Zeile in die flora-Tabelle ein: Name 'Sternenlilie', Typ 'Blume', Farbe 'silber'."
Lösung: INSERT INTO flora (pflanzenname, typ, farbe) VALUES ('Sternenlilie', 'Blume', 'silber');
Kapitel 39: Die Heilung des verfluchten Golems (UPDATE)

Geschichte: Sie finden einen traurigen Stein-Golem, dessen Zustand in der wächter-Tabelle als 'verflucht' vermerkt ist. Nachdem sie ihm ein Heilmittel geben, dürfen sie seinen Zustand im Orakel-Kristall aktualisieren.
Prompt: "Orakel, wir haben den Golem 'Bröckel' geheilt! Ändere seinen status in der wächter-Tabelle von 'verflucht' auf 'geheilt'."
Lösung: UPDATE wächter SET status = 'geheilt' WHERE name = 'Bröckel';
Kapitel 40: Das Löschen des Leidens (DELETE)

Geschichte: Die Quelle des Fluchs ist ein Eintrag in der Tabelle uralte_flueche. Der geheilte Golem gibt ihnen die Erlaubnis, diesen Eintrag für immer zu entfernen und den Wald zu reinigen. Dies ist ihre letzte, mächtigste Tat.
Prompt: "Orakel, der Fluch ist gebrochen! Lösche den Eintrag aus der uralte_flueche-Tabelle, dessen Name 'Fluch des ewigen Grolls' ist."
Lösung: DELETE FROM uralte_flueche WHERE fluch_name = 'Fluch des ewigen Grolls';
Abschluss: Nachdem der letzte Befehl ausgeführt wurde, leuchtet der ganze Wald auf. Der Orakel-Kristall bedankt sich bei Maja und Sophie. In einer Truhe finden sie das "Amulett der Freundschaft und des Wissens", das Symbol ihres unglaublichen Abenteuers. Sie haben nicht nur dem Wald geholfen, sondern auch eine mächtige neue Sprache gelernt.