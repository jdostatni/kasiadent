"""Testy funkcji optymalizacji. Użycie:  <narzedzia>/venv-pillow/Scripts/python.exe -m unittest discover -s wydanie"""
import re
import unittest

import optymalizuj as o


class Komentarze(unittest.TestCase):
    def test_css_zachowuje_napisy_i_url(self):
        t = '/* wewn. */\na::after { content: "/* nie komentarz */"; }\nb { background: url(data:image/svg+xml,/*x*/); } /* koniec */\n'
        w = o.css_bez_komentarzy(t)
        self.assertNotIn("wewn.", w)
        self.assertNotIn("koniec", w)
        self.assertIn('"/* nie komentarz */"', w)
        self.assertIn("url(data:image/svg+xml,/*x*/)", w)

    def test_css_komentarz_sklejony_z_kodem_przerywa(self):
        with self.assertRaises(o.Blad):
            o.css_bez_komentarzy("a/**/.b { }")

    def test_js_zachowuje_napisy_wzorce_i_szablony(self):
        t = '// NIEWDROŻONY\nvar a = "http://x/* y */", b = /\\/\\*[/]/g, c = `// ${a} /* z */`; /* blok */ f(a); // ogon\n'
        w = o.js_bez_komentarzy(t)
        for slowo in ("NIEWDROŻONY", "blok", "ogon"):
            self.assertNotIn(slowo, w)
        for fragment in ('"http://x/* y */"', "/\\/\\*[/]/g", "`// ${a} /* z */`", "f(a);"):
            self.assertIn(fragment, w)

    def test_php_bez_komentarzy(self):
        w = o.php_bez_komentarzy("<?php\ndeclare(strict_types=1);\n/* Wersja NIEWDROŻONA */\n$a = '// tekst'; // ogon\n# inny\necho $a;\n")
        self.assertNotIn("NIEWDRO", w)
        self.assertNotIn("ogon", w)
        self.assertNotIn("inny", w)
        self.assertIn("'// tekst'", w)

    def test_robots_i_htaccess(self):
        self.assertEqual(o.linie_bez_komentarzy("# notatka D-284\nUser-agent: *\nAllow: /\n\n# druga\nUser-agent: GPTBot\nDisallow: /\n"),
                         "User-agent: *\nAllow: /\n\nUser-agent: GPTBot\nDisallow: /\n")


class Landmark(unittest.TestCase):
    def test_pasek_cta_staje_sie_nav_bez_zmiany_zawartosci(self):
        h = '<div class="cta-bar">\n  <a class="btn btn-primary btn-block" href="kontakt">Umów wizytę</a>\n</div>'
        w, n = o.cta_landmark(h)
        self.assertEqual(n, 1)
        self.assertEqual(w, '<nav class="cta-bar" aria-label="Umów wizytę">\n  <a class="btn btn-primary btn-block" href="kontakt">Umów wizytę</a>\n</nav>')

    def test_pasek_cta_en(self):   # wersja angielska (D-300): etykieta landmarku = tekst przycisku
        h = '<div class="cta-bar">\n  <a class="btn btn-primary btn-block" href="contact">Book an appointment</a>\n</div>'
        w, n = o.cta_landmark(h)
        self.assertEqual(n, 1)
        self.assertIn('<nav class="cta-bar" aria-label="Book an appointment">', w)


class Naglowki(unittest.TestCase):
    def test_bez_hsts_i_bez_unsafe(self):
        self.assertNotIn("Strict-Transport-Security", o.HTACCESS_NAGLOWKI)
        self.assertNotIn("unsafe-", o.CSP)
        for d in ("default-src 'self'", "frame-ancestors 'none'", "object-src 'none'"):
            self.assertIn(d, o.CSP)

    def test_rewalidacja_skompresowanych_i_brak_komentarzy_w_wydaniu(self):
        linia = next(l for l in o.HTACCESS_NAGLOWKI.splitlines() if l.startswith('RequestHeader edit "If-None-Match"'))
        wzorzec = re.findall(r"'([^']*)'", linia)[0]
        self.assertEqual(re.sub(wzorzec, r'"\1", "\2"', '"2d7-abc-gzip"'), '"2d7-abc-gzip", "2d7-abc"')
        self.assertFalse([l for l in o.HTACCESS_NAGLOWKI.splitlines() if l.startswith("#")])

    def test_cache_immutable_tylko_dla_nazw_ze_skrotem(self):
        wzorzec = re.search(r'<FilesMatch "(\\\.\[0-9a-f\][^"]*)">', o.HTACCESS_NAGLOWKI).group(1)
        self.assertTrue(re.search(wzorzec, "kd-sans.0218a979.woff2"))
        self.assertFalse(re.search(wzorzec, "foto-start-hero3-4096.webp"))


class Reguly404(unittest.TestCase):
    WEJSCIE = ("ErrorDocument 404 /404.html\nRewriteEngine On\nRewriteCond %{ENV:REDIRECT_STATUS} !^$\nRewriteRule ^ - [L]\n"
               "RewriteCond %{ENV:REDIRECT_STATUS} ^$\nRewriteRule ^404(\\.html)?$ - [R=404,L]\nRewriteRule ^(.+)/$ /$1 [R=301,L]\n")

    def test_zamiana_dokladnie_raz(self):
        w = o.reguly_404(self.WEJSCIE)
        self.assertIn("RewriteRule ^404$ - [R=404,L]\n", w)
        self.assertNotIn("^404(\\.html)?$", w)
        self.assertEqual(w.count("RewriteRule ^ - [L]"), 1)
        self.assertIn("ErrorDocument 404 /404.html", w)
        with self.assertRaises(o.Blad):
            o.reguly_404(w)   # drugi raz – reguł wejściowych już nie ma

    def test_przebieg_wewnetrzny_rozpoznany_po_the_request(self):
        warunek = o.REGULY_404[0][1].splitlines()[1]
        wzorzec = re.search(r"!(\^.*)$", warunek).group(1)
        zewnetrzny = lambda uri, zadanie: bool(re.search(wzorzec, f"{uri}::GET {zadanie} HTTP/1.1"))
        self.assertTrue(zewnetrzny("/o-mnie", "/o-mnie"))
        self.assertTrue(zewnetrzny("/o-mnie", "/o-mnie?x=1"))
        self.assertTrue(zewnetrzny("/404.html", "/404.html"))
        self.assertFalse(zewnetrzny("/404.html", "/nie-ma"))          # dokument błędu
        self.assertFalse(zewnetrzny("/o-mnie.html", "/o-mnie"))       # przepisanie /nazwa -> nazwa.html
        self.assertFalse(zewnetrzny("/a", "/ab"))


if __name__ == "__main__":
    unittest.main()
