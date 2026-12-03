"""
Automatische Tests für SQL-Adventure: Mission Andromeda

Ausführen mit:  python tests.py
Die Tests nutzen eine eigene Wegwerf-Datenbank und lassen die echte
andromeda.db sowie alle Spielstände unberührt.
"""

import json
import os
import sys
import tempfile
import unittest

# Isolierte Test-Datenbank VOR dem Import der App konfigurieren
_TEST_DB = os.path.join(tempfile.gettempdir(), 'andromeda_tests.db')
os.environ['ANDROMEDA_DB'] = _TEST_DB

import app_andromeda
from app_andromeda import app, init_database


def _client():
    app.config['TESTING'] = True
    return app.test_client()


def _post_sql(client, kapitel_nr, sql):
    response = client.post('/execute_sql', json={'kapitel_nr': kapitel_nr, 'sql_query': sql})
    return response.get_json()


KAPITEL_1_LOESUNG = "SELECT * FROM system_logs WHERE subsystem = 'Antrieb' AND log_level = 'CRITICAL'"


class AndromedaTestBasis(unittest.TestCase):
    def setUp(self):
        init_database()
        app_andromeda.DEV_MODE = False
        self.client = _client()
        # Frischen Spieler anlegen (Session-Cookie bleibt im Client erhalten)
        self.client.post('/start_game', json={'spieler_name': 'UnitTester'})


class TestKapitelDaten(AndromedaTestBasis):
    def test_alle_30_kapitel_vorhanden(self):
        conn = app_andromeda.get_db()
        anzahl = conn.execute('SELECT COUNT(*) FROM kapitel').fetchone()[0]
        conn.close()
        self.assertEqual(anzahl, 30)

    def test_alle_loesungen_ausfuehrbar(self):
        conn = app_andromeda.get_db()
        for nummer, loesung in conn.execute('SELECT nummer, loesung FROM kapitel'):
            with self.subTest(kapitel=nummer):
                conn.cursor().execute(loesung).fetchall()
            conn.rollback()
        conn.close()

    def test_kapitel12_hat_beschaedigte_logs(self):
        conn = app_andromeda.get_db()
        anzahl = conn.execute(
            "SELECT COUNT(*) FROM system_logs WHERE log_level = 'CORRUPTED' OR log_level IS NULL"
        ).fetchone()[0]
        conn.close()
        self.assertEqual(anzahl, 3)


class TestSeitenAufrufbar(AndromedaTestBasis):
    def test_hauptseiten(self):
        for seite in ['/', '/kapitel/1', '/datenbank_explorer', '/fortschritt']:
            with self.subTest(seite=seite):
                self.assertEqual(self.client.get(seite).status_code, 200)

    def test_unbekanntes_kapitel_404(self):
        self.assertEqual(self.client.get('/kapitel/99').status_code, 404)


class TestDatenbankExplorer(AndromedaTestBasis):
    def test_blendet_interne_sqlite_tabellen_aus(self):
        response = self.client.get('/datenbank_explorer')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn('system_logs', html)
        self.assertNotIn('sqlite_sequence', html)

    def test_zeigt_fallback_fuer_spalten_ohne_typ(self):
        conn = app_andromeda.get_db()
        conn.execute('CREATE TABLE explorer_typ_test (wert)')
        conn.commit()
        conn.close()

        html = self.client.get('/datenbank_explorer').get_data(as_text=True)
        self.assertIn('wert (Typ nicht angegeben)', html)
        self.assertNotIn('wert ()', html)


class TestKapitelSperre(AndromedaTestBasis):
    def test_gesperrtes_kapitel_leitet_um(self):
        response = self.client.get('/kapitel/5')
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.location.endswith('/kapitel/1'))

    def test_execute_sql_auf_gesperrtem_kapitel(self):
        daten = _post_sql(self.client, 10, 'SELECT 1')
        self.assertFalse(daten['success'])
        self.assertIn('freigeschaltet', daten['error'])

    def test_hilfe_auf_gesperrtem_kapitel(self):
        daten = self.client.get('/get_help/10').get_json()
        self.assertFalse(daten['success'])

    def test_korrekte_antwort_schaltet_frei(self):
        daten = _post_sql(self.client, 1, KAPITEL_1_LOESUNG)
        self.assertTrue(daten['correct'])
        self.assertEqual(self.client.get('/kapitel/2').status_code, 200)
        response = self.client.get('/kapitel/3')
        self.assertEqual(response.status_code, 302)


class TestFehlversucheUndLoesung(AndromedaTestBasis):
    def test_loesung_erst_nach_drei_fehlversuchen(self):
        daten = self.client.get('/get_loesung/1').get_json()
        self.assertFalse(daten['success'])

        for erwartet_verfuegbar in [False, False, True]:
            daten = _post_sql(self.client, 1, 'SELECT * FROM system_logs')
            self.assertFalse(daten['correct'])
            self.assertEqual(daten['loesung_verfuegbar'], erwartet_verfuegbar)

        daten = self.client.get('/get_loesung/1').get_json()
        self.assertTrue(daten['success'])
        self.assertIn('SELECT', daten['loesung'])

    def test_korrekte_antwort_setzt_zaehler_zurueck(self):
        _post_sql(self.client, 1, 'SELECT * FROM system_logs')
        daten = _post_sql(self.client, 1, KAPITEL_1_LOESUNG)
        self.assertTrue(daten['correct'])
        self.assertEqual(daten['fehlversuche'], 0)


class TestSqlSchutz(AndromedaTestBasis):
    def test_verbotene_kommandos(self):
        for sql in ['DROP TABLE system_logs',
                    'ALTER TABLE inventory ADD COLUMN x TEXT',
                    'SELECT * FROM spieler_fortschritt',
                    'SELECT * FROM kapitel',
                    'PRAGMA table_info(inventory)']:
            with self.subTest(sql=sql):
                daten = _post_sql(self.client, 1, sql)
                self.assertFalse(daten['success'])
                self.assertIn('nicht erlaubt', daten['error'])

    def test_sql_fehler_wird_sauber_gemeldet(self):
        daten = _post_sql(self.client, 1, 'SELECT * FROM gibtsnicht')
        self.assertFalse(daten['success'])
        self.assertIn('SQL-Fehler', daten['error'])


class TestMutationsKapitel(AndromedaTestBasis):
    def _freischalten_bis(self, kapitel_nr):
        """Fortschritt direkt in der DB setzen, um ein Kapitel zu testen"""
        conn = app_andromeda.get_db()
        conn.execute('UPDATE spieler_fortschritt SET aktuelles_kapitel = ? WHERE spieler_name = ?',
                     (kapitel_nr, 'UnitTester'))
        conn.commit()
        conn.close()

    def test_falsche_mutation_wird_zurueckgerollt(self):
        self._freischalten_bis(12)
        daten = _post_sql(self.client, 12, "DELETE FROM system_logs WHERE log_level = 'CORRUPTED'")
        self.assertFalse(daten['correct'])
        conn = app_andromeda.get_db()
        anzahl = conn.execute(
            "SELECT COUNT(*) FROM system_logs WHERE log_level = 'CORRUPTED' OR log_level IS NULL"
        ).fetchone()[0]
        conn.close()
        self.assertEqual(anzahl, 3, 'Rollback muss die Daten unangetastet lassen')

    def test_korrekte_mutation_wird_uebernommen(self):
        self._freischalten_bis(12)
        daten = _post_sql(self.client, 12,
                          "DELETE FROM system_logs WHERE log_level = 'CORRUPTED' OR log_level IS NULL")
        self.assertTrue(daten['correct'])
        conn = app_andromeda.get_db()
        anzahl = conn.execute(
            "SELECT COUNT(*) FROM system_logs WHERE log_level = 'CORRUPTED' OR log_level IS NULL"
        ).fetchone()[0]
        conn.close()
        self.assertEqual(anzahl, 0)

    def test_alternative_loesung_wird_akzeptiert(self):
        self._freischalten_bis(10)
        daten = _post_sql(self.client, 10,
                          "UPDATE system_status SET status = 'kritisch' WHERE error_code > 100")
        self.assertTrue(daten['correct'])


class TestEntwicklermodus(AndromedaTestBasis):
    def setUp(self):
        super().setUp()
        app_andromeda.DEV_MODE = True

    def tearDown(self):
        app_andromeda.DEV_MODE = False

    def test_alle_kapitel_aufrufbar(self):
        for nr in [5, 15, 30]:
            with self.subTest(kapitel=nr):
                self.assertEqual(self.client.get(f'/kapitel/{nr}').status_code, 200)

    def test_loesung_sofort_einsehbar(self):
        daten = self.client.get('/get_loesung/25').get_json()
        self.assertTrue(daten['success'])

    def test_reset_funktioniert_mehrfach(self):
        for _ in range(2):
            daten = self.client.post('/admin/reset_spiel').get_json()
            self.assertTrue(daten['success'])
        conn = app_andromeda.get_db()
        self.assertEqual(conn.execute('SELECT COUNT(*) FROM kapitel').fetchone()[0], 30)
        self.assertEqual(conn.execute('SELECT COUNT(*) FROM spieler_fortschritt').fetchone()[0], 0)
        conn.close()


class TestResetSchutz(AndromedaTestBasis):
    def test_reset_im_nutzermodus_verboten(self):
        response = self.client.post('/admin/reset_spiel')
        self.assertEqual(response.status_code, 403)


class TestSpielerName(AndromedaTestBasis):
    def test_leerer_name_wird_lio(self):
        daten = self.client.post('/start_game', json={'spieler_name': '   '}).get_json()
        self.assertEqual(daten['spieler_name'], 'Lio')

    def test_langer_name_wird_gekuerzt(self):
        daten = self.client.post('/start_game', json={'spieler_name': 'X' * 100}).get_json()
        self.assertEqual(len(daten['spieler_name']), 40)


if __name__ == '__main__':
    ergebnis = unittest.main(exit=False, verbosity=2)
    try:
        os.remove(_TEST_DB)
    except OSError:
        pass
    sys.exit(0 if ergebnis.result.wasSuccessful() else 1)
