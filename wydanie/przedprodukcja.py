"""Wariant przedprodukcyjny /pre/ z wyniku optymalizacji (optymalizuj.py). Zapisuje NOWY katalog; wejścia nie zmienia.

Użycie:  <narzedzia>/venv-pillow/Scripts/python.exe wydanie/przedprodukcja.py <wynik-optymalizacji>/public_html <nowy-katalog>
         [--prefiks /pre/] [--htpasswd /home/…/.htpasswd-kasiadent-pre] [--korzen /home/…/kasiadent-pre]

Różnice względem produkcji (docs/archiwum/PLAN_PREPRODUKCJA_HOSTIDO.md, pkt 4): podkatalog /pre/, Basic Auth, X-Robots-Tag noindex,
przekierowanie tylko na HTTPS (bez hosta www), ścieżki od katalogu głównego z prefiksem, SetEnv KD_KORZEN dla PHP.
Strony, zasoby, nagłówki bezpieczeństwa, kompresja i cache bez zmian. Bez HSTS.
Wejście niezgodne z obowiązującym trybem (tryb-wydania.txt, D-303) przerywa – wariant z pełnymi stronami O mnie nie powstaje.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import sys

import wykluczenie_nazwiska

PREFIKS = "/pre/"
HTPASSWD = "/home/host126812/.htpasswd-kasiadent-pre"
KORZEN = "/home/host126812/domains/host126812.xce.pl/kasiadent-pre"   # w open_basedir PHP (katalog domeny), poza public_html

PRZEKIEROWANIE_PROD = ("RewriteCond %{HTTPS} !=on [OR]\n"
                       "RewriteCond %{HTTP_HOST} !^www\\.kasiadent\\.pl$ [NC]\n"
                       "RewriteRule ^ https://www.kasiadent.pl%{REQUEST_URI} [R=301,L,NE]\n")
PRZEKIEROWANIE_PRE = "RewriteCond %{HTTPS} !=on\nRewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [R=301,L,NE]\n"
# reguły kanoniczne produkcji z adresami od katalogu głównego -> z prefiksem
REGULY = [("RewriteRule ^index\\.html$ / [R=301,L]", "RewriteRule ^index\\.html$ {p} [R=301,L]"),
          ("RewriteRule ^(.+)/index\\.html$ /$1 [R=301,L]", "RewriteRule ^(.+)/index\\.html$ {p}$1 [R=301,L]"),
          ("RewriteRule ^(.+)\\.html$ /$1 [R=301,L]", "RewriteRule ^(.+)\\.html$ {p}$1 [R=301,L]"),
          ("RewriteRule ^(.+)/$ /$1 [R=301,L]", "RewriteRule ^(.+)/$ {p}$1 [R=301,L]"),
          ("ErrorDocument 404 /404.html", "ErrorDocument 404 {p}404.html")]
# wersja angielska (D-300): reguły /en/ z generatora z flagą --en – obecne razem albo wcale
REGULY_EN = [("RewriteRule ^en$ /en/ [R=301,L]", "RewriteRule ^en$ {p}en/ [R=301,L]"),
             ("RewriteRule ^en/index\\.html$ /en/ [R=301,L]", "RewriteRule ^en/index\\.html$ {p}en/ [R=301,L]")]
# dokument błędu EN: osobny en/.htaccess wyłącznie z ErrorDocument (bez dyrektyw mod_rewrite – reguły katalogu głównego
# obowiązują dalej). LiteSpeed (Hostido) ignoruje ErrorDocument w bloku <If> – próba na /pre/, 2026-12-08.
HTACCESS_EN = "ErrorDocument 404 /en/404.html\n"
ATRYBUT_OD_KORZENIA =re.compile(r'((?:href|src|action|data-endpoint|data-znacznik)=")/(?!/)')


class Blad(Exception):
    pass


def htaccess(t, prefiks, htpasswd, korzen):
    t = t.replace("\r\n", "\n")
    if t.count(PRZEKIEROWANIE_PROD) != 1:
        raise Blad(".htaccess: nie znaleziono przekierowania produkcyjnego")
    t = t.replace(PRZEKIEROWANIE_PROD, PRZEKIEROWANIE_PRE)
    for stare, nowe in REGULY:
        if t.count(stare) != 1:
            raise Blad(".htaccess: nie znaleziono reguły " + stare)
        t = t.replace(stare, nowe.format(p=prefiks))
    liczby = [t.count(stare) for stare, _ in REGULY_EN]
    if set(liczby) not in ({0}, {1}):
        raise Blad(".htaccess: niekompletne reguły wersji EN " + str(liczby))
    for stare, nowe in REGULY_EN:
        t = t.replace(stare, nowe.format(p=prefiks))
    if "Strict-Transport-Security" in t or "AuthType" in t:
        raise Blad(".htaccess: nieoczekiwany HSTS lub uwierzytelnianie w wejściu")
    if re.search(r"^\s*<If\b", t, re.M):
        raise Blad(".htaccess: blok <If> nie działa na LiteSpeed – dokument błędu EN w en/.htaccess")
    naglowek = (f'AuthType Basic\nAuthName "Wersja przedprodukcyjna"\nAuthUserFile "{htpasswd}"\nRequire valid-user\n'
                f'<IfModule mod_headers.c>\nHeader always set X-Robots-Tag "noindex, nofollow"\n</IfModule>\n'
                f'SetEnv KD_KORZEN "{korzen}"\n')
    return naglowek + t


def htaccess_en(t, prefiks):
    """en/.htaccess: tylko dokument błędu EN; ścieżka z prefiksem. Inna zawartość przerywa (bez uwierzytelniania – dziedziczone)."""
    if t.replace("\r\n", "\n") != HTACCESS_EN:
        raise Blad("en/.htaccess: oczekiwano wyłącznie " + HTACCESS_EN.strip())
    return f"ErrorDocument 404 {prefiks}en/404.html\n"


def html_z_prefiksem(t, prefiks):
    return ATRYBUT_OD_KORZENIA.subn(lambda m: m.group(1) + prefiks, t)


def przedprodukcja(we, wy, prefiks=PREFIKS, htpasswd=HTPASSWD, korzen=KORZEN):
    if not re.fullmatch(r"/[a-z0-9-]+/", prefiks):
        raise Blad("prefiks w postaci /nazwa/")
    for s in (htpasswd, korzen):
        if not s.startswith("/") or "public_html" in s or re.search(r'["\s\\]|\.\.', s):
            raise Blad("ścieżki htpasswd i korzenia: bezwzględne, poza public_html")
    if os.path.exists(wy):
        raise Blad("katalog wyniku już istnieje: " + wy)
    for d, katalogi, pliki in os.walk(we):
        if any(os.path.islink(os.path.join(d, n)) for n in katalogi + pliki):
            raise Blad("wejście zawiera dowiązania symboliczne")
    try:
        wykluczenie_nazwiska.wymagaj_trybu(we)
    except wykluczenie_nazwiska.Blad as e:
        raise Blad(str(e))
    cel = os.path.join(wy, prefiks.strip("/"))
    shutil.copytree(we, cel)
    zmiany = {}
    for d, _, pliki in os.walk(cel):
        for f in pliki:
            p = os.path.join(d, f)
            rel = os.path.relpath(p, cel).replace("\\", "/")
            if rel.endswith(".htaccess") and rel not in (".htaccess", "en/.htaccess"):
                raise Blad("nieoczekiwany plik .htaccess: " + rel)
            if rel.endswith((".htaccess", ".html")):
                t = open(p, encoding="utf-8", newline="").read()
                if rel == ".htaccess":
                    nowy, n = htaccess(t, prefiks, htpasswd, korzen), 1
                elif rel == "en/.htaccess":
                    nowy, n = htaccess_en(t, prefiks), 1
                else:
                    nowy, n = html_z_prefiksem(t, prefiks)
                if n:
                    open(p, "w", encoding="utf-8", newline="").write(nowy)
                    zmiany[rel] = n
    oczekiwane = {".htaccess", "404.html", "kontakt.html"} | ({"en/.htaccess", "en/404.html", "en/contact.html"} if os.path.isdir(os.path.join(cel, "en")) else set())
    if set(zmiany) != oczekiwane:
        raise Blad(f"nieoczekiwany zakres zmian: {sorted(zmiany)}")
    reszta = [os.path.relpath(os.path.join(d, f), cel).replace("\\", "/") for d, _, fs in os.walk(cel) for f in fs]
    with open(os.path.join(wy, "manifest.sha256"), "w", encoding="utf-8", newline="\n") as m:
        for rel in sorted(reszta):
            m.write(hashlib.sha256(open(os.path.join(cel, rel), "rb").read()).hexdigest() + "  " + rel + "\n")
    json.dump({"wejscie": os.path.abspath(we), "prefiks": prefiks, "zmienione": zmiany, "plikow": len(reszta)},
              open(os.path.join(wy, "raport.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return zmiany, len(reszta)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser()
    a.add_argument("wejscie")
    a.add_argument("wynik")
    a.add_argument("--prefiks", default=PREFIKS)
    a.add_argument("--htpasswd", default=HTPASSWD)
    a.add_argument("--korzen", default=KORZEN)
    x = a.parse_args()
    try:
        zmiany, n = przedprodukcja(x.wejscie, x.wynik, x.prefiks, x.htpasswd, x.korzen)
    except Blad as e:
        print("BŁĄD:", e)
        sys.exit(1)
    print(f"OK: {n} plików, zmienione {zmiany} -> {x.wynik}")


if __name__ == "__main__":
    main()
