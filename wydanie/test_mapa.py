"""python -m unittest wydanie/test_mapa.py – moduł mapy Google (D-304)."""
import unittest

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mapa

STRONA = ('<main>\n  <a class="btn btn-primary kdj-trasa" href="https://maps.app.goo.gl/x" target="_blank">T</a>\n'
          '  <section class="kontakt-mapa" aria-labelledby="mapa-tytul">\n    <div class="mapa-demo" data-demo="mapa"></div>\n  </section>\n</main>\n')


class Mapa(unittest.TestCase):
    def test_wstaw_pl_i_en(self):
        for rel, j in (("kontakt.html", "pl"), ("en/contact.html", "en")):
            t = mapa.wstaw(rel, STRONA)
            self.assertNotIn("mapa-demo", t)
            self.assertIn("!2d18.361061!3d54.59513!", t)
            self.assertIn(f"!5m2!1s{j}!2s{j}", t)
            self.assertIn("maps/dir/?api=1&amp;destination=54.595130%2C18.361061", t)
            self.assertIn('loading="lazy"', t)
            self.assertNotIn("goo.gl/x", t)

    def test_brak_szkicu_albo_przycisku_to_blad(self):
        for t in ("<main></main>", STRONA.replace("kdj-trasa", "inny")):
            with self.assertRaises(ValueError):
                mapa.wstaw("kontakt.html", t)

    def test_htaccess(self):
        we = 'Header always set Content-Security-Policy "default-src \'self\'; frame-src \'none\'"\n'
        wy = mapa.htaccess(we)
        self.assertTrue(wy.startswith(we))
        self.assertEqual(wy.count("frame-src https://www.google.com"), 1)
        with self.assertRaises(ValueError):
            mapa.htaccess("")


if __name__ == "__main__":
    unittest.main()
