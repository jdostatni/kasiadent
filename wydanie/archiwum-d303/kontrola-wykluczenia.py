"""Kontrola /pre/ po wdrożeniu wydania z „Wykluczeniem nazwiska” (D-303): strony tymczasowe, sitemap, wycofane adresy, nazwisko.
Uzupełnia kontrola-pre.py i kontrola-bez-hasla.py. Tylko odczyt (GET).

Użycie:  python kontrola-wykluczenia.py <wariant-/pre/> <pełne-wydanie> [--adres https://host126812.xce.pl/pre/]
<pełne-wydanie> to katalog z manifest.sha256 pełnej witryny – z niego wynikają adresy, które mają zniknąć.
Hasło: zmienna KD_PRE_HASLO albo pytanie w terminalu; nigdy nie jest wypisywane.
"""
import argparse
import getpass
import gzip
import importlib.util
import os
import re
import sys
import urllib.parse
from pathlib import Path

TU = Path(__file__).resolve().parent
sys.path.insert(0, str(TU.parent))
import wykluczenie_nazwiska as wn   # noqa: E402

spec = importlib.util.spec_from_file_location("kontrola_pre", TU / "kontrola-pre.py")
kp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kp)


def manifest(katalog):
    return [l.split("  ", 1)[1] for l in Path(katalog, "manifest.sha256").read_text(encoding="utf-8").splitlines()]


def adres(rel):
    if not rel.endswith(".html"):
        return rel
    return "" if rel == "index.html" else "en/" if rel == "en/index.html" else rel[:-5]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser()
    a.add_argument("wariant")
    a.add_argument("pelne")
    a.add_argument("--adres", default="https://host126812.xce.pl/pre/")
    a.add_argument("--login", default="kasiadent")
    x = a.parse_args()
    K = kp.Klient(x.adres, x.login, os.environ.get("KD_PRE_HASLO") or getpass.getpass("Hasło do /pre/: "))
    P = K.sciezka
    katalog = Path(x.wariant, P.strip("/"))
    nowe, pelne = manifest(x.wariant), manifest(x.pelne)
    wycofane = sorted(set(pelne) - set(nowe))
    bledy, licznik = [], 0

    def ok(nazwa, warunek, szczegoly=""):
        print(("  ok   " if warunek else "  BŁĄD ") + nazwa + ("" if warunek else " → " + str(szczegoly)[:300]))
        if not warunek:
            bledy.append(nazwa)

    def pobierz(sciezka, auth=True):
        nonlocal licznik
        licznik += 1
        kod, h, t = K.zadanie("GET", urllib.parse.quote(P + sciezka, safe="/?="), {"Accept-Encoding": "gzip"}, auth=auth)
        return kod, h, gzip.decompress(t) if h.get("content-encoding") == "gzip" else t

    kod = pobierz("", auth=False)[0]
    ok("bez hasła 401", kod == 401, kod)
    ok(f"z hasłem 200 (lista wycofanych plików: {len(wycofane)})", pobierz("")[0] == 200 and wycofane)
    if bledy:
        return 1
    for rel in wn.STRONY:
        kod, h, t = pobierz(adres(rel))
        s = t.decode("utf-8", "replace")
        ok(f"{P}{adres(rel)}: strona tymczasowa", kod == 200 and t == (katalog / rel).read_bytes(), kod)
        ok(f"{P}{adres(rel)}: noindex (meta i nagłówek), bez canonical, hreflang, OG i JSON-LD",
           '<meta name="robots" content="noindex, follow">' in s and "noindex" in h.get("x-robots-tag", "")
           and not re.search(r'rel="canonical"|hreflang="(pl|en)" href=|property="og:|ld\+json', s) and "o-mnie-zdjecia" not in s)
    kod, _, t = pobierz("sitemap.xml")
    mapa = re.findall(r"<loc>([^<]+)</loc>", t.decode("utf-8", "replace"))
    ok("sitemap: 32 adresy, bez /o-mnie i /en/about", kod == 200 and len(mapa) == 32 and not set(mapa) & set(wn.ADRESY), f"{kod} {len(mapa)}")

    zle = []
    for rel in wycofane:
        for s in (rel, rel + "?v=1"):
            kod = pobierz(s)[0]
            if kod != 404:
                zle.append(f"{s} {kod}")
    ok(f"wycofane pliki → 404 ({len(wycofane)})", not zle, f"{len(zle)}: " + " | ".join(zle[:5]))
    zle = [s for s in wycofane + [adres(r) for r in wn.STRONY] if pobierz(s, auth=False)[0] not in (301, 401)]
    ok("wycofane adresy i strony tymczasowe bez hasła: 401", not zle, " | ".join(zle[:5]))

    nazwisko, brak_adm = [], []
    for rel in nowe:
        if rel.endswith((".php", ".htaccess")):
            continue
        sc = adres(rel)
        if rel.endswith("404.html"):
            sc = rel[:-8] + "nie-ma-takiej-strony"
        _, _, t = pobierz(sc)
        jest = bool(wn.NAZWISKO.search(t.decode("utf-8", "ignore")))
        if rel in wn.POLITYKI and not jest:
            brak_adm.append(rel)
        elif rel not in wn.POLITYKI and jest:
            nazwisko.append(sc)
    ok("imię i nazwisko tylko w politykach prywatności", not nazwisko, " | ".join(nazwisko[:5]))
    ok("polityki zawierają tożsamość administratora", not brak_adm, brak_adm)
    print(f"zapytań: {licznik}; WYNIK: {'OK' if not bledy else f'{len(bledy)} błędów'}")
    return 1 if bledy else 0


if __name__ == "__main__":
    sys.exit(main())
