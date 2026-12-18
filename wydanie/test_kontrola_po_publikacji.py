"""Testy prod/kontrola-po-publikacji.py na udawanym serwerze – bez sieci."""
import importlib.util
import pathlib
import unittest

SPEC = importlib.util.spec_from_file_location("kp", pathlib.Path(__file__).resolve().parent / "prod" / "kontrola-po-publikacji.py")
kp = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(kp)
B = kp.BAZA


def serwer(zmiany=None):
    strona = lambda a: (200, {}, '<link rel="canonical" href="%s"><link rel="alternate" hreflang="pl" href="%s/">' % (a, B))
    d = {
        "/sitemap.xml": (200, {}, "<loc>%s/</loc><loc>%s/cennik</loc>" % (B, B)),
        "/": strona(B + "/"), "/cennik": strona(B + "/cennik"),
        "/robots.txt": (200, {}, "User-agent: *\nAllow: /\nUser-agent: GPTBot\nDisallow: /\nSitemap: %s/sitemap.xml\n" % B),
        "GET /kontakt-wyslij.php": (405, {}, ""), "POST /kontakt-wyslij.php": (403, {}, ""),
    }
    d.update(zmiany or {})
    return lambda s, m="GET", n=None, b=None: d.get("%s %s" % (m, s), d.get(s, (404, {}, "")))


def bledy(zmiany=None):
    return [o for ok, o in kp.sprawdz(serwer(zmiany)) if not ok]


class KontrolaPoPublikacji(unittest.TestCase):
    def test_poprawna_witryna(self):
        self.assertEqual(bledy(), [])

    def test_noindex_i_zly_canonical(self):
        r = bledy({"/cennik": (200, {}, '<meta name="robots" content="noindex"><link rel="canonical" href="x">')})
        self.assertEqual(len(r), 1)
        self.assertIn("noindex", r[0])
        self.assertIn("canonical", r[0])

    def test_dostepny_plik_prywatny_i_formularz(self):
        r = bledy({"/dane/limity.sqlite": (200, {}, ""), "POST /kontakt-wyslij.php": (200, {}, "")})
        self.assertEqual(len(r), 2)

    def test_przekierowanie_prywatnej_sciezki_liczy_cel(self):
        skok = (301, {"location": B + "/wydania"}, "")
        self.assertEqual(bledy({"/wydania/": skok}), [])
        self.assertEqual(len(bledy({"/wydania/": skok, "/wydania": (200, {}, "")})), 1)

    def test_strona_zastepcza(self):
        self.assertTrue(bledy({"/sitemap.xml": (404, {}, "")}))


if __name__ == "__main__":
    unittest.main()
