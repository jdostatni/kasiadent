"""python -m unittest wydanie/test_prototyp_mapy.py – prototyp mapy na sztucznym mini-wydaniu."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKRYPT = Path(__file__).with_name("prototyp_mapy.py")
CSP = "default-src 'self'; frame-src 'none'; object-src 'none'"


def wydanie(d):
    (d / "en").mkdir(parents=True)
    (d / "assets/css").mkdir(parents=True)
    (d / "assets/js").mkdir()
    for rel in ("kontakt.html", "en/contact.html", "index.html"):
        (d / rel).write_text("<head></head><main>\n  <p>x</p>\n</main>\n", encoding="utf-8")
    (d / ".htaccess").write_text(f'Header always set Content-Security-Policy "{CSP}"\n', encoding="utf-8")


class Prototyp(unittest.TestCase):
    def buduj(self, t, wariant):
        zr, cel = Path(t, "we"), Path(t, "wy")
        wydanie(zr)
        subprocess.run([sys.executable, "-B", str(SKRYPT), str(zr), str(cel), "--wariant", wariant], check=True, capture_output=True)
        self.assertNotIn("kontakt-mapa", (zr / "kontakt.html").read_text(encoding="utf-8"))   # wejście bez zmian
        self.assertEqual((cel / "index.html").read_bytes(), (zr / "index.html").read_bytes())
        h = (cel / ".htaccess").read_text(encoding="utf-8")
        self.assertIn(CSP, h)   # pozostałe strony: frame-src 'none'
        self.assertIn("frame-src https://www.google.com", h)
        return (cel / "kontakt.html").read_text(encoding="utf-8"), (cel / "en/contact.html").read_text(encoding="utf-8")

    def test_bezposredni(self):
        with tempfile.TemporaryDirectory() as t:
            pl, en = self.buduj(t, "bezposredni")
            for s, j in ((pl, "pl"), (en, "en")):
                self.assertIn(f"!3m1!1s{j}!", s)
                self.assertIn('loading="lazy"', s)
                self.assertLess(s.index("<iframe"), s.index("</main>"))

    def test_zgoda_bez_ramki_przed_kliknieciem(self):
        with tempfile.TemporaryDirectory() as t:
            for s in self.buduj(t, "zgoda"):
                self.assertEqual(s.count("<iframe"), 1)
                self.assertTrue(s.index("<template>") < s.index("<iframe") < s.index("</template>"))
                self.assertIn("maps.app.goo.gl/B5bpqWvXZUWoikfg8", s)


if __name__ == "__main__":
    unittest.main()
