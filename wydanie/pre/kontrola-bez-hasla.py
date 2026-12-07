"""Kontrola /pre/ BEZ hasła: żaden zasób nie może zostać udostępniony bez uwierzytelnienia (także po wcześniejszym
odczycie z hasłem, gdy cache serwera jest zapełniony). Hasło nie jest potrzebne.

Użycie:  <narzedzia>/venv-pillow/Scripts/python.exe wydanie/pre/kontrola-bez-hasla.py <wariant> [--adres https://host126812.xce.pl/pre/]

Dla każdego pliku z manifestu oraz adresów kanonicznych stron: zapytanie bez nagłówka Authorization, z błędnym hasłem
i z nagłówkami warunkowymi (If-None-Match / If-Modified-Since) w wariantach gzip, br i bez kompresji.
Niedozwolone: 2xx, 304, treść plików witryny, nagłówek trafienia cache LiteSpeed oraz 301 poza /pre/.
Dopuszczalne: 401; 301 w obrębie /pre/ (reguły przekierowań LiteSpeed działają przed uwierzytelnieniem; bez treści);
inne kody błędów bez treści witryny są wypisywane jako informacja (np. 403 dla .htaccess).
"""
import argparse
import base64
import http.client
import os
import sys
import urllib.parse

ZNACZNIKI = (b"KASIA", b"Kasia", b"<link", b"@font-face", b"wOF2", b"RIFF", b"<?php", b"function", b"<svg")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser()
    a.add_argument("wariant")
    a.add_argument("--adres", default="https://host126812.xce.pl/pre/")
    x = a.parse_args()
    u = urllib.parse.urlsplit(x.adres)
    P = u.path
    manifest = [l.split("  ", 1)[1] for l in open(os.path.join(x.wariant, "manifest.sha256"), encoding="utf-8").read().splitlines()]
    sciezki = set()
    for rel in manifest:
        sciezki.add(P + rel)
        if rel.endswith(".html"):
            sciezki.add(P + ("" if rel == "index.html" else rel[:-5]))
    sciezki |= {P + "nie-ma", P + "404", P + "kd-diagnostyka.php", P + ".htaccess", P[:-1]}
    zle_auth = "Basic " + base64.b64encode(b"kasiadent:bledne-haslo-kontrola").decode()
    warianty = [{"Accept-Encoding": "gzip"}, {"Accept-Encoding": "br"}, {"Accept-Encoding": "identity"},
                {"Accept-Encoding": "gzip", "If-None-Match": "*", "If-Modified-Since": "Thu, 01 Jan 2026 00:00:00 GMT"},
                {"Accept-Encoding": "gzip", "Authorization": zle_auth}, {"Range": "bytes=0-100"}]
    kody, bledy, inne, n = {}, [], set(), 0
    for s in sorted(sciezki):
        for h in warianty:
            k = http.client.HTTPSConnection(u.netloc, timeout=30) if u.scheme == "https" else http.client.HTTPConnection(u.netloc, timeout=30)
            k.request("GET", urllib.parse.quote(s), headers={"User-Agent": "kasiadent-kontrola-bez-hasla", **h})
            r = k.getresponse()
            t = r.read()
            nag = {a.lower(): b for a, b in r.getheaders()}
            k.close()
            n += 1
            kody[r.status] = kody.get(r.status, 0) + 1
            loc = urllib.parse.urlsplit(nag.get("location", ""))
            cache = nag.get("x-litespeed-cache", "") + nag.get("x-qc-cache", "")
            tresc_witryny = any(z in t for z in ZNACZNIKI)
            if r.status == 301 and not loc.path.startswith(P):
                bledy.append(f"{s} {h} → 301 poza {P}: {nag.get('location')}")
            elif r.status < 300 or r.status == 304 or tresc_witryny or "hit" in cache.lower():
                bledy.append(f"{s} {h} → {r.status} {len(t)} B {cache}")
            elif r.status not in (301, 401):
                inne.add(f"{s} → {r.status} (bez treści witryny)")
    print(f"zapytań bez hasła: {n}; kody: {dict(sorted(kody.items()))}")
    for i in sorted(inne):
        print("  info", i)
    for b in bledy[:20]:
        print("  BŁĄD", b)
    print("WYNIK:", "OK – brak dostępu bez uwierzytelnienia" if not bledy else f"{len(bledy)} odpowiedzi z dostępem")
    sys.exit(1 if bledy else 0)


if __name__ == "__main__":
    main()
