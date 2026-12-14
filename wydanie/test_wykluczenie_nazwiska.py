"""Testy trybu „Wykluczenie nazwiska” i blokady (D-303). Użycie:  <narzedzia>/venv-pillow/Scripts/python.exe -m unittest discover -s wydanie
Testy na prawdziwym pełnym wydaniu działają po ustawieniu KD_WYDANIE=<katalog z public_html i manifest.sha256>; kopie tylko w katalogu tymczasowym."""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import kontrola_wydania as kw
import wykluczenie_nazwiska as wn

WYDANIE = os.environ.get("KD_WYDANIE")
BASH = os.environ.get("KD_BASH") or next((b for b in (r"C:\Program Files\Git\bin\bash.exe", "/bin/bash") if os.path.exists(b)), None)
NAGLOWEK = "### D-400 – Zakończenie trybu „Wykluczenie nazwiska”"
STATUS = "- **Status:** Zatwierdzona"
WPIS = NAGLOWEK + "\n" + STATUS


class TrybAktywny(unittest.TestCase):   # te same przypadki dla Pythona i tryb.sh
    PRZYPADKI = [("pelny D-400", WPIS, "pelny"), ("# opis\r\npelny D-400\r\n", "x\r\n" + WPIS + "\r\n", "pelny"),
                 ("wykluczenie-nazwiska", WPIS, "wykluczenie"), ("", WPIS, "wykluczenie"), (None, WPIS, "wykluczenie"),
                 ("pelny", WPIS, "wykluczenie"), ("pelny D-401", WPIS, "wykluczenie"), ("pelny D-400", "### D-400 – Inna decyzja", "wykluczenie"),
                 ("pelny D-400", "Wzór: " + WPIS, "wykluczenie"), ("pelny D-400", None, "wykluczenie"), ("Pelny D-400", WPIS, "wykluczenie"),
                 ("pelny D-400\nwykluczenie-nazwiska", WPIS, "wykluczenie"), ("pelny D-40", WPIS, "wykluczenie"), ("# pelny D-400", WPIS, "wykluczenie"),
                 ("pelny D-400", NAGLOWEK, "wykluczenie"), ("pelny D-400", NAGLOWEK + "\n- **Status:** Uchylona", "wykluczenie"),
                 ("pelny D-400", NAGLOWEK + "\n- **Status:** Zastąpiona przez D-401", "wykluczenie"),
                 ("pelny D-400", NAGLOWEK + "\n\n### D-401 – Inna\n" + STATUS, "wykluczenie"), ("pelny D-400", WPIS + "\n" + WPIS, "wykluczenie")]

    def test_przypadki(self):
        with tempfile.TemporaryDirectory() as d:
            for i, (tryb, rejestr, wynik) in enumerate(self.PRZYPADKI):
                a, b = Path(d, f"t{i}.txt"), Path(d, f"r{i}.md")
                for p, t in ((a, tryb), (b, rejestr)):
                    if t is not None:
                        p.write_bytes(t.encode("utf-8"))
                self.assertEqual(wn.tryb_aktywny(a, b), wynik, (tryb, rejestr))
                if BASH:
                    w = subprocess.run([BASH, "-c", 'set -euo pipefail; . ./tryb.sh; tryb_wydania "$1" "$2"', "-", a.as_posix(), b.as_posix()],
                                       cwd=Path(__file__).parent / "pre", capture_output=True, text=True, encoding="utf-8")
                    self.assertEqual((w.returncode, w.stdout.strip()), (0, wynik), (tryb, rejestr, w.stderr))

    def test_obowiazuje_wykluczenie(self):
        """Stan zatwierdzony w D-303. Zmienić razem z decyzją kończącą tryb."""
        self.assertEqual(wn.tryb_aktywny(), "wykluczenie")


@unittest.skipUnless(WYDANIE, "ustaw KD_WYDANIE")
class Wydanie(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.we = Path(WYDANIE)
        cls.tmp = tempfile.TemporaryDirectory()
        cls.wy = Path(cls.tmp.name, "wynik")
        cls.przed = {r: wn.suma(cls.we / "public_html" / r) for r in wn.pliki(cls.we / "public_html")}
        cls.raport = wn.buduj(cls.we, cls.wy)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def kopia(self):
        k = Path(tempfile.mkdtemp(dir=self.tmp.name), "www")
        shutil.copytree(self.wy / "public_html", k)
        return k

    def bledy_bash(self, k):
        w = subprocess.run([BASH, "-c", 'set -euo pipefail; export LC_ALL=C; . ./tryb.sh; bledy_wykluczenia "$1"', "-", Path(k).as_posix()],
                           cwd=Path(__file__).parent / "pre", capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(w.returncode, 0, w.stderr)
        return w.stdout

    def odrzucone(self, k, fragment=""):
        with self.assertRaises(wn.Blad) as e:
            wn.wymagaj_trybu(k)
        self.assertIn(fragment, str(e.exception))
        if BASH:
            self.assertIn(fragment, self.bledy_bash(k))
            self.assertTrue(self.bledy_bash(k).strip())

    def test_zakres_zmian_i_zgoda_blokady(self):
        self.assertEqual(self.raport["zmienione"], ["en/about.html", "o-mnie.html", "sitemap.xml"])
        self.assertEqual(wn.wymagaj_trybu(self.wy / "public_html"), "wykluczenie")
        if BASH:
            self.assertEqual(self.bledy_bash(self.wy / "public_html"), "")

    def test_kontrola_wydania(self):
        self.assertEqual(kw.kontrola(self.wy / "public_html", "wykluczenie")[0], [])
        k = self.kopia()
        p = k / "cennik.html"
        p.write_text(p.read_text(encoding="utf-8").replace('rel="canonical" href="https://www.kasiadent.pl/cennik"', 'rel="canonical" href="https://www.kasiadent.pl/x"'), encoding="utf-8")
        (k / "notatki.md").write_text("x", encoding="utf-8")
        bledy = " ".join(kw.kontrola(k, "wykluczenie")[0])
        for f in ("cennik.html: canonical", "notatki.md", "sitemap"):
            self.assertIn(f, bledy)

    def test_wejscie_bez_zmian(self):
        self.assertEqual(self.przed, {r: wn.suma(self.we / "public_html" / r) for r in self.przed})
        self.assertEqual(wn.sprawdz(self.we / "public_html", "pelny"), [])

    def test_odtworzenie_z_zachowanych_plikow(self):
        """Wynik + poza-wydaniem + pełna mapa witryny = bajtowo pełne wydanie."""
        k = self.kopia()
        shutil.copytree(self.wy / "poza-wydaniem", k, dirs_exist_ok=True)
        shutil.copy2(self.we / "public_html" / "sitemap.xml", k / "sitemap.xml")
        self.assertEqual({r: wn.suma(k / r) for r in wn.pliki(k)}, self.przed)

    def test_polityki_bez_zmian(self):
        for r in wn.POLITYKI:
            self.assertEqual(wn.suma(self.wy / "public_html" / r), self.przed[r])

    def test_blokada_pelnego_wydania(self):
        self.odrzucone(self.we / "public_html", "o-mnie.html")

    def test_blokada_pojedynczych_pelnych_elementow(self):
        for r in ("o-mnie.html", "en/about.html", "sitemap.xml"):
            k = self.kopia()
            shutil.copy2(self.we / "public_html" / r, k / r)
            self.odrzucone(k, r)

    def test_blokada_fotografii(self):
        k = self.kopia()
        (k / "o-mnie-zdjecia").mkdir()
        (k / "o-mnie-zdjecia" / "x.webp").write_bytes(b"x")
        self.odrzucone(k, "fotografie")

    def test_wykrywa_nazwisko_w_stronie_pliku_i_nazwie(self):
        for rel, tresc in (("blog.html", b"<p>Dostatniej</p>"), ("robots.txt", "# Katarzynę".encode()), ("assets/katarzyna.txt", b"x"), ("assets/img/og-kasiadent.jpg", b"DOSTATNIA")):
            k = self.kopia()
            (k / rel).write_bytes(((k / rel).read_bytes() if (k / rel).exists() else b"") + tresc)
            self.odrzucone(k, rel)

    def test_wymaga_administratora_w_politykach(self):
        for r in wn.POLITYKI:
            k = self.kopia()
            (k / r).write_text(wn.NAZWISKO.sub("X", (k / r).read_text(encoding="utf-8")), encoding="utf-8")
            self.odrzucone(k, r)

    def test_brak_stron(self):
        k = self.kopia()
        (k / "o-mnie.html").rename(Path(k).parent / "odlozone.html")
        self.odrzucone(k, "o-mnie.html")

    def test_odmowy_budowy(self):
        with self.assertRaises(wn.Blad):
            wn.buduj(self.we, self.wy)            # istniejący katalog
        with self.assertRaises(wn.Blad):
            wn.buduj(self.wy, Path(self.tmp.name, "b"))   # wejście już w trybie wykluczenia


if __name__ == "__main__":
    unittest.main()
