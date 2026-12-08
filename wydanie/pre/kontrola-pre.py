"""Kontrola środowiska /pre/ przez HTTP(S): hasło i noindex, HTTPS, nagłówki, CSP, kompresja, cache, 304, przekierowania, 404,
opcjonalnie punkty wejścia formularza (bez prawdziwej poczty). Biblioteka standardowa.

Użycie:  python kontrola-pre.py <wariant-z-przedprodukcja.py> [--adres https://host126812.xce.pl/pre/] [--php] [--bez-https]
Login: --login (domyślnie kasiadent). Hasło: zmienna KD_PRE_HASLO albo pytanie w terminalu; nigdy nie jest wypisywane.
"""
import argparse
import base64
import getpass
import gzip
import http.client
import json
import os
import re
import sys
import time
import urllib.parse

NIEDOZWOLONE_HSTS = "strict-transport-security"
CACHE_HASH = re.compile(r"\.[0-9a-f]{8}\.(woff2|webp)$")
PROG_KOMPRESJI = 200   # LiteSpeed nie kompresuje bardzo małych plików (Hostido: 99 B bez, 219 B z kompresją); poniżej progu tylko informacja


class Klient:
    def __init__(s, adres, login, haslo):
        u = urllib.parse.urlsplit(adres)
        s.schemat, s.host, s.sciezka = u.scheme, u.netloc, u.path
        s.auth = "Basic " + base64.b64encode(f"{login}:{haslo}".encode()).decode()

    def zadanie(s, metoda, sciezka, naglowki=None, cialo=None, auth=True, schemat=None):
        schemat = schemat or s.schemat
        k = (http.client.HTTPSConnection if schemat == "https" else http.client.HTTPConnection)(s.host, timeout=30)
        h = {"User-Agent": "kasiadent-kontrola-pre"}
        if auth is True:
            h["Authorization"] = s.auth
        elif auth:
            h["Authorization"] = auth
        h.update(naglowki or {})
        k.request(metoda, sciezka, body=cialo, headers=h)
        r = k.getresponse()
        tresc = r.read()
        naglowki = {a.lower(): b.strip() for a, b in r.getheaders()}   # LiteSpeed (HTTP/1.1) dopełnia wartości spacjami
        k.close()
        return r.status, naglowki, tresc


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser()
    a.add_argument("wariant")
    a.add_argument("--adres", default="https://host126812.xce.pl/pre/")
    a.add_argument("--login", default="kasiadent")
    a.add_argument("--php", action="store_true")
    a.add_argument("--bez-https", action="store_true", help="tylko lokalnie: pomija kontrolę przekierowania na HTTPS")
    a.add_argument("--diagnostyka", action="store_true", help="odczyt kd-diagnostyka.php (musi być włączony)")
    x = a.parse_args()
    haslo = os.environ.get("KD_PRE_HASLO") or getpass.getpass("Hasło do /pre/: ")
    K = Klient(x.adres, x.login, haslo)
    P = K.sciezka
    katalog = os.path.join(x.wariant, P.strip("/"))
    manifest = [l.split("  ", 1)[1] for l in open(os.path.join(x.wariant, "manifest.sha256"), encoding="utf-8").read().splitlines()]
    wyniki = []

    def ok(nazwa, warunek, szczegoly=""):
        wyniki.append((nazwa, bool(warunek)))
        print(("  ok   " if warunek else "  BŁĄD ") + nazwa + ("" if warunek else " → " + str(szczegoly)[:300]))

    # 1. dostęp
    if not x.bez_https:
        kod, h, _ = K.zadanie("GET", P, auth=False, schemat="http")
        ok("HTTP przekierowuje na HTTPS", kod in (301, 302, 307, 308) and h.get("location", "").startswith("https://"), f"{kod} {h.get('location')}")
    kod, h, _ = K.zadanie("GET", P, auth=False)
    ok("bez hasła 401", kod == 401, kod)
    kod, _, _ = K.zadanie("GET", P, auth="Basic " + base64.b64encode(b"kasiadent:zle-haslo-kontrola").decode())
    ok("błędne hasło 401", kod == 401, kod)
    kod, _, _ = K.zadanie("GET", P + "kontakt-znacznik.php", auth=False)
    ok("punkt wejścia PHP bez hasła 401", kod == 401, kod)

    # 2. każdy plik wariantu
    zle = {k: [] for k in ("kod", "tresc", "noindex", "bezp", "hsts", "csp", "cache", "kompresja", "mime", "304")}
    kompr = set()
    male = []   # pliki poniżej progu kompresji serwera
    for rel in manifest:
        if rel.endswith((".htaccess", ".php")):   # także en/.htaccess (dokument błędu EN)
            continue
        ext = rel.rsplit(".", 1)[-1]
        blad404 = rel in ("404.html", "en/404.html")   # dokumenty błędu PL i EN (D-300)
        sc = P + ("" if rel == "index.html" else "en/" if rel == "en/index.html" else rel[:-8] + "nie-ma-takiej-strony" if blad404
                  else rel[:-5] if ext == "html" else rel)
        kod, h, tresc = K.zadanie("GET", urllib.parse.quote(sc), {"Accept-Encoding": "gzip"})
        if kod != (404 if blad404 else 200):
            zle["kod"].append(f"{sc} {kod}")
            continue
        kodowanie = h.get("content-encoding", "")
        if kodowanie == "gzip":
            tresc = gzip.decompress(tresc)
            kompr.add(ext)
        if tresc != open(os.path.join(katalog, rel), "rb").read():
            zle["tresc"].append(sc)
        if "noindex" not in h.get("x-robots-tag", ""):
            zle["noindex"].append(sc)
        if h.get("x-content-type-options") != "nosniff" or h.get("referrer-policy") != "strict-origin-when-cross-origin" or h.get("x-frame-options") != "DENY":
            zle["bezp"].append(sc)
        if NIEDOZWOLONE_HSTS in h:
            zle["hsts"].append(sc)
        if ("content-security-policy" in h) != (ext == "html") or (ext == "html" and "frame-ancestors 'none'" not in h["content-security-policy"]):
            zle["csp"].append(sc)
        oczek = ("public, max-age=31536000, immutable" if CACHE_HASH.search(rel) else "no-cache" if ext in ("html", "css", "js", "xml", "txt")
                 else "public, max-age=604800" if ext in ("webp", "jpg", "jpeg", "png", "svg", "ico") else None)
        if oczek and h.get("cache-control") != oczek:
            zle["cache"].append(f"{sc}: {h.get('cache-control')}")
        if ext in ("html", "css", "js", "xml", "txt", "svg") and not blad404 and kodowanie not in ("gzip", "br"):
            if len(tresc) < PROG_KOMPRESJI:
                male.append(f"{sc} ({len(tresc)} B)")
            else:
                zle["kompresja"].append(sc)
        if ext == "woff2" and h.get("content-type") != "font/woff2":
            zle["mime"].append(f"{sc}: {h.get('content-type')}")
        if not blad404:
            war = {"Accept-Encoding": "gzip"}
            if "etag" in h:
                war["If-None-Match"] = h["etag"]
            if "last-modified" in h:
                war["If-Modified-Since"] = h["last-modified"]
            kod2, _, _ = K.zadanie("GET", urllib.parse.quote(sc), war)
            if kod2 != 304:
                zle["304"].append(f"{sc}: {kod2}")
    opis = {"kod": "kody odpowiedzi", "tresc": "treść zgodna z wariantem (po rozpakowaniu)", "noindex": "X-Robots-Tag noindex",
            "bezp": "nosniff, Referrer-Policy, X-Frame-Options", "hsts": "brak HSTS", "csp": "CSP na stronach HTML (i tylko tam)",
            "cache": "Cache-Control zgodny z regułami", "kompresja": "kompresja plików tekstowych", "mime": "typ font/woff2",
            "304": "ponowne sprawdzenie daje 304"}
    for k, v in zle.items():
        ok(opis[k], not v, f"{len(v)}: " + " | ".join(v[:5]))
    if male:
        print(f"  info bez kompresji poniżej {PROG_KOMPRESJI} B (próg serwera): " + " | ".join(male))
    _, h, _ = K.zadanie("GET", P + "d/style.css", {"Accept-Encoding": "br"})
    print(f"  info brotli dla CSS: {h.get('content-encoding') or 'brak'}; serwer: {h.get('server', '?')}")

    # 3. przekierowania i błędy
    for z, do in (("index.html", ""), ("o-mnie.html", "o-mnie"), ("o-mnie/", "o-mnie"), ("uslugi/protetyka.html", "uslugi/protetyka"), ("uslugi/", "uslugi")):
        kod, h, _ = K.zadanie("GET", P + z)
        loc = urllib.parse.urlsplit(h.get("location", "")).path
        ok(f"301 {P}{z} → {P}{do}", kod == 301 and loc == P + do, f"{kod} {h.get('location')}")
    strona404 = open(os.path.join(katalog, "404.html"), "rb").read()   # strona witryny, nie domyślna strona serwera
    for z in ("nie-ma", "uslugi/nie-ma", "nie-ma.html", "404"):
        kod, h, t = K.zadanie("GET", P + z, {"Accept-Encoding": "identity"})
        ok(f"404 dla {P}{z} (strona witryny)", kod == 404 and t == strona404, f"{kod}, strona witryny: {t == strona404}")
    def dokument_bledu(rel, strona):   # /404.html i /en/404.html: 301 → /404 (D-228); 200 ze stroną błędu tuż po 404 – odstępstwo D-299
        kod, h, t = K.zadanie("GET", P + rel, {"Accept-Encoding": "identity"})
        if kod == 200 and t == strona:
            print(f"  info {P}{rel} → 200 ze stroną błędu tuż po obsłużeniu 404 (odstępstwo LiteSpeed, D-299)")
            return
        ok(f"{P}{rel} → 301 {P}{rel[:-5]} (D-228: dalej 404)", kod == 301 and urllib.parse.urlsplit(h.get("location", "")).path == P + rel[:-5],
           f"{kod} {h.get('location')}")

    dokument_bledu("404.html", strona404)
    if os.path.isfile(os.path.join(katalog, "en", "404.html")):   # wersja angielska (D-300)
        for z, do in (("en", "en/"), ("en/index.html", "en/"), ("en/about.html", "en/about"), ("en/services/", "en/services")):
            kod, h, _ = K.zadanie("GET", P + z)
            loc = urllib.parse.urlsplit(h.get("location", "")).path
            ok(f"301 {P}{z} → {P}{do}", kod == 301 and loc == P + do, f"{kod} {h.get('location')}")
        strona404en = open(os.path.join(katalog, "en", "404.html"), "rb").read()
        for z in ("en/nie-ma", "en/services/nie-ma", "en/404"):
            kod, h, t = K.zadanie("GET", P + z, {"Accept-Encoding": "identity"})
            ok(f"404 dla {P}{z} (strona 404 EN)", kod == 404 and t == strona404en, f"{kod}, strona 404 EN: {t == strona404en}")
        dokument_bledu("en/404.html", strona404en)
    for rel in [m for m in manifest if m.endswith(".htaccess")]:
        kod, _, _ = K.zadanie("GET", P + rel)
        ok(f"{rel} niedostępny", kod in (403, 404), kod)

    # 4. formularz (bez prawdziwej poczty: adresy .invalid w konfiguracji testowej)
    if x.php:
        poch = {"Origin": f"{K.schemat}://{K.host}"}
        kod, h, t = K.zadanie("GET", P + "kontakt-znacznik.php")
        ok("PHP wykonywane – kod źródłowy punktów wejścia nie jest wysyłany", b"<?php" not in t and b"<?php" not in K.zadanie("GET", P + "kontakt-wyslij.php")[2],
           "serwer zwraca kod źródłowy PHP – brak obsługi PHP w /pre/")
        try:
            znacznik = json.loads(t or b"{}").get("znacznik") if kod == 200 else None
        except ValueError:
            znacznik = None
        ok("znacznik: 200, JSON, bez cache", kod == 200 and znacznik and "no-store" in h.get("cache-control", ""), f"{kod} {t[:120]}")
        for nazwa, met, typ, cialo, extra, oczek in (
                ("GET zamiast POST → 405", "GET", None, None, {}, 405),
                ("typ text/plain → 415", "POST", "text/plain", b"x=1", poch, 415),
                ("obce pochodzenie → 403", "POST", "application/x-www-form-urlencoded", b"x=1", {"Origin": "https://obcy.example"}, 403),
                ("za duże żądanie → 413", "POST", "application/x-www-form-urlencoded", b"wiadomosc=" + b"a" * 70000, poch, 413),
                ("brak znacznika → 422", "POST", "application/x-www-form-urlencoded", b"imie=Jan", poch, 422)):
            hd = dict(extra)
            if typ:
                hd["Content-Type"] = typ
            kod, h, t = K.zadanie(met, P + "kontakt-wyslij.php", hd, cialo)
            ok("formularz: " + nazwa, kod == oczek, f"{kod} {t[:120]}")
        if znacznik:
            time.sleep(3.5)
            dane = urllib.parse.urlencode({"imie": "Jan Testowy", "email": "jan.testowy@example.invalid", "telefon": "500 000 000",
                                           "wiadomosc": "Test środowiska przedprodukcyjnego – dane fikcyjne.", "znacznik": znacznik, "adres_www": ""}).encode()
            kod, h, t = K.zadanie("POST", P + "kontakt-wyslij.php", {**poch, "Content-Type": "application/x-www-form-urlencoded"}, dane)
            odp = t.decode("utf-8", "replace")
            ok("formularz: poprawne zgłoszenie → 503 wysylka (poczta celowo niedostępna)", kod == 503 and '"wysylka"' in odp, f"{kod} {odp[:160]}")
            if kod == 429:
                print("  info limit wysyłek osiągnięty (429) – kontrola zaliczy się po upływie okna")
            if kod == 503 and '"awaria"' in odp:
                print("  info 503 „awaria”: backend nie wystartował – sprawdź KD_KORZEN (--diagnostyka), konfigurację i cron (wdroz-pre.sh diagnoza)")
        for sc in ("../kasiadent-pre/config/konfiguracja.php", "vendor/autoload.php", "src/Endpoint.php"):
            kod, _, _ = K.zadanie("GET", P + sc)
            ok(f"brak dostępu do {sc}", kod in (400, 403, 404), kod)

    # 5. diagnostyka PHP i LiteSpeed (tymczasowy kd-diagnostyka.php; wdroz-pre.sh diagnostyka-wlacz / diagnostyka-wylacz)
    if x.diagnostyka:
        kod, h, t = K.zadanie("GET", P + "kd-diagnostyka.php", auth=False)
        ok("diagnostyka bez hasła 401", kod == 401, kod)
        kod, h, t = K.zadanie("GET", P + "kd-diagnostyka.php")
        ok("PHP wykonywane – kod źródłowy diagnostyki nie jest wysyłany", b"<?php" not in t, "serwer zwraca kod źródłowy PHP")
        try:
            d = json.loads(t) if kod == 200 else {}
        except ValueError:
            d = {}
        ok("diagnostyka dostępna (200, JSON)", kod == 200 and d, f"{kod} {t[:80]!r}")
        if d:
            print("  info " + json.dumps(d, ensure_ascii=False))
            ok("PHP ≥ 8.3 z pdo_sqlite, mbstring, openssl", d["php_8_3"] and all(d["rozszerzenia"].values()), d["rozszerzenia"])
            ok("KD_KORZEN przekazany do PHP (getenv)", d["kd_korzen_getenv"],
               f"$_SERVER: {d['kd_korzen_w_server']}, REDIRECT_: {d['kd_korzen_redirect']} – SetEnv nie dociera do getenv()")
            ok("katalog aplikacji z autoload i konfiguracją, poza katalogiem WWW", d["korzen_autoload"] and d["korzen_konfiguracja"] and d["korzen_poza_katalogiem_www"])
            if d["display_errors"]:
                print("  info display_errors włączone globalnie – punkty wejścia formularza wyłączają je same (ini_set)")
            if not x.bez_https:
                ok("PHP widzi HTTPS", d["https"])
                ok("REMOTE_ADDR to publiczny adres odwiedzającego (limity per IP)", d["remote_addr_publiczny"],
                   "adres prywatny – serwer za pośrednikiem; limity per IP byłyby wspólne")

    n_ok = sum(1 for _, w in wyniki if w)
    print(f"\nZaliczone: {n_ok}, niezaliczone: {len(wyniki) - n_ok}; skompresowane typy: {sorted(kompr)}")
    sys.exit(0 if n_ok == len(wyniki) else 1)


if __name__ == "__main__":
    main()
