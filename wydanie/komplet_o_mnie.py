# -*- coding: utf-8 -*-
"""Strażnik kompletności stron O mnie (D-351): wydanie bez pełnych stron O mnie PL i EN nie może powstać ani zostać opublikowane.

  python wydanie/komplet_o_mnie.py <public_html>      (kod 2 = nie publikować)

Odpowiednik dla skryptów wdrożeniowych: pre/komplet.sh (bledy_o_mnie). Zmiany wprowadzać w obu.
"""
import re
import sys
from pathlib import Path

STRONY = {"o-mnie.html": "https://www.kasiadent.pl/o-mnie", "en/about.html": "https://www.kasiadent.pl/en/about"}
ZASOBY = re.compile(r'(o-mnie-zdjecia/[^" ,?#]+|assets/(?:css/o-mnie\.css|js/galeria\.js))')


class Blad(Exception):
    pass


def sprawdz(katalog):
    """Lista błędów; pusta = obie strony pełne, indeksowane, z fotografiami i w mapie witryny."""
    k, bledy = Path(katalog), []
    mapa = (k / "sitemap.xml").read_text(encoding="utf-8") if (k / "sitemap.xml").is_file() else ""
    for r, adres in STRONY.items():
        if r.startswith("en/") and not (k / "en").is_dir():
            continue
        if not (k / r).is_file():
            bledy.append(f"brak {r}")
            continue
        t = (k / r).read_text(encoding="utf-8")
        if '<meta name="robots" content="noindex' in t:
            bledy.append(f"{r} z noindex")
        if 'rel="canonical"' not in t:
            bledy.append(f"{r} bez canonical")
        if "Dostatni" not in t:
            bledy.append(f"{r} bez biogramu (nazwisko)")
        zasoby = set(ZASOBY.findall(t))
        if not any(z.startswith("o-mnie-zdjecia/") for z in zasoby):
            bledy.append(f"{r} bez fotografii")
        for z in ("assets/css/o-mnie.css", "assets/js/galeria.js"):
            if z not in zasoby:
                bledy.append(f"{r} bez {z}")
        bledy += [f"{r}: brak {z}" for z in sorted(zasoby) if not (k / z).is_file()]
        if f"<loc>{adres}</loc>" not in mapa:
            bledy.append(f"sitemap.xml bez {adres}")
    return bledy


def wymagaj(katalog):
    bledy = sprawdz(katalog)
    if bledy:
        raise Blad("BLOKADA – niepełne strony O mnie (D-351): " + "; ".join(bledy))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        wymagaj(sys.argv[1])
    except Blad as e:
        print(e)
        return 2
    print("OK: pełne strony O mnie")
    return 0


if __name__ == "__main__":
    sys.exit(main())
