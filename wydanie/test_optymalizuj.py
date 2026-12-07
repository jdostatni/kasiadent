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


if __name__ == "__main__":
    unittest.main()
