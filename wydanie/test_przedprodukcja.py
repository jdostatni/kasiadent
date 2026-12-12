"""Testy wariantu /pre/. Użycie:  <narzedzia>/venv-pillow/Scripts/python.exe -m unittest discover -s wydanie"""
import os
import re
import tempfile
import unittest
from unittest import mock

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

    def test_reguly_en_z_prefiksem(self):   # wersja angielska (D-300)
        t = p.htaccess(PROD + "".join(stare + "\n" for stare, _ in p.REGULY_EN), "/pre/", p.HTPASSWD, p.KORZEN)
        for r in ("RewriteRule ^en$ /pre/en/ [R=301,L]", "RewriteRule ^en/index\\.html$ /pre/en/ [R=301,L]"):
            self.assertIn(r, t)
        self.assertNotIn("en/404.html", t)   # dokument błędu EN tylko w en/.htaccess

    def test_niekompletne_reguly_en_przerywaja(self):
        with self.assertRaises(p.Blad):
            p.htaccess(PROD + p.REGULY_EN[0][0] + "\n", "/pre/", p.HTPASSWD, p.KORZEN)

    def test_blok_if_przerywa(self):   # LiteSpeed ignoruje ErrorDocument w <If> (próba na /pre/, 2026-12-08)
        with self.assertRaises(p.Blad):
            p.htaccess(PROD + '<If "%{REQUEST_URI} =~ m#^/en/#">\nErrorDocument 404 /en/404.html\n</If>\n', "/pre/", p.HTPASSWD, p.KORZEN)

    def test_htaccess_en_z_prefiksem(self):
        self.assertEqual(p.htaccess_en(p.HTACCESS_EN, "/pre/"), "ErrorDocument 404 /pre/en/404.html\n")
        self.assertEqual(p.htaccess_en(p.HTACCESS_EN.replace("\n", "\r\n"), "/pre/"), "ErrorDocument 404 /pre/en/404.html\n")

    def test_htaccess_en_inna_tresc_przerywa(self):
        for t in ("", "RewriteEngine On\n" + p.HTACCESS_EN, p.HTACCESS_EN + "RewriteOptions Inherit\n", "ErrorDocument 404 /404.html\n"):
            with self.assertRaises(p.Blad):
                p.htaccess_en(t, "/pre/")


class Wariant(unittest.TestCase):   # cały przebieg na małym wejściu PL + EN
    def setUp(self):   # małe wejście nie ma stron O mnie; blokada trybu ma własny test niżej i w test_wykluczenie_nazwiska.py
        m = mock.patch.object(p.wykluczenie_nazwiska, "wymagaj_trybu")
        self.blokada = m.start()
        self.addCleanup(m.stop)

    def test_blokada_trybu_przerywa_przed_zapisem(self):   # D-303
        we = self.wejscie()
        wy = os.path.join(os.path.dirname(we), "wynik")
        self.blokada.side_effect = p.wykluczenie_nazwiska.Blad("BLOKADA")
        with self.assertRaises(p.Blad):
            p.przedprodukcja(we, wy)
        self.assertFalse(os.path.exists(wy))

    def wejscie(self, en_htaccess=True, dodatkowy=None):
        we = os.path.join(tempfile.mkdtemp(), "public_html")
        os.makedirs(os.path.join(we, "en"))
        pliki = {".htaccess": PROD + "".join(stare + "\n" for stare, _ in p.REGULY_EN),
                 "404.html": '<a href="/">S</a>', "kontakt.html": '<form action="/kontakt-wyslij.php">',
                 "en/404.html": '<a href="/en/">H</a>', "en/contact.html": '<form action="/kontakt-wyslij.php">', "index.html": "<p>x</p>"}
        if en_htaccess:
            pliki["en/.htaccess"] = p.HTACCESS_EN
        if dodatkowy:
            pliki[dodatkowy] = p.HTACCESS_EN
        for rel, t in pliki.items():
            os.makedirs(os.path.dirname(os.path.join(we, rel)), exist_ok=True)
            open(os.path.join(we, rel), "w", encoding="utf-8", newline="").write(t)
        return we

    def test_en_htaccess_z_prefiksem_w_manifeście(self):
        we = self.wejscie()
        wy = os.path.join(os.path.dirname(we), "wynik")
        zmiany, n = p.przedprodukcja(we, wy)
        self.assertIn("en/.htaccess", zmiany)
        self.assertEqual(open(os.path.join(wy, "pre", "en", ".htaccess"), encoding="utf-8").read(), "ErrorDocument 404 /pre/en/404.html\n")
        self.assertIn("  en/.htaccess\n", open(os.path.join(wy, "manifest.sha256"), encoding="utf-8").read())

    def test_brak_en_htaccess_przerywa(self):
        we = self.wejscie(en_htaccess=False)
        with self.assertRaises(p.Blad):
            p.przedprodukcja(we, os.path.join(os.path.dirname(we), "wynik"))

    def test_nieoczekiwany_htaccess_przerywa(self):
        we = self.wejscie(dodatkowy="uslugi/.htaccess")
        with self.assertRaises(p.Blad):
            p.przedprodukcja(we, os.path.join(os.path.dirname(we), "wynik"))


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


PRE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pre")


def czytaj(nazwa):
    return open(os.path.join(PRE, nazwa), encoding="utf-8").read()


class SkryptyPre(unittest.TestCase):
    def test_nic_nie_jest_usuwane(self):
        for n in ("pre-serwer.sh", "wdroz-pre.sh", "tryb.sh"):
            kod = "\n".join(l for l in czytaj(n).splitlines() if not l.lstrip().startswith("#"))
            self.assertIsNone(re.search(r"\brm\b|\brmdir\b|--force|\bunlink\b|find [^|]*-delete", kod), n)

    def test_cel_poza_test_i_straznicy(self):
        s = czytaj("pre-serwer.sh")
        self.assertIn('LIVE="$DOM/pre"', s)
        self.assertIn('stop "cel w /test/"', s)
        self.assertIn("odcisk_test", s)
        self.assertIn('stop "dowiązanie symboliczne', s)
        self.assertIn("--no-same-owner --no-same-permissions", s)
        self.assertNotRegex(s, r'"\$TEST"/[^*]|mv [^\n]*"\$TEST"')   # /test/ tylko odczytywany (odcisk)
        for wymog in ("AuthType Basic", "AuthUserFile", "Require valid-user", "noindex", "SetEnv KD_KORZEN", "Strict-Transport-Security"):
            self.assertIn(wymog, s)

    def test_wysylka_zablokowana_w_konfiguracji(self):
        w = czytaj("konfiguracja-pre.wzor.php")
        self.assertIn("'srodowisko' => 'test'", w)
        self.assertIn("'zablokowana' => true", w)
        for k in ("host", "od", "do"):
            self.assertRegex(w, rf"'{k}' => '[^']*\.invalid'")
        self.assertIn('str_ends_with($k->smtp["do"], ".invalid")', czytaj("pre-serwer.sh"))

    def test_diagnostyka_bez_danych(self):
        d = czytaj("kd-diagnostyka.php")
        self.assertEqual(re.findall(r"\$ip\b", d).count("$ip"), 4)   # przypisanie + trzy filter_var – adres nie jest wypisywany
        self.assertNotRegex(d, r"=>\s*\$(korzen|rk|dok|env|ip)\s*[,\])]")   # zmienna nie jest wypisywana wprost (tylko w wyrażeniach logicznych)
        self.assertNotRegex(d, r"\b(echo|print|var_dump|print_r)\b(?!\s+json_encode)")
        self.assertNotIn("HTTP_AUTHORIZATION", d)

    def test_bez_podstawiania_procesow(self):   # Hostido (CageFS): brak /dev/fd, bash 4.4
        for n in ("pre-serwer.sh", "wdroz-pre.sh", "tryb.sh"):
            kod = "\n".join(re.sub(r"(^|\s)#.*", "", l) for l in czytaj(n).splitlines())   # bez komentarzy
            self.assertNotRegex(kod, r"[<>]\(", n)

    def test_konce_wierszy_lf(self):
        self.assertIn("cat tryb.sh pre-serwer.sh; } | tr -d '\\r'", czytaj("wdroz-pre.sh"))
        atr = open(os.path.join(PRE, "..", "..", ".gitattributes"), encoding="utf-8").read()
        self.assertIn("*.sh text eol=lf", atr)

    def test_cron_bez_danych_osobowych(self):
        s = czytaj("pre-serwer.sh")
        self.assertIn("s/[^ @<>]+@[^ @<>]+/<email>/g", s)
        self.assertIn("flock -n", s)
        self.assertIn("cron-bledy.log", s)


class Dowiazania(unittest.TestCase):
    def test_wejscie_z_dowiazaniem_odrzucone(self):
        we = tempfile.mkdtemp()
        open(os.path.join(we, "a.txt"), "w").close()
        try:
            os.symlink(os.path.join(we, "a.txt"), os.path.join(we, "b.txt"))
        except (OSError, NotImplementedError):
            self.skipTest("system nie pozwala tworzyć dowiązań")
        with self.assertRaises(p.Blad):
            p.przedprodukcja(we, os.path.join(we, "wynik"))


if __name__ == "__main__":
    unittest.main()
