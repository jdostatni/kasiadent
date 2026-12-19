"""Testy porzadki.py na małym katalogu tymczasowym."""
import contextlib
import io
import os
import tempfile
import unittest

import porzadki


def zapisz(p, tresc):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(tresc)


class Porzadki(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.b = self.t.name
        zapisz(os.path.join(self.b, "stare", "pod", "zażółć.txt"), "a")
        zapisz(os.path.join(self.b, "logo", "instalator.exe"), "b")
        zapisz(os.path.join(self.b, "logo", "znak.svg"), "c")
        self.lista = os.path.join(self.b, "lista.txt")
        zapisz(self.lista, "stare\nlogo/instalator.exe\n")
        self.f = os.path.join(self.b, "_odlozone")

    def uruchom(self, *a):
        with contextlib.redirect_stdout(io.StringIO()):
            return porzadki.main(list(a))

    def jest(self, *p):
        return os.path.exists(os.path.join(*p))

    def test_przeniesienie_i_powrot(self):
        self.uruchom("spisz", self.f, self.lista)
        self.assertEqual(self.uruchom("przenies", self.f), 0)
        self.assertFalse(self.jest(self.b, "stare"))
        self.assertTrue(self.jest(self.b, "logo", "znak.svg"))
        self.assertEqual(self.uruchom("sprawdz", self.f), 0)
        self.assertEqual(self.uruchom("przywroc", self.f, "stare/pod"), 0)
        self.assertTrue(self.jest(self.b, "stare", "pod", "zażółć.txt"))
        self.assertEqual(self.uruchom("sprawdz", self.f), 1)
        self.uruchom("przywroc", self.f)
        self.assertTrue(self.jest(self.b, "logo", "instalator.exe"))

    def test_nie_nadpisuje_i_odrzuca_zle_pozycje(self):
        self.uruchom("spisz", self.f, self.lista)
        self.uruchom("przenies", self.f)
        zapisz(os.path.join(self.b, "logo", "instalator.exe"), "nowy")
        self.assertEqual(self.uruchom("przywroc", self.f), 1)
        with open(os.path.join(self.b, "logo", "instalator.exe"), encoding="utf-8") as f:
            self.assertEqual(f.read(), "nowy")
        zapisz(self.lista, "../poza\n")
        with self.assertRaises(SystemExit):
            self.uruchom("spisz", os.path.join(self.b, "_drugi"), self.lista)


if __name__ == "__main__":
    unittest.main()
