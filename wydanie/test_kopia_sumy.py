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

    def test_pomin_tylko_foldery_na_pierwszym_poziomie(self):
        for n in ("_do-usuniecia-1/x.txt", "pod/_do-usuniecia-2/y.txt"):
            os.makedirs(os.path.join(self.zrodlo, os.path.dirname(n)))
            with open(os.path.join(self.zrodlo, n), "w") as f:
                f.write("x")
        self.uruchom("spisz", self.zrodlo, self.spis, "--pomin", "_do-usuniecia-*")
        with open(self.spis, encoding="utf-8") as f:
            tekst = f.read()
        self.assertNotIn("_do-usuniecia-1/", tekst)
        self.assertIn("pod/_do-usuniecia-2/y.txt", tekst)
        self.assertEqual(self.uruchom("sprawdz", self.zrodlo, self.spis, "--pomin", "_do-usuniecia-*")[0], 0)

    def test_kilka_wykluczen_takze_w_glebi(self):
        for n in ("_do-a/x.txt", "pod/kandydat-1/y.txt", "pod/wydanie/z.txt"):
            os.makedirs(os.path.join(self.zrodlo, os.path.dirname(n)), exist_ok=True)
            with open(os.path.join(self.zrodlo, n), "w") as f:
                f.write("x")
        pomin = ("--pomin", "_do-*", "--pomin", "pod/kandydat-*")
        self.uruchom("spisz", self.zrodlo, self.spis, *pomin)
        with open(self.spis, encoding="utf-8") as f:
            tekst = f.read()
        self.assertNotIn("_do-a/", tekst)
        self.assertNotIn("kandydat-1", tekst)
        self.assertIn("pod/wydanie/z.txt", tekst)
        self.assertEqual(self.uruchom("sprawdz", self.zrodlo, self.spis, *pomin)[0], 0)

    @unittest.skipUnless(os.name == "nt", "robocopy tylko w Windows")
    def test_kopia_pomija_te_same_foldery_co_spis(self):
        """Regresja 20.12.2026: /XD z samą nazwą pominął też .git/worktrees/kasiadent-wt-* (brakowało 8 plików)."""
        wazne = "kasiadent/.git/worktrees/kasiadent-wt-a/HEAD"
        for n in (wazne, "kasiadent-wt-a/y.txt", "_do-usuniecia-1/x.txt", "pod/_do-usuniecia-2/z.txt"):
            os.makedirs(os.path.join(self.zrodlo, os.path.dirname(n)), exist_ok=True)
            with open(os.path.join(self.zrodlo, n), "w") as f:
                f.write("x")
        pomin = ("--pomin", "_do-usuniecia-*", "--pomin", "kasiadent-wt-*")
        cel, dziennik = os.path.join(self.t.name, "kopia"), os.path.join(self.t.name, "robocopy.txt")
        self.assertEqual(self.uruchom("spisz", self.zrodlo, self.spis, *pomin)[0], 0)
        self.assertEqual(self.uruchom("kopiuj", self.zrodlo, cel, dziennik, *pomin)[0], 0)
        kod, tekst = self.uruchom("sprawdz", cel, self.spis)
        self.assertEqual(kod, 0, tekst)
        for n in (wazne, "pod/_do-usuniecia-2/z.txt"):
            self.assertTrue(os.path.isfile(os.path.join(cel, n)), n)
        for n in ("kasiadent-wt-a", "_do-usuniecia-1"):
            self.assertFalse(os.path.exists(os.path.join(cel, n)), n)
        self.assertEqual(self.uruchom("kopiuj", self.zrodlo, cel, dziennik, *pomin)[0], 2)


if __name__ == "__main__":
    unittest.main()
