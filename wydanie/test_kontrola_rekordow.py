"""Testy porównania rekordów (prod/kontrola-rekordow.py) na odpowiedziach udawanych – bez sieci."""
import importlib.util
import pathlib
import unittest

SPEC = importlib.util.spec_from_file_location("kr", pathlib.Path(__file__).resolve().parent / "prod" / "kontrola-rekordow.py")
kr = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(kr)
DKIM = "v=DKIM1; k=rsa; p=" + "A" * 392
P = "185.253.212.22"

SZABLON = {
    ("kasiadent.pl", "A"): [P], ("www.kasiadent.pl", "A"): [P], ("nieistniejaca-nazwa.kasiadent.pl", "A"): [P],
    ("mail.kasiadent.pl", "A"): ["185.110.48.173"], ("kasiadent.pl", "MX"): ["10 mail.kasiadent.pl"],
    ("kasiadent.pl", "TXT"): ["v=spf1 include:spf.hostido.pl -all"],
    ("_dmarc.kasiadent.pl", "TXT"): ["v=DMARC1; p=reject; adkim=s; aspf=s"],
    ("x._domainkey.kasiadent.pl", "TXT"): [DKIM],
}


def odpowiedzi(**zmiany):
    d = dict(SZABLON)
    d.update(zmiany.get("z", {}))
    return lambda nazwa, typ: d.get((nazwa, typ), [])


class KontrolaRekordow(unittest.TestCase):
    def test_szablon_zgodny(self):
        self.assertEqual(kr.porownaj("kasiadent.pl", "przed", DKIM, odpowiedzi()), [])

    def test_obciety_dkim_i_spf_z_mechanizmem_a(self):
        r = kr.porownaj("kasiadent.pl", "przed", DKIM, odpowiedzi(z={
            ("x._domainkey.kasiadent.pl", "TXT"): [DKIM[:255]],
            ("kasiadent.pl", "TXT"): ["v=spf1 a mx include:spf.hostido.pl -all"]}))
        self.assertEqual(len(r), 2)

    def test_dwa_rekordy_spf_i_nieoczekiwane_aaaa(self):
        r = kr.porownaj("kasiadent.pl", "przed", DKIM, odpowiedzi(z={
            ("kasiadent.pl", "TXT"): ["v=spf1 include:spf.hostido.pl -all", "v=spf1 mx -all"],
            ("kasiadent.pl", "AAAA"): ["::1"]}))
        self.assertEqual(len(r), 2)

    def test_inny_tekst_obok_spf_nie_przeszkadza(self):
        self.assertEqual(kr.porownaj("kasiadent.pl", "przed", DKIM, odpowiedzi(z={
            ("kasiadent.pl", "TXT"): ["weryfikacja=1", "v=spf1 include:spf.hostido.pl -all"]})), [])

    def test_faza_po_wymaga_serwera_hostido(self):
        self.assertEqual(len(kr.porownaj("kasiadent.pl", "po", DKIM, odpowiedzi())), 2)

    def test_druga_domena_pusty_albo_zapasowy_mx(self):
        baza = {("drkasiadent.pl", "A"): [P], ("www.drkasiadent.pl", "A"): [P],
                ("nieistniejaca-nazwa.drkasiadent.pl", "A"): [P], ("drkasiadent.pl", "TXT"): ["v=spf1 -all"],
                ("_dmarc.drkasiadent.pl", "TXT"): ["v=DMARC1; p=reject; adkim=s; aspf=s"]}
        for mx, ile in ((["0 "], 0), (["10 blackhole.aftermarket.pl"], 0), ([], 1)):
            z = dict(baza, **{})
            z[("drkasiadent.pl", "MX")] = mx
            self.assertEqual(len(kr.porownaj("drkasiadent.pl", "przed", DKIM, lambda n, t: z.get((n, t), []))), ile, mx)

    def test_brak_odpowiedzi_to_roznica(self):
        self.assertTrue(kr.porownaj("kasiadent.pl", "przed", DKIM, lambda n, t: None))


if __name__ == "__main__":
    unittest.main()
