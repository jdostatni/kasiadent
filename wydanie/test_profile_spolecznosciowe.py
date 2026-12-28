"""python -m unittest wydanie/test_profile_spolecznosciowe.py – profile Facebook i Instagram w stopce i danych strukturalnych (D-346)."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import profile_spolecznosciowe as profile

STRONA = ('<footer><div class="f-col f-brand">\n        <img src="x.svg" alt="dr KASIA DENT">\n        <p>Opis.</p>\n      </div>\n'
          '<div class="f-col"><p>Kontakt</p></div></footer>')


def ld(**pola):
    return '<script type="application/ld+json">' + json.dumps({"@graph": [{"@type": "Dentist", **pola}]}) + "</script>"


class Profile(unittest.TestCase):
    def test_zatwierdzone_adresy(self):
        self.assertEqual(profile.SAME_AS, ["https://www.facebook.com/drkasiadent", "https://www.instagram.com/drkasiadent/",
                                            "https://maps.app.goo.gl/Csd8QziQhVbjAZY76"])

    def test_wstaw_pl_i_en(self):
        for rel, etykieta, dopisek in (("uslugi/protetyka.html", "Profile gabinetu", "Wizytówka Google (otwiera się w&nbsp;nowej karcie)"), ("en/404.html", "Our profiles", "Google Business Profile (opens in a new tab)")):
            t = profile.wstaw(rel, STRONA)
            self.assertEqual(profile.sprawdz(rel, t), [])
            self.assertIn(f'aria-label="{etykieta}', t)
            self.assertEqual(t.count(dopisek), 1)
            self.assertEqual(t.count("<li>"), 3)
            self.assertLess(t.index("Opis."), t.index("f-profile"))
            self.assertLess(t.index("f-profile"), t.index("<p>Kontakt</p>"))

    def test_konce_wierszy_i_reszta_strony_bez_zmian(self):
        we = STRONA.replace("\n", "\r\n")
        wy = profile.wstaw("index.html", we)
        self.assertNotIn("\n", wy.replace("\r\n", ""))
        self.assertEqual(wy.replace("\r\n" + profile.blok("pl", "\r\n"), ""), we)

    def test_brak_kolumny_albo_podwojne_wstawienie_to_blad(self):
        for t in ("<footer></footer>", STRONA * 2, profile.wstaw("index.html", STRONA)):
            with self.assertRaises(ValueError):
                profile.wstaw("index.html", t)

    def test_sprawdz_wykrywa_bledy(self):
        t = profile.wstaw("index.html", STRONA)
        self.assertEqual(profile.sprawdz("index.html", t + ld(sameAs=profile.SAME_AS)), [])
        for zly in (STRONA, t.replace("drkasiadent/", "inny/"), t + ld(), t + ld(sameAs=profile.SAME_AS[:1]),
                    t + '<script src="https://connect.facebook.net/pl_PL/fbevents.js"></script>',
                    t + '<iframe src="https://www.facebook.com/plugins/page.php"></iframe>'):
            self.assertEqual(len(profile.sprawdz("index.html", zly)), 1, zly[-80:])


if __name__ == "__main__":
    unittest.main()
