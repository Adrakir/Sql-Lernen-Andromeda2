Teil 1: Die Grundlagen des Waldes (Kapitel 1-15)
Maja und Sophie lernen die grundlegenden Befehle, um Informationen aus der Welt des Orakel-Kristalls abzurufen.

Kapitel 1: Die geheimnisvolle Karte

SQL-Konzept: SELECT ... FROM
Story: Maja und Sophie finden die Karte und den Orakel-Kristall. Ihre allererste Aufgabe ist, aus der Tabelle orte den Namen eines bestimmten Ortes auszulesen, um ihre Reise zu beginnen.
Kapitel 2: Ein Blick auf das Ganze

SQL-Konzept: SELECT *
Story: Sie erreichen die "Murmelwiese" und wollen alles über diesen Ort wissen. Der Kristall lehrt sie, wie sie alle verfügbaren Informationen (alle Spalten) über einen Ort auf einmal abrufen können.
Kapitel 3: Wibilias erste Prüfung

SQL-Konzept: WHERE
Story: Sie treffen die Hexe Wibilia. Sie braucht für einen Trank eine Zutat mit dem Namen 'Mondstaub'. Die Mädchen müssen die Tabelle zutaten nach genau diesem Namen filtern.
Kapitel 4: Die doppelte Bedingung

SQL-Konzept: AND
Story: Wibilia ist zufrieden, aber nun braucht sie eine Zutat, die vom Typ 'Kraut' UND von der Farbe 'blau' ist.
Kapitel 5: Entweder ... oder!

SQL-Konzept: OR
Story: Ein schelmisches Irrlicht blockiert den Weg. Es lässt sie nur passieren, wenn sie ihm eine Beere bringen, die entweder 'süß' ODER 'sauer' schmeckt.
Kapitel 6: Die Suche nach besonderen Beeren

SQL-Konzept: IN
Story: Wibilia schickt sie auf eine größere Sammelquest. Sie sollen alle Kräuter finden, deren Namen in einer bestimmten Liste enthalten sind: ('Sonnenkraut', 'Sternenmoos', 'Flüstergras').
Kapitel 7: Was wir nicht brauchen

SQL-Konzept: NOT IN
Story: Um einen Weg von giftigen Pflanzen zu reinigen, müssen sie alle Pflanzen identifizieren, die NICHT zu den sicheren Arten ('Heilwurz', 'Friedenslilie') gehören.
Kapitel 8: Die Pilze des Nebeltals

SQL-Konzept: BETWEEN
Story: Im Nebeltal wachsen Pilze unterschiedlicher Höhe. Sie dürfen nur die Pilze pflücken, deren Höhe ZWISCHEN 10 und 15 Zentimetern liegt, um die magische Balance nicht zu stören.
Kapitel 9: Das Flüstern im Wind

SQL-Konzept: LIKE
Story: Ein Rätsel führt sie zu einer Kreatur, deren Name auf '-wiesel' endet. Sie müssen die kreaturen-Tabelle mit einem Muster durchsuchen.
Kapitel 10: Die vergessenen Ruinen

SQL-Konzept: IS NULL
Story: Sie finden eine alte Ruine. Um ihren ursprünglichen Zweck herauszufinden, müssen sie in der Tabelle bauwerke nach einem Eintrag suchen, dessen zerstörungsdatum noch nicht ausgefüllt (also NULL) ist.
Kapitel 11: Die aktiven Wächter

SQL-Konzept: IS NOT NULL
Story: Um einen magischen Schutzzauber zu verstehen, müssen sie alle Wächterstatuen finden, die bereits ein aktivierungsdatum haben (also NOT NULL sind).
Kapitel 12: Die Vielfalt der Blumen

SQL-Konzept: DISTINCT
Story: Wibilia möchte wissen, welche unterschiedlichen Farben von Blumen auf der Sonnenlichtung wachsen, ohne jede Farbe mehrfach zu zählen.
Kapitel 13: Die schnellsten Wichtel

SQL-Konzept: ORDER BY ASC
Story: Es findet ein Wichtel-Rennen statt. Maja und Sophie sollen die offizielle Ergebnisliste erstellen und die Wichtel nach ihrer laufzeit aufsteigend sortieren.
Kapitel 14: Die ältesten Bäume

SQL-Konzept: ORDER BY DESC
Story: Ein Baumgeist möchte wissen, welches die drei ältesten Bäume in seinem Hain sind. Die Mädchen müssen die Bäume nach ihrem alter absteigend sortieren.
Kapitel 15: Nur die Top 3

SQL-Konzept: LIMIT
Story: Aufbauend auf Kapitel 14, sollen sie dem Baumgeist nicht alle Bäume, sondern nur die Top 3 der ältesten Bäume anzeigen.
Teil 2: Die Kunst der Zusammenfassung (Kapitel 16-23)
Die Aufgaben werden komplexer. Es geht nicht mehr nur darum, Dinge zu finden, sondern sie zu zählen, zu summieren und zu gruppieren.

Kapitel 16: Die Inventur der Zaubersteine

SQL-Konzept: COUNT(*)
Story: Wibilia hat ihre Zaubersteine verlegt. Die Mädchen sollen herausfinden, wie viele Zaubersteine sie insgesamt in ihrer schatztruhe-Tabelle hat.
Kapitel 17: Die Zählung der leuchtenden Pilze

SQL-Konzept: COUNT(spalte)
Story: Nicht alle Pilze in einer Höhle leuchten. Sie müssen die Anzahl der Pilze zählen, die in der Spalte leuchtkraft einen Wert eingetragen haben.
Kapitel 18: Die magische Energie

SQL-Konzept: SUM()
Story: Um ein Portal zu aktivieren, müssen sie Kristalle sammeln. Sie müssen die energiepunkte aller gesammelten Kristalle summieren, um zu sehen, ob die Energie ausreicht.
Kapitel 19: Das Durchschnittsalter der Waldgeister

SQL-Konzept: AVG()
Story: Ein Weisenrat der Waldgeister tagt. Aus Respekt sollen die Mädchen das Durchschnittsalter (alter) der Geister ermitteln.
Kapitel 20: Der kleinste Edelstein

SQL-Konzept: MIN()
Story: Ein diebischer Kobold hat den kleinsten Edelstein aus einer Sammlung gestohlen. Sie müssen den Minimalwert der Spalte größe herausfinden, um zu wissen, wonach sie suchen müssen.
Kapitel 21: Der höchste Wasserfall

SQL-Konzept: MAX()
Story: Die Karte führt sie zu einem Gebirge. Der nächste Hinweis ist am höchsten Wasserfall versteckt. Sie müssen die maximale höhe aus der Tabelle wasserfälle finden.
Kapitel 22: Die Kreaturen nach Gattung

SQL-Konzept: GROUP BY
Story: Wibilia will Ordnung in ihr Bestiarium bringen. Maja und Sophie sollen für sie zählen, wie viele Kreaturen es pro gattung gibt.
Kapitel 23: Die produktiven Regionen

SQL-Konzept: HAVING
Story: Sie suchen nach einer seltenen Ressource. Sie müssen herausfinden, welche Waldregionen MEHR ALS 5 Vorkommen dieser Ressource haben. Eine Aufgabe für GROUP BY mit einer HAVING-Bedingung.
Teil 3: Die vernetzte Welt (Kapitel 24-30)
Jetzt wird es richtig spannend: Maja und Sophie müssen Informationen aus verschiedenen Tabellen miteinander verknüpfen.

Kapitel 24: Wer isst was?

SQL-Konzept: INNER JOIN
Story: Ein Futterdieb geht um. Sie müssen die Tabelle kreaturen mit der Tabelle leibspeisen verbinden, um eine Liste zu erstellen, welche Kreatur welches Futter frisst.
Kapitel 25: Alle Gnome und ihre Werkzeuge

SQL-Konzept: LEFT JOIN
Story: Sie müssen eine Liste aller Gnome erstellen und ihnen ihre Werkzeuge zuordnen. Wichtig ist, dass auch die Gnome ohne Werkzeug auf der Liste erscheinen.
Kapitel 26: Alle Tränke und ihre Brauer

SQL-Konzept: RIGHT JOIN
Story: Ähnlich wie zuvor, nur andersherum: Sie sollen eine Liste aller bekannten Zaubertränke anzeigen und, falls bekannt, welcher Hexenmeister sie braut. Auch Tränke ohne bekannten Brauer müssen erscheinen.
Kapitel 27: Das große Festmahl

SQL-Konzept: FULL OUTER JOIN
Story: Für ein Fest müssen alle Waldbewohner und alle verfügbaren Speisen aufgelistet werden, um zu sehen, wer kommen könnte und was es zu essen gibt, auch wenn es Überschneidungen oder fehlende Zuordnungen gibt.
Kapitel 28: Die chaotische Magie

SQL-Konzept: CROSS JOIN
Story: Ein Zauber ist schiefgegangen und hat jede Zutat mit jedem möglichen Zauberspruch kombiniert. Sie müssen das Ergebnis dieser chaotischen Magie (einen CROSS JOIN) analysieren, um den Fehler zu finden.
Kapitel 29: Die Verbindung über den Namen

SQL-Konzept: JOIN ... USING
Story: Sie müssen zwei Tabellen verbinden (orte und magiequellen), die beide eine identisch benannte Spalte ort_id haben. Der Kristall lehrt sie die USING-Abkürzung.
Kapitel 30: Die explizite Verbindung

SQL-Konzept: JOIN ... ON
Story: Nun verbinden sie zwei Tabellen, bei denen die Verbindungspalten unterschiedlich heißen (bewohner.id und haustiere.besitzer_id). Hier müssen sie die ON-Bedingung explizit formulieren.
Teil 4: Logik für Fortgeschrittene (Kapitel 31-37)
Die Rätsel erfordern nun verschachtelte Logik und das Vergleichen ganzer Datenmengen.

Kapitel 31: Die überdurchschnittlich alten Kreaturen

SQL-Konzept: Subquery (Unterabfrage)
Story: Sie suchen nach einem weisen Rat. Dafür müssen sie alle Kreaturen finden, deren Alter höher ist als das Durchschnittsalter aller Kreaturen.
Kapitel 32: Eine temporäre Sicht

SQL-Konzept: WITH (Common Table Expression)
Story: Eine komplexe Aufgabe erfordert mehrere Schritte. Sie lernen, mit WITH eine temporäre, benannte Tabelle zu erstellen, um ihre Abfrage übersichtlicher zu gestalten.
Kapitel 33: Logik im Ergebnis

SQL-Konzept: CASE
Story: Sie müssen eine Liste von Pflanzen erstellen und diese je nach Giftigkeit klassifizieren. Mit CASE ... WHEN ... THEN ... END können sie direkt in der Abfrage eine Spalte risiko ('hoch', 'mittel', 'gering') erzeugen.
Kapitel 34: Alle magischen Dinge

SQL-Konzept: UNION
Story: Sie müssen eine Liste aller magischen Gegenstände erstellen, egal ob es sich um 'Steine' oder 'Kräuter' handelt. UNION hilft ihnen, die Ergebnisse aus zwei Abfragen zu einer einzigen, sauberen Liste zu kombinieren.
Kapitel 35: Die komplette Inventur, mit Duplikaten

SQL-Konzept: UNION ALL
Story: Für eine genaue Bestandsaufnahme müssen sie zwei Lagerlisten zusammenführen und dabei auch doppelt vorhandene Einträge beibehalten, um die exakte Menge zu sehen.
Kapitel 36: Was haben sie gemeinsam?

SQL-Konzept: INTERSECT
Story: Sie müssen herausfinden, welche magischen Zutaten sowohl im Nordwald als auch im Süd-Hain wachsen, um die Schnittmenge zu finden.
Kapitel 37: Was ist einzigartig?

SQL-Konzept: EXCEPT
Story: Wibilia will wissen: Welche Zaubersprüche kennt sie, die der alte Magier Gilius NICHT kennt? Eine perfekte Aufgabe für EXCEPT.
Teil 5: Die Welt verändern (Kapitel 38-40)
Das große Finale: Maja und Sophie können die Welt nicht nur auslesen, sondern sie aktiv gestalten und heilen.

Kapitel 38: Die Geburt einer neuen Blume

SQL-Konzept: INSERT INTO
Story: Durch die Kombination zweier Pflanzen erschaffen sie eine neue, leuchtende Blume. Um sie im Wald lebensfähig zu machen, müssen sie einen neuen Eintrag für die "Sternenlilie" in die flora-Tabelle einfügen.
Kapitel 39: Die Heilung des verfluchten Golems

SQL-Konzept: UPDATE
Story: Sie treffen einen traurigen Stein-Golem, dessen Status in der wächter-Tabelle auf 'verflucht' steht. Nachdem sie das Gegenmittel gebraut haben, dürfen sie seinen Status mit einem UPDATE-Befehl auf 'geheilt' ändern.
Kapitel 40: Das Löschen des Leidens

SQL-Konzept: DELETE
Story: Die Quelle des Fluchs ist ein alter, bösartiger Eintrag in der Tabelle uralte_flueche. Nachdem sie das letzte Rätsel gelöst und bewiesen haben, dass sie würdig sind, erhalten sie die Erlaubnis, diesen Eintrag endgültig zu löschen. Der Wald ist geheilt, und in der Truhe des Golems finden sie den "Amethyst der Freundschaft und des Wissens". Das Abenteuer ist bestanden.