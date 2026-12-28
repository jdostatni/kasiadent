"""Statyczna kontrola gotowego wydania PL + EN przed wdrożeniem: komplet stron, metadane, canonical, hreflang, przełącznik języka,
dane strukturalne, profile społecznościowe, sitemap, noindex i brak plików roboczych oraz danych poufnych. Niczego nie zmienia.

Użycie:  python wydanie/kontrola_wydania.py <public_html>      (kod 2 = błędy)
"""
import json
import posixpath
import re
import sys
from pathlib import Path

import mapa
import profile_spolecznosciowe as profile
import komplet_o_mnie as kom

HOST = "https://www.kasiadent.pl"
STRON_W_JEZYKU = 19
ROZSZERZENIA = {".css", ".html", ".jpg", ".js", ".php", ".svg", ".txt", ".webp", ".woff2", ".xml", ""}
PHP = {"kontakt-wyslij.php", "kontakt-znacznik.php"}
POUFNE = re.compile(r"BEGIN [A-Z ]*PRIVATE KEY|htpasswd|host126812|/home/[a-z]|[A-Z]:\\\\|localhost|127\.0\.0\.1|DO ZATWIERDZENIA|\bTODO\b|\bFIXME\b|lorem ipsum", re.I)


def adres(rel):
    """Adres kanoniczny pliku HTML."""
    u = rel[:-5]
    if u == "index" or u.endswith("/index"):
        u = u[:-5]
    return HOST + "/" + u.rstrip("/") + ("/" if u.rstrip("/") == "en" else "")


def jeden(wzor, t):
    m = re.findall(wzor, t, re.S)
    return m[0] if len(m) == 1 else None


def lista_plikow(k):
    wynik = []
    for p in sorted(k.rglob("*")):
        if p.is_symlink():
            raise ValueError(f"dowiązanie symboliczne: {p}")
        if p.is_file():
            wynik.append(p.relative_to(k).as_posix())
    return wynik


def odnosniki(k, pliki):
    """Każdy lokalny odnośnik i zasób ma cel w wydaniu."""
    bledy, istnieje = [], set(pliki)
    for r in [x for x in pliki if x.endswith(".html")]:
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


def lekarz(k):
    """D-351: nazwisko lekarza i nazwa praktyki w Kontakcie; węzeł Person na stronach O mnie, głównych i Kontakcie."""
    bledy = []
    for r in ("kontakt.html", "en/contact.html"):
        t = (k / r).read_text(encoding="utf-8")
        for f in ("Katarzyna Dostatnia", "Individual Dental Practice" if r.startswith("en/") else "Indywidualna Praktyka Dentystyczna"):
            if f not in re.sub(r"<script.*?</script>|&nbsp;", " ", t, flags=re.S):
                bledy.append(f"{r}: brak „{f}”")
    for r in ("index.html", "en/index.html", "kontakt.html", "en/contact.html", "o-mnie.html", "en/about.html"):
        if '"@type":"Person","@id":"https://www.kasiadent.pl/#lekarz"' not in (k / r).read_text(encoding="utf-8"):
            bledy.append(f"{r}: brak danych strukturalnych lekarza")
    return bledy


def kontrola(katalog):
    k = Path(katalog)
    pliki = lista_plikow(k)
    bledy = kom.sprawdz(k) + odnosniki(k, pliki)
    for r in pliki:
        nazwa = Path(r).name
        if Path(r).suffix.lower() not in ROZSZERZENIA and nazwa != ".htaccess":
            bledy.append(f"{r}: niedozwolony typ pliku")
        if nazwa.startswith(".") and nazwa != ".htaccess":
            bledy.append(f"{r}: plik ukryty")
        if r.endswith(".php") and r not in PHP:
            bledy.append(f"{r}: nieoczekiwany plik PHP")
        if Path(r).suffix.lower() in (".css", ".html", ".js", ".php", ".svg", ".txt", ".xml", ""):
            m = POUFNE.search((k / r).read_text(encoding="utf-8", errors="replace"))
            if m:
                bledy.append(f"{r}: fragment roboczy lub poufny „{m.group(0)[:20]}”")
    strony = [r for r in pliki if r.endswith(".html")]
    for jez, lista in (("pl", [r for r in strony if not r.startswith("en/")]), ("en", [r for r in strony if r.startswith("en/")])):
        if len(lista) != STRON_W_JEZYKU:
            bledy.append(f"{jez}: {len(lista)} stron zamiast {STRON_W_JEZYKU}")
    dane, opisy = {}, {}
    for r in strony:
        t = (k / r).read_text(encoding="utf-8")
        jez = "en" if r.startswith("en/") else "pl"
        d = dane[r] = dict(
            noindex=bool(re.search(r'<meta name="robots" content="noindex', t)),
            canonical=jeden(r'<link rel="canonical" href="([^"]*)">', t),
            hreflang=dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', t)),
            przelacznik=set(re.findall(r'<a[^>]+href="([^"]*)"[^>]*(?:hreflang|lang)="(?:pl|en)"', t)))
        if jeden(r'<html lang="([^"]+)"', t) != jez:
            bledy.append(f"{r}: atrybut lang")
        tytul, opis = jeden(r"<title>(.*?)</title>", t), jeden(r'<meta name="description" content="([^"]*)">', t)
        if not tytul or (not opis and not r.endswith("404.html")):
            bledy.append(f"{r}: brak title lub opisu")
        elif opis:
            opisy.setdefault((tytul, opis), []).append(r)
        if len(re.findall(r"<h1[ >]", t)) != 1:
            bledy.append(f"{r}: liczba h1")
        tresc = re.search(r"<main[^>]*>(.*?)</main>", t, re.S)
        if not tresc or len(re.sub(r"<[^>]+>|\s+", " ", tresc.group(1)).split()) < 8:
            bledy.append(f"{r}: pusta treść")
        for blok in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
            try:
                json.loads(blok)
            except ValueError:
                bledy.append(f"{r}: niepoprawne dane strukturalne")
        bledy += profile.sprawdz(r, t)
    bledy += [f"zduplikowany title i opis: {', '.join(v)}" for v in opisy.values() if len(v) > 1]
    po_adresie = {d["canonical"]: r for r, d in dane.items() if d["canonical"]}
    for r, d in dane.items():
        if d["noindex"]:
            if d["canonical"] or d["hreflang"]:
                bledy.append(f"{r}: noindex z canonical lub hreflang")
            if not (r.endswith(("404.html", "polityka-prywatnosci.html", "privacy-policy.html"))):
                bledy.append(f"{r}: nieoczekiwane noindex")
            continue
        jez = "en" if r.startswith("en/") else "pl"
        inny = "pl" if jez == "en" else "en"
        if d["canonical"] != adres(r):
            bledy.append(f"{r}: canonical {d['canonical']} zamiast {adres(r)}")
        h = d["hreflang"]
        para = po_adresie.get(h.get(inny))
        if set(h) != {"pl", "en"} or h.get(jez) != d["canonical"] or not para or dane[para]["hreflang"] != h:
            bledy.append(f"{r}: hreflang bez wzajemności")
    for r in [x for x in strony if not x.endswith("404.html")]:
        t = (k / r).read_text(encoding="utf-8")
        blok = re.search(r'class="lang"[^>]*>(.*?)</(?:div|p|nav|ul)>', t, re.S)
        cele = re.findall(r'<a[^>]+href="([^"#?]*)"', blok.group(1)) if blok else []
        if not cele:
            bledy.append(f"{r}: brak przełącznika języka")
            continue
        for u in cele:
            c = posixpath.normpath(u if u.startswith("/") else posixpath.join(posixpath.dirname(r), u)).lstrip("/")
            c = "" if c == "." else c
            znalezione = [x for x in (c, c + ".html", posixpath.join(c, "index.html")) if x in dane]
            if not znalezione or znalezione[0].startswith("en/") == r.startswith("en/"):
                bledy.append(f"{r}: przełącznik języka prowadzi do {u}")
    bledy += mapa_google(k, strony)
    bledy += lekarz(k)
    loc = re.findall(r"<loc>([^<]+)</loc>", (k / "sitemap.xml").read_text(encoding="utf-8"))
    if sorted(loc) != sorted(po_adresie):
        bledy.append(f"sitemap różni się od canonical: {sorted(set(loc) ^ set(po_adresie))}")
    return bledy, dict(pliki=len(pliki), strony=len(strony), sitemap=len(loc), indeksowane=len(po_adresie))


def mapa_google(k, strony):
    """D-304, D-350: ramka z wizytówką gabinetu i trasa wyłącznie na Kontakcie PL i EN; CSP z frame-src tylko dla tych stron."""
    bledy = []
    for r in strony:
        t = (k / r).read_text(encoding="utf-8")
        if "B5bpqWvXZUWoikfg8" in t or "54.595130" in t:
            bledy.append(f"{r}: dawny odnośnik lokalizacji (D-350)")
        if '"hasMap":' in t and f'"hasMap":"{mapa.WIZYTOWKA}"' not in t:
            bledy.append(f"{r}: hasMap inny niż wizytówka")
        ramki = re.findall(r'<iframe\b[^>]*\bsrc="([^"]*)"', t)
        if r not in mapa.STRONY:
            if ramki:
                bledy.append(f"{r}: nieoczekiwana ramka")
            continue
        jezyk = mapa.STRONY[r][0]
        if [x.replace("&amp;", "&") for x in ramki] != [mapa.adres_ramki(jezyk)] or 'loading="lazy"' not in t:
            bledy.append(f"{r}: brak lub błędna ramka mapy")
        if re.findall(r'class="[^"]*\bkdj-trasa\b[^"]*" href="([^"]*)"', t) != [mapa.TRASA.replace("&", "&amp;")]:
            bledy.append(f"{r}: błędny przycisk trasy")
    h = (k / ".htaccess").read_text(encoding="utf-8")
    if h.count("frame-src https://www.google.com") != 1 or h.count("frame-src 'none'") != 1 or r'<FilesMatch "^(kontakt|contact)\.html$">' not in h:
        bledy.append(".htaccess: CSP mapy")
    return bledy


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    bledy, liczby = kontrola(sys.argv[1])
    for b in bledy:
        print("BŁĄD:", b)
    print(f"{'OK' if not bledy else 'NIEZALICZONE'}: {liczby}")
    return 2 if bledy else 0

if __name__ == "__main__":
    sys.exit(main())
