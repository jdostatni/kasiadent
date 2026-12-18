"""Testy prod/dkim-weryfikacja.py na własnoręcznie podpisanej wiadomości – bez sieci."""
import base64
import hashlib
import importlib.util
import pathlib
import random
import unittest

SPEC = importlib.util.spec_from_file_location("dw", pathlib.Path(__file__).resolve().parent / "prod" / "dkim-weryfikacja.py")
dw = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(dw)


def _pierwsza(los, bity):
    while True:
        p = los.getrandbits(bity) | (1 << (bity - 1)) | 1
        if all(pow(a, p - 1, p) == 1 for a in (2, 3, 5, 7, 11, 13, 17, 19)) and (p - 1) % 65537:
            return p


def _klucz(ziarno):
    los = random.Random(ziarno)                       # klucz wyłącznie do testów
    p, q = _pierwsza(los, 512), _pierwsza(los, 512)
    return p * q, 65537, pow(65537, -1, (p - 1) * (q - 1))


def _der(tag, dane):
    n = len(dane)
    dl = bytes([n]) if n < 128 else bytes([0x82]) + n.to_bytes(2, "big")
    return bytes([tag]) + dl + dane


def _rekord(n, e):
    liczba = lambda x: _der(2, x.to_bytes(x.bit_length() // 8 + 1, "big"))
    spki = _der(0x30, _der(0x30, b"\x06\x00") + _der(3, b"\x00" + _der(0x30, liczba(n) + liczba(e))))
    return "v=DKIM1; k=rsa; p=" + base64.b64encode(spki).decode()


KLUCZ, INNY = _klucz(1), _klucz(2)
TRESC = b"Wiadomosc   probna \r\nfikcyjna\r\n\r\n\r\n"
GLOWA = [b"From: Formularz <formularz@kasiadent.pl>", b"To: kontakt@kasiadent.pl", b"Subject: Proba\r\n formularza"]


def _wiadomosc():
    n, _, d = KLUCZ
    bh = base64.b64encode(hashlib.sha256(dw.luzna_tresc(TRESC)).digest()).decode()
    sygn = ("DKIM-Signature: v=1; a=rsa-sha256; c=relaxed/relaxed; d=kasiadent.pl; s=x;\r\n"
            " h=From:To:Subject:Date; bh=%s;\r\n b=" % bh).encode()
    nag, _ = dw.rozbierz(b"\r\n".join(GLOWA) + b"\r\n\r\n")
    skrot = dw.skrot_naglowkow(nag, sygn, "From:To:Subject:Date")
    dl = (n.bit_length() + 7) // 8
    t = dw.SKROT_SHA256 + skrot
    em = b"\x00\x01" + b"\xff" * (dl - len(t) - 3) + b"\x00" + t
    b = base64.b64encode(pow(int.from_bytes(em, "big"), d, n).to_bytes(dl, "big"))
    return b"\r\n".join([sygn + b[:40] + b"\r\n " + b[40:]] + GLOWA) + b"\r\n\r\n" + TRESC


class WeryfikacjaDkim(unittest.TestCase):
    def setUp(self):
        self.klucze = {"A": dw.klucz_publiczny(_rekord(*KLUCZ[:2])), "B": dw.klucz_publiczny(_rekord(*INNY[:2]))}

    def wynik(self, surowe):
        return "\n".join(dw.sprawdz(surowe, self.klucze))

    def test_wlasciwy_i_obcy_klucz(self):
        w = self.wynik(_wiadomosc())
        self.assertIn("klucz A: podpisano tym kluczem\n  nagłówki zgodne", w)
        self.assertIn("klucz B: NIE pasuje", w)
        self.assertIn("treść: zgodna", w)

    def test_plik_z_konca_linii_lf(self):
        self.assertIn("nagłówki zgodne", self.wynik(_wiadomosc().replace(b"\r\n", b"\n")))

    def test_dopisek_spam_w_temacie(self):
        w = self.wynik(_wiadomosc().replace(b"Subject: ", b"Subject: [SPAM] "))
        self.assertIn("po usunięciu „[SPAM]”", w)

    def test_zmieniony_naglowek_i_tresc(self):
        w = self.wynik(_wiadomosc().replace(b"To: kontakt", b"To: inny").replace(b"fikcyjna", b"zmieniona"))
        self.assertIn("nagłówki ZMIENIONE", w)
        self.assertIn("treść: ZMIENIONA", w)

    def test_sam_naglowek_wskazuje_klucz(self):
        w = self.wynik(_wiadomosc().split(b"\r\nFrom:")[0])
        self.assertIn("klucz A: podpisano tym kluczem", w)
        self.assertNotIn("treść", w)


if __name__ == "__main__":
    unittest.main()
