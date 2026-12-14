# -*- coding: utf-8 -*-
"""Tryb wydania „Wykluczenie nazwiska” – odwracalny, bez daty wygaśnięcia. Zapisuje NOWY katalog; wejścia nie zmienia i niczego nie usuwa.

  buduj   <wydanie-po-optymalizuj.py> <nowy-katalog>   wydanie z tymczasowymi stronami O mnie PL i EN
  sprawdz <katalog> --tryb wykluczenie|pelny           kontrola gotowego wydania (także wariantu /pre/)
  blokada <katalog>                                    kontrola według obowiązującego trybu (tryb-wydania.txt); kod 2 = nie publikować

Wynik `buduj`: public_html/ (do publikacji), manifest.sha256, raport.json (pole „tryb”) oraz poza-wydaniem/ – pełne strony O mnie, fotografie
i pliki używane tylko przez te strony, bajtowo niezmienione. Włączenie i wyłączenie trybu wymaga wyraźnego polecenia właściciela;
powrót = użycie pełnego wydania (tryb „pelny”). Blokada (D-303): wymagaj_trybu() w przedprodukcja.py i pre/tryb.sh. Opis: docs/WYKLUCZENIE_NAZWISKA.md. Przed przedprodukcja.py, po optymalizuj.py.
Strony polityki prywatności NIE są zmieniane: tożsamość administratora to ujawnienie wymagane prawem (decyzja właściciela).
"""
import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

NAZWISKO = re.compile(r"dostatni|katarzyn", re.I)               # rdzenie: wszystkie odmiany, także w nazwach plików i metadanych
POLITYKI = ("polityka-prywatnosci.html", "en/privacy-policy.html")  # jedyne dozwolone miejsca (ujawnienie prawne)
ZDJECIA = "o-mnie-zdjecia/"
ADRESY = ("https://www.kasiadent.pl/o-mnie", "https://www.kasiadent.pl/en/about")
ARKUSZE_PELNE = ("podstrony", "usluga", "uslugi-zbiorcza", "o-mnie")
# TEKSTY ZATWIERDZONE (D-303, WN-1) – zmiana wyłącznie za zgodą właściciela
STRONY = {
    "o-mnie.html": dict(
        tytul="Strona w przygotowaniu | dr KASIA DENT",
        opis="Ta podstrona gabinetu dr KASIA DENT w Redzie jest w przygotowaniu.",
        nad="O&nbsp;mnie", h1="Strona w&nbsp;przygotowaniu",
        tekst="Pracujemy nad treścią tej podstrony. Zapraszamy do zapoznania się z&nbsp;naszymi usługami.",
        przycisk="Wróć na stronę główną", dom="./"),
    "en/about.html": dict(
        tytul="Page in preparation | dr KASIA DENT",
        opis="This page of the dr KASIA DENT dental practice in Reda is being prepared.",
        nad="About me", h1="Page in preparation",
        tekst="We are working on the content of this page. Please feel free to explore our services.",
        przycisk="Return to the home page", dom=None),
}


PLIK_TRYBU = Path(__file__).with_name("tryb-wydania.txt")
REJESTR = Path(__file__).resolve().parent.parent / "docs" / "DECISIONS.md"


class Blad(Exception):
    pass


def wpis_zatwierdzony(wiersze, numer, tytul):
    """Dokładnie jeden wpis o tym numerze, z tym tytułem i „Status: Zatwierdzona” (jak w pre/tryb.sh)."""
    ile, wewnatrz, statusy = 0, False, []
    for w in wiersze:
        if w.startswith("##"):
            wewnatrz = False
        if w.startswith(f"### {numer} "):
            ile, wewnatrz = ile + 1, w == f"### {numer} – {tytul}"
        elif wewnatrz and w.startswith("- **Status:**"):
            statusy.append(w)
    return ile == 1 and statusy == ["- **Status:** Zatwierdzona"]


def tryb_aktywny(plik=PLIK_TRYBU, rejestr=REJESTR):
    """„pelny” tylko przy wierszu „pelny D-NNN” i wpisie D-NNN w rejestrze; każda wątpliwość = „wykluczenie” (jak pre/tryb.sh)."""
    try:
        wiersze = [w for w in Path(plik).read_text(encoding="utf-8").splitlines() if w.strip() and not w.lstrip().startswith("#")]
        m = re.fullmatch(r"pelny (D-[0-9]+)", wiersze[0]) if len(wiersze) == 1 else None
        if m and wpis_zatwierdzony(Path(rejestr).read_text(encoding="utf-8").splitlines(), m.group(1), "Zakończenie trybu „Wykluczenie nazwiska”"):
            return "pelny"
    except (OSError, UnicodeDecodeError):
        pass
    return "wykluczenie"


def wymagaj_trybu(katalog):
    tryb = tryb_aktywny()
    bledy = sprawdz(katalog, tryb)
    if bledy:
        raise Blad(f"BLOKADA – obowiązuje tryb „{tryb}” (wydanie/tryb-wydania.txt): " + "; ".join(bledy))
    return tryb


def pliki(d):
    wynik = []
    for p in sorted(Path(d).rglob("*")):
        if p.is_symlink():
            raise Blad(f"dowiązanie symboliczne: {p}")
        if p.is_file():
            wynik.append(p.relative_to(d).as_posix())
    return wynik


def suma(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def podmien(t, wzor, na, ile, co):
    t, n = re.subn(wzor, lambda m: na, t, flags=re.S)
    if n != ile:
        raise Blad(f"{co}: oczekiwano {ile}, znaleziono {n}")
    return t


def strona_tymczasowa(t, rel):
    """Z pełnej strony O mnie: nagłówek, menu (także przełącznik języka) i stopka bez zmian; nowe <main> w układzie strony 404."""
    s = STRONY[rel]
    g = "../" if rel.startswith("en/") else ""
    t = podmien(t, r"<title>.*?</title>", f"<title>{s['tytul']}</title>", 1, "title")
    t = podmien(t, r'<meta name="description" content="[^"]*">', f'<meta name="robots" content="noindex, follow">\n<meta name="description" content="{s["opis"]}">', 1, "description")
    t = podmien(t, r'<link rel="canonical"[^>]*>\n', "", 1, "canonical")
    t = podmien(t, r'<link rel="alternate" hreflang[^>]*>\n', "", 2, "hreflang")
    t, n = re.subn(r'<meta property="og:[^>]*>\n', "", t)
    if not n:
        raise Blad("og: brak")
    t = podmien(t, r'<script type="application/ld\+json">.*?</script>\n?', "", 1, "JSON-LD")
    for a in ARKUSZE_PELNE:
        t = podmien(t, rf'<link rel="stylesheet" href="{re.escape(g)}assets/css/{a}\.css">\n',
                    f'<link rel="stylesheet" href="{g}assets/css/blad-404.css">\n' if a == "podstrony" else "", 1, a + ".css")
    for j in ("podstrony", "galeria"):
        t = podmien(t, rf'<script src="{re.escape(g)}assets/js/{j}\.js"[^>]*></script>\n', "", 1, j + ".js")
    dom = s["dom"] or re.search(r'<a class="brand" href="([^"]+)"', t).group(1)
    glowna = (f'<main id="tresc" tabindex="-1">\n    <section class="blad-404" aria-labelledby="przygotowanie-tytul">\n'
              f'      <p class="blad-404-kod">{s["nad"]}</p>\n      <span class="blad-404-kreska" aria-hidden="true"></span>\n'
              f'      <h1 id="przygotowanie-tytul">{s["h1"]}</h1>\n      <p class="blad-404-tekst">{s["tekst"]}</p>\n'
              f'      <p><a class="btn btn-primary btn-lg" href="{dom}">{s["przycisk"]}</a></p>\n    </section>\n  </main>')
    return podmien(t, r'<main id="tresc" tabindex="-1">.*?</main>', glowna, 1, "main")


def sprawdz(katalog, tryb):
    """Lista błędów; pusta = wydanie zgodne z trybem. Działa na public_html wydania i na katalogu pre wariantu /pre/."""
    k, bledy = Path(katalog), []
    lista = pliki(k)
    z_nazwiskiem = {r for r in lista if NAZWISKO.search(r) or NAZWISKO.search((k / r).read_bytes().decode("utf-8", "ignore"))}
    for r in (*STRONY, *POLITYKI, "sitemap.xml"):
        if r not in lista:
            return [f"brak pliku {r}"]
    mapa = (k / "sitemap.xml").read_text(encoding="utf-8")
    for r in POLITYKI:
        if r not in z_nazwiskiem:
            bledy.append(f"{r}: brak tożsamości administratora")
    zdjecia = [r for r in lista if r.startswith(ZDJECIA)]
    for r, adres in zip(STRONY, ADRESY):
        t = (k / r).read_text(encoding="utf-8")
        w_mapie = f"<loc>{adres}</loc>" in mapa
        if tryb == "wykluczenie":
            if '<meta name="robots" content="noindex, follow">' not in t or re.search(r'rel="canonical"|property="og:|ld\+json|rel="alternate"|o-mnie-zdjecia|o-mnie\.css', t):
                bledy.append(f"{r}: to nie jest strona tymczasowa z noindex")
            if w_mapie:
                bledy.append(f"sitemap.xml zawiera {adres}")
        elif "noindex" in t or 'rel="canonical"' not in t or r not in z_nazwiskiem or not w_mapie:
            bledy.append(f"{r}: to nie jest pełna, indeksowana strona")
    if tryb == "wykluczenie":
        bledy += [f"nazwisko lub imię w pliku {r}" for r in sorted(z_nazwiskiem - set(POLITYKI))]
        if zdjecia:
            bledy.append(f"fotografie O mnie w wydaniu: {len(zdjecia)}")
    elif not zdjecia:
        bledy.append("brak fotografii O mnie")
    # odnośniki i zasoby lokalne
    istnieje = set(lista)
    for r in [x for x in lista if x.endswith(".html")]:
        for u in re.findall(r'(?:href|src)="([^"#?]+)', (k / r).read_text(encoding="utf-8")):
            if re.match(r"[a-z]+:|//", u) or u.startswith("/"):
                continue
            c = (k / r).parent.joinpath(u).resolve()
            try:
                c = c.relative_to(k.resolve()).as_posix()
            except ValueError:
                bledy.append(f"{r}: odnośnik poza wydanie {u}")
                continue
            if not ({c, c + ".html", (c + "/index.html").replace("./", "")} & istnieje):
                bledy.append(f"{r}: brak celu {u}")
    return bledy


def buduj(wejscie, wynik):
    we, wy = Path(wejscie), Path(wynik)
    if wy.exists():
        raise Blad(f"katalog wyniku już istnieje: {wy}")
    zrodlo = we / "public_html"
    manifest = dict(reversed(w.split("  ", 1)) for w in (we / "manifest.sha256").read_text(encoding="utf-8").splitlines())
    if {r: suma(zrodlo / r) for r in pliki(zrodlo)} != manifest:
        raise Blad("wejście niezgodne z manifestem")
    if sprawdz(zrodlo, "pelny"):
        raise Blad("wejście nie jest pełnym wydaniem: " + "; ".join(sprawdz(zrodlo, "pelny")))
    inne = "\n".join((zrodlo / r).read_text(encoding="utf-8") for r in manifest if r.endswith((".html", ".css", ".js")) and r not in STRONY)
    tylko_o_mnie = [r for r in manifest if r.startswith(ZDJECIA) or (r in ("assets/css/o-mnie.css", "assets/js/galeria.js") and Path(r).name not in inne)]

    pub, poza = wy / "public_html", wy / "poza-wydaniem"
    shutil.copytree(zrodlo, pub, ignore=lambda d, n: [x for x in n if Path(d, x).relative_to(zrodlo).as_posix() in tylko_o_mnie or Path(d, x).relative_to(zrodlo).as_posix() + "/" == ZDJECIA])
    for r in [*STRONY, *tylko_o_mnie]:
        (poza / r).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(zrodlo / r, poza / r)
        if suma(poza / r) != manifest[r]:
            raise Blad(f"kopia niezgodna: {r}")
    for r in STRONY:
        (pub / r).write_bytes(strona_tymczasowa((zrodlo / r).read_bytes().decode("utf-8"), r).encode("utf-8"))
    mapa = (zrodlo / "sitemap.xml").read_bytes().decode("utf-8")
    for a in ADRESY:
        mapa = podmien(mapa, rf"[ \t]*<url><loc>{re.escape(a)}</loc></url>\r?\n", "", 1, "sitemap " + a)
    (pub / "sitemap.xml").write_bytes(mapa.encode("utf-8"))

    bledy = sprawdz(pub, "wykluczenie")
    po = {r: suma(pub / r) for r in pliki(pub)}
    zmienione = sorted(r for r in po if po[r] != manifest.get(r))
    if zmienione != sorted([*STRONY, "sitemap.xml"]):
        bledy.append(f"nieoczekiwany zakres zmian: {zmienione}")
    if {r: suma(zrodlo / r) for r in pliki(zrodlo)} != manifest:
        bledy.append("wejście zostało zmienione")
    if bledy:
        raise Blad("\n".join(bledy))
    (wy / "manifest.sha256").write_bytes("".join(f"{po[r]}  {r}\n" for r in sorted(po)).encode("utf-8"))
    raport = dict(tryb="Wykluczenie nazwiska", wejscie=str(we.resolve()), manifest_wejscia=suma(we / "manifest.sha256"), plikow=len(po),
                  zmienione=zmienione, poza_wydaniem=sorted([*STRONY, *tylko_o_mnie]),
                  powrot="użyć pełnego wydania z pola wejscie (tryb pelny) – wyłącznie na wyraźne polecenie właściciela")
    (wy / "raport.json").write_bytes(json.dumps(raport, ensure_ascii=False, indent=2).encode("utf-8"))
    return raport


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    a = argparse.ArgumentParser(description="Tryb wydania „Wykluczenie nazwiska”")
    p = a.add_subparsers(dest="polecenie", required=True)
    b = p.add_parser("buduj")
    b.add_argument("wejscie")
    b.add_argument("wynik")
    c = p.add_parser("sprawdz")
    c.add_argument("katalog")
    c.add_argument("--tryb", choices=("wykluczenie", "pelny"), required=True)
    f = p.add_parser("blokada")
    f.add_argument("katalog")
    o = a.parse_args()
    try:
        if o.polecenie == "buduj":
            r = buduj(o.wejscie, o.wynik)
            print(f"OK: {r['plikow']} plików, zmienione: {', '.join(r['zmienione'])}; poza wydaniem: {len(r['poza_wydaniem'])}")
            return 0
        if o.polecenie == "blokada":
            print(f"OK: wolno publikować w trybie „{wymagaj_trybu(o.katalog)}”")
            return 0
        bledy = sprawdz(o.katalog, o.tryb)
    except Blad as e:
        bledy = [str(e)]
    for b in bledy:
        print("BŁĄD:", b)
    if not bledy:
        print(f"OK: wydanie zgodne z trybem „{o.tryb}”")
    return 2 if bledy else 0


if __name__ == "__main__":
    sys.exit(main())
