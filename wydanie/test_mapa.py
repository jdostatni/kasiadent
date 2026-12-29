"""python -m unittest wydanie/test_mapa.py – moduł mapy Google (D-304, D-350, D-356)."""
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
            self.assertIn("!1s0x46fdbb9ae423cad7%3A0x29caf33c7aa53035!2sdr%20KASIA%20DENT!", t)   # D-350: wizytówka w ramce
            self.assertIn(f"!3m2!1s{j}!2spl!5m2!1s{j}!2spl", t)   # D-356: język interfejsu jak język strony
            self.assertIn("!1d1650!", t)   # D-356: 17 od 640 px, 16 na telefonie
            self.assertIn("&amp;destination_place_id=ChIJ18oj5Jq7_UYRNTClejzzyik", t)
            self.assertIn('loading="lazy"', t)
            self.assertNotIn("goo.gl/x", t)

    def test_brak_szkicu_albo_przycisku_to_blad(self):
        for t in ("<main></main>", STRONA.replace("kdj-trasa", "inny")):
            with self.assertRaises(ValueError):
                mapa.wstaw("kontakt.html", t)

    def test_cel_to_wizytowka(self):
        self.assertEqual(mapa.PUNKT, "54.595177,18.360979")
        self.assertTrue(mapa.TRASA.startswith("https://www.google.com/maps/dir/?api=1&destination=dr%20KASIA%20DENT%2C%20Osadnicza%203%2FB33"))
        for n in ("kontakt", "pierwsza-wizyta"):
            for j in ("pl", "en"):
                t = (Path(__file__).parent.parent / "content" / f"{n}_{j}.md").read_text(encoding="utf-8")
                self.assertIn(f"]({mapa.WIZYTOWKA})", t)
                self.assertNotIn("B5bpqWvXZUWoikfg8", t)
                self.assertNotIn("Csd8QziQhVbjAZY76", t)

    def test_htaccess(self):
        we = 'Header always set Content-Security-Policy "default-src \'self\'; frame-src \'none\'"\n'
        wy = mapa.htaccess(we)
        self.assertTrue(wy.startswith(we))
        self.assertEqual(wy.count("frame-src https://www.google.com"), 1)
        with self.assertRaises(ValueError):
            mapa.htaccess("")


if __name__ == "__main__":
    unittest.main()
