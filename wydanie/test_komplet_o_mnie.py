"""KD_WYDANIE=<kandydat> python -m unittest wydanie/test_komplet_o_mnie.py – strażnik stron O mnie (D-351), Python i bash zgodnie."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import komplet_o_mnie as kom

WYDANIE = os.environ.get("KD_WYDANIE")
BASH = shutil.which("bash", path=r"C:\Program Files\Git\bin;C:\Program Files\Git\usr\bin") or shutil.which("bash")


def zmien(k, rel, stare, nowe):
    p = k / rel
    t = p.read_bytes().decode("utf-8")
    assert stare in t, (rel, stare)
    p.write_bytes(t.replace(stare, nowe).encode("utf-8"))


@unittest.skipUnless(WYDANIE, "brak KD_WYDANIE")
class Straznik(unittest.TestCase):
    def setUp(self):
        self.k = Path(tempfile.mkdtemp(), "www")
        shutil.copytree(Path(WYDANIE, "public_html"), self.k)

    def bash(self):
        w = subprocess.run([BASH, "-c", 'set -euo pipefail; export LC_ALL=C; . ./komplet.sh; bledy_o_mnie "$1"', "-", self.k.as_posix()],
                           cwd=Path(__file__).parent / "pre", capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(w.returncode, 0, w.stderr)
        return w.stdout.strip()

    def odrzucone(self, fragment):
        with self.assertRaises(kom.Blad) as e:
            kom.wymagaj(self.k)
        self.assertIn(fragment, str(e.exception))
        if BASH:
            self.assertTrue(self.bash(), fragment)

    def test_pelne_wydanie_przechodzi(self):
        kom.wymagaj(self.k)
        if BASH:
            self.assertEqual(self.bash(), "")

    def test_brak_strony(self):
        (self.k / "en/about.html").rename(self.k.parent / "about.html")
        self.odrzucone("brak en/about.html")

    def test_brak_calego_katalogu_en(self):
        (self.k / "en").rename(self.k.parent / "en")
        self.odrzucone("brak en/about.html")

    def test_noindex(self):
        zmien(self.k, "o-mnie.html", "<title>", '<meta name="robots" content="noindex, follow"><title>')
        self.odrzucone("noindex")

    def test_brak_fotografii(self):
        next(self.k.glob("o-mnie-zdjecia/*")).rename(self.k.parent / "zdjecie")
        kat = self.k / "o-mnie-zdjecia"
        kat.rename(self.k.parent / "odlozone")
        self.odrzucone("brak o-mnie-zdjecia/")

    def test_brak_w_sitemap(self):
        zmien(self.k, "sitemap.xml", "<loc>https://www.kasiadent.pl/o-mnie</loc>", "<loc>https://www.kasiadent.pl/x</loc>")
        self.odrzucone("sitemap.xml")

    def test_brak_galerii(self):
        zmien(self.k, "o-mnie.html", "assets/js/galeria.js", "assets/js/x.js")
        self.odrzucone("galeria.js")


if __name__ == "__main__":
    unittest.main()
