"""Testy wariantu /pre/. Użycie:  <narzedzia>/venv-pillow/Scripts/python.exe -m unittest discover -s wydanie"""
import os
import tempfile
import unittest

import przedprodukcja as p

PROD = ("Options -MultiViews -Indexes\nErrorDocument 404 /404.html\nRewriteEngine On\n" + p.PRZEKIEROWANIE_PROD +
        "".join(stare + "\n" for stare, _ in p.REGULY if not stare.startswith("ErrorDocument")) +
        'RewriteCond %{REQUEST_FILENAME}.html -f\nRewriteRule ^(.+)$ $1.html [L]\n<IfModule mod_headers.c>\nHeader always set X-Frame-Options "DENY"\n</IfModule>\n')


class Htaccess(unittest.TestCase):
    def setUp(self):
        self.t = p.htaccess(PROD, "/pre/", p.HTPASSWD, p.KORZEN)

    def test_haslo_noindex_i_korzen_na_poczatku(self):
        self.assertTrue(self.t.startswith("AuthType Basic\n"))
        self.assertIn("Require valid-user", self.t)
        self.assertIn('X-Robots-Tag "noindex, nofollow"', self.t)
        self.assertIn(f'SetEnv KD_KORZEN "{p.KORZEN}"', self.t)

    def test_tylko_https_bez_hosta_www_i_bez_hsts(self):
        self.assertNotIn("www.kasiadent.pl", self.t)
        self.assertIn(p.PRZEKIEROWANIE_PRE, self.t)
        self.assertNotIn("Strict-Transport-Security", self.t)

    def test_przekierowania_i_404_z_prefiksem(self):
        for r in ("RewriteRule ^index\\.html$ /pre/ [R=301,L]", "RewriteRule ^(.+)/$ /pre/$1 [R=301,L]", "ErrorDocument 404 /pre/404.html"):
            self.assertIn(r, self.t)
        self.assertIn("RewriteRule ^(.+)$ $1.html [L]", self.t)

    def test_nieznane_wejscie_przerywa(self):
        with self.assertRaises(p.Blad):
            p.htaccess("RewriteEngine On\n", "/pre/", p.HTPASSWD, p.KORZEN)


class Html(unittest.TestCase):
    def test_tylko_sciezki_od_katalogu_glownego(self):
        t = '<a href="/">S</a><a href="/uslugi">U</a><img src="/assets/x.svg"><a href="https://www.kasiadent.pl/">W</a><a href="o-mnie">O</a><link href="//cdn.example/x">'
        w, n = p.html_z_prefiksem(t, "/pre/")
        self.assertEqual(n, 3)
        self.assertEqual(w, '<a href="/pre/">S</a><a href="/pre/uslugi">U</a><img src="/pre/assets/x.svg"><a href="https://www.kasiadent.pl/">W</a><a href="o-mnie">O</a><link href="//cdn.example/x">')

    def test_adresy_formularza(self):
        w, _ = p.html_z_prefiksem('<script src="assets/js/k.js" data-endpoint="/kontakt-wyslij.php" data-znacznik="/kontakt-znacznik.php"></script>', "/pre/")
        self.assertIn('data-endpoint="/pre/kontakt-wyslij.php"', w)
        self.assertIn('data-znacznik="/pre/kontakt-znacznik.php"', w)


class Bezpieczenstwo(unittest.TestCase):
    def test_odrzuca_niebezpieczne_parametry(self):
        we = tempfile.mkdtemp()
        for kw in ({"prefiks": "/test/../"}, {"htpasswd": "/home/x/public_html/.htpasswd"}, {"korzen": "wzgledna"}):
            with self.assertRaises(p.Blad):
                p.przedprodukcja(we, os.path.join(we, "wynik"), **kw)
        self.assertFalse(os.path.exists(os.path.join(we, "wynik")))


if __name__ == "__main__":
    unittest.main()
