Spielablauf & Code: Mission Andromeda - Das Echo der Zeit (Anfänger-Version)

Struktur pro Kapitel:
Jeder Codeblock enthält:

    Story & Aufgabe als SQL-Kommentare.

    DDL (Data Definition Language): Den CREATE TABLE Befehl.

    DML (Data Manipulation Language): INSERT Befehle für Beispieldaten.

    Lösungs-Platzhalter: Ein Bereich für die Abfrage des Spielers.

Kapitel 1: Crew-Manifest

SQL

-- Kapitel 1: Crew-Manifest
-- Story: Du bist Elara, 15, auf der Jungfernfahrt deines selbst entworfenen Schiffs, der Pioneer. Captain Rostova bittet dich, zur Übung das Crew-Manifest aufzurufen.
-- Aufgabe: Dein erster SQL-Befehl! Zeige die Spalten 'name' und 'rang' aus der Tabelle 'crew_manifest' an.

--- Tabellenstruktur (DDL) ---
CREATE TABLE crew_manifest (
  id INTEGER,
  name TEXT,
  rang TEXT
);

--- Beispieldaten (DML) ---
INSERT INTO crew_manifest (id, name, rang) VALUES
(1, 'Eva Rostova', 'Captain'),
(2, 'Elara Renner', 'Kadett-Ingenieurin'),
(3, 'Kepler', 'Canine Companion');

--- Deine Lösung hier ---
/*
  SELECT ... FROM ...;
*/

Kapitel 2: System-Check nach dem Absturz

SQL

-- Kapitel 2: System-Check nach dem Absturz
-- Story: Der Sprung ist katastrophal fehlgeschlagen. Nach der Notlandung musst du dir einen schnellen Überblick über den Zustand des Schiffes verschaffen.
-- Aufgabe: Zeige ALLE Informationen aus der Tabelle 'schiffssysteme' an, um den vollen Status zu sehen.

--- Tabellenstruktur (DDL) ---
CREATE TABLE schiffssysteme (
  system_name TEXT,
  status TEXT,
  energie_level_prozent INTEGER
);

--- Beispieldaten (DML) ---
INSERT INTO schiffssysteme (system_name, status, energie_level_prozent) VALUES
('Lebenserhaltung', 'Online', 100),
('Faltungs-Antrieb', 'Zerstört', 0),
('Navigation', 'Fehler', 5),
('Kommunikation', 'Offline', 0);

--- Deine Lösung hier ---
/*
  SELECT ... FROM ...;
*/

Kapitel 3: Mineralien-Scan

SQL

-- Kapitel 3: Mineralien-Scan
-- Story: Ihr seid auf dem Planeten gestrandet. Captain Rostova schickt dich auf eine erste Expedition, um Ressourcen für eine Reparatur zu finden. Dein Armreif-Scanner hat einige Mineralienvorkommen protokolliert.
-- Aufgabe: Das Kommunikationssystem benötigt Iridium. Finde alle gescannten Orte, bei denen das 'mineral_typ' 'Iridium' ist.

--- Tabellenstruktur (DDL) ---
CREATE TABLE mineralien_scans (
  ort_id TEXT,
  mineral_typ TEXT,
  konzentration_prozent INTEGER
);

--- Beispieldaten (DML) ---
INSERT INTO mineralien_scans (ort_id, mineral_typ, konzentration_prozent) VALUES
('Felsspalte A', 'Eisen', 78),
('Kristallader B', 'Iridium', 95),
('Höhle C', 'Silikat', 40),
('Unterwasserader D', 'Iridium', 65);

--- Deine Lösung hier ---
/*
  SELECT ... FROM ... WHERE ...;
*/