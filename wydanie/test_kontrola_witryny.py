"""Testy kontroli przekierowań (prod/kontrola-witryny.py) na serwerze udawanym – bez sieci."""
import importlib.util
import pathlib
import unittest

SPEC = importlib.util.spec_from_file_location("kw", pathlib.Path(__file__).resolve().parent / "prod" / "kontrola-witryny.py")
kw = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(kw)


def poprawny(schemat, host, sciezka):
    if schemat == "https" and host == "www.kasiadent.pl":
        return 200, ""
    return 301, "https://www.kasiadent.pl" + sciezka


class KontrolaWitryny(unittest.TestCase):
    def test_zgodna_konfiguracja(self):
        w = kw.sprawdz(poprawny)
        self.assertEqual(len(w), 16)
        self.assertTrue(all(ok for ok, _ in w))

    def test_alias_z_ta_sama_strona_bez_przekierowania(self):
        w = kw.sprawdz(lambda s, h, p: (200, "") if "drkasiadent" in h else poprawny(s, h, p))
        self.assertEqual(sum(not ok for ok, _ in w), 8)

    def test_zly_cel_zly_kod_i_brak_odpowiedzi(self):
        def zly(schemat, host, sciezka):
            if host == "kasiadent.pl":
                return 301, "https://www.kasiadent.pl/"          # gubi ścieżkę
            if host == "drkasiadent.pl":
                return 302, "https://www.kasiadent.pl" + sciezka
            if host == "www.drkasiadent.pl":
                raise OSError("brak")
            return poprawny(schemat, host, sciezka)
        self.assertEqual(sum(not ok for ok, _ in kw.sprawdz(zly)), 10)


if __name__ == "__main__":
    unittest.main()
