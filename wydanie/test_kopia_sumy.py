"""Testy kopia_sumy.py na małym katalogu tymczasowym."""
import contextlib
import io
import os
import tempfile
import unittest

import kopia_sumy as ks


class SumyKopii(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.zrodlo = os.path.join(self.t.name, "zrodlo")
        os.makedirs(os.path.join(self.zrodlo, "pod"))
        for n, tresc in (("a.txt", "a"), ("pod/zażółć.txt", "b")):
            with open(os.path.join(self.zrodlo, n), "w", encoding="utf-8") as f:
                f.write(tresc)
        self.spis = os.path.join(self.t.name, "spis.sha256")

    def uruchom(self, *a):
        with contextlib.redirect_stdout(io.StringIO()) as o:
            return ks.main(list(a)), o.getvalue()

    def test_zgodne_i_nie_nadpisuje_spisu(self):
        self.assertEqual(self.uruchom("spisz", self.zrodlo, self.spis)[0], 0)
        self.assertEqual(self.uruchom("sprawdz", self.zrodlo, self.spis)[0], 0)
        self.assertEqual(self.uruchom("spisz", self.zrodlo, self.spis)[0], 2)

    def test_zmiana_brak_i_dodatek(self):
        self.uruchom("spisz", self.zrodlo, self.spis)
        with open(os.path.join(self.zrodlo, "a.txt"), "w") as f:
            f.write("inne")
        os.replace(os.path.join(self.zrodlo, "pod", "zażółć.txt"), os.path.join(self.zrodlo, "nowy.txt"))
        kod, tekst = self.uruchom("sprawdz", self.zrodlo, self.spis)
        self.assertEqual(kod, 1)
        for wiersz in ("brakuje: 1", "dodatkowe: 1", "zmienione: 1"):
            self.assertIn(wiersz, tekst)


if __name__ == "__main__":
    unittest.main()
