"""Kontrola po wdrożeniu produkcyjnym: certyfikat, przekierowania na host kanoniczny, każdy plik wydania, nagłówki, CSP,
cache, kompresja, 404 PL/EN, niedostępność plików wewnętrznych. Wyłącznie żądania GET, niczego nie wysyła ani nie zmienia.
Biblioteka standardowa.

  python kontrola-prod.py <katalog-wydania> [--php]
  atrapa lokalna:  … --polacz 127.0.0.1:8443:8480 --ca certyfikat-atrapy.pem   (albo --bez-weryfikacji, gdy antywirus przegląda HTTPS)
<katalog-wydania> zawiera public_html i manifest.sha256. --php: backend formularza jest zainstalowany i ma działać.
"""
import argparse
import gzip
import http.client
import json
import re
import socket
import ssl
import sys
import time
import urllib.parse
from pathlib import Path

HOST = "www.kasiadent.pl"
APEX = "kasiadent.pl"
CACHE_HASH = re.compile(r"\.[0-9a-f]{8}\.(woff2|webp)$")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser()
    a.add_argument("wydanie")
    a.add_argument("--php", action="store_true")
    a.add_argument("--polacz", help="tylko atrapa: IP:PORT_HTTPS:PORT_HTTP")
    a.add_argument("--ca", help="tylko atrapa: certyfikat do zaufania")
    a.add_argument("--bez-weryfikacji", action="store_true", help="tylko razem z --polacz: nie sprawdza łańcucha certyfikatu atrapy")
    a.add_argument("--hsts", action="store_true", help="po decyzji o włączeniu HSTS: nagłówek ma być obecny")
    x = a.parse_args()
    atrapa = x.polacz.split(":") if x.polacz else None
    if x.bez_weryfikacji and not (atrapa and atrapa[0] == "127.0.0.1"):
        a.error("--bez-weryfikacji działa tylko z atrapą na 127.0.0.1")
    ctx = ssl.create_default_context(cafile=x.ca)
    if x.bez_weryfikacji:
        ctx.check_hostname, ctx.verify_mode = False, ssl.CERT_NONE

    def polaczenie(schemat, host):
        if schemat == "https":
            k = http.client.HTTPSConnection(host, timeout=30, context=ctx)
            if atrapa:
                k.sock = ctx.wrap_socket(socket.create_connection((atrapa[0], int(atrapa[1])), 30), server_hostname=host)
        else:
            k = http.client.HTTPConnection(host, timeout=30)
            if atrapa:
                k.sock = socket.create_connection((atrapa[0], int(atrapa[2])), 30)
        return k

    def get(sciezka, naglowki=None, schemat="https", host=HOST):
        k = polaczenie(schemat, host)
        k.request("GET", sciezka, headers={"Host": host, "User-Agent": "kasiadent-kontrola-prod", **(naglowki or {})})
        r = k.getresponse()
        tresc = r.read()
        h = {n.lower(): v.strip() for n, v in r.getheaders()}
        k.close()
        return r.status, h, tresc

    wyniki = []

    def ok(nazwa, warunek, szczegoly=""):
        wyniki.append(bool(warunek))
        print(("  ok   " if warunek else "  BŁĄD ") + nazwa + ("" if warunek else " → " + str(szczegoly)[:300]))

    katalog = Path(x.wydanie) / "public_html"
    manifest = [re.sub(r"^[0-9a-f]{64} [ *](\./)?", "", w) for w in (Path(x.wydanie) / "manifest.sha256").read_text(encoding="utf-8").splitlines() if w.strip()]

    # 1. certyfikat i przekierowania (jeden skok na adres kanoniczny, D: docs/SEO.md 3)
    for host in (HOST, APEX):
        try:
            k = polaczenie("https", host)
            if not atrapa:
                k.connect()
            if x.bez_weryfikacji:
                k.close()
                print(f"  info certyfikat {host}: nie sprawdzany (atrapa)")
                continue
            cert = k.sock.getpeercert()
            dni = int((ssl.cert_time_to_seconds(cert["notAfter"]) - time.time()) // 86400)
            wystawca = " ".join(v for pole in cert["issuer"] for k_, v in pole if k_ in ("organizationName", "commonName"))
            k.close()
            ok(f"certyfikat {host}: ważny jeszcze {dni} dni (co najmniej 14); wystawca: {wystawca}", dni >= 14, dni)
        except (OSError, ssl.SSLError) as e:
            ok(f"certyfikat {host}", False, e)
    for schemat, host in (("http", HOST), ("http", APEX), ("https", APEX)):
        try:
            kod, h, _ = get("/cennik?kontrola=1", schemat=schemat, host=host)
            ok(f"301 {schemat}://{host} → https://{HOST}", kod == 301 and h.get("location") == f"https://{HOST}/cennik?kontrola=1", f"{kod} {h.get('location')}")
        except (OSError, ssl.SSLError) as e:
            ok(f"301 {schemat}://{host}", False, e)

    # 2. każdy plik wydania
    zle = {k: [] for k in ("kod", "tresc", "dostep", "bezp", "hsts", "csp", "mapa", "cache", "kompresja", "mime")}
    for rel in manifest:
        if rel.endswith((".htaccess", ".php")):
            continue
        ext = rel.rsplit(".", 1)[-1]
        blad404 = rel in ("404.html", "en/404.html")
        sc = "/" + ("" if rel == "index.html" else "en/" if rel == "en/index.html" else rel[:-8] + "nie-ma-takiej-strony" if blad404
                    else rel[:-5] if ext == "html" else rel)
        kod, h, tresc = get(urllib.parse.quote(sc), {"Accept-Encoding": "gzip"})
        if kod != (404 if blad404 else 200):
            zle["kod"].append(f"{sc} {kod}")
            continue
        kodowanie = h.get("content-encoding", "")
        if kodowanie == "gzip":
            tresc = gzip.decompress(tresc)
        if tresc != (katalog / rel).read_bytes():
            zle["tresc"].append(sc)
        if "x-robots-tag" in h or "www-authenticate" in h:
            zle["dostep"].append(sc)
        if h.get("x-content-type-options") != "nosniff" or h.get("referrer-policy") != "strict-origin-when-cross-origin" or h.get("x-frame-options") != "DENY":
            zle["bezp"].append(sc)
        if ("strict-transport-security" in h) != x.hsts:
            zle["hsts"].append(sc)
        csp = h.get("content-security-policy", "")
        if bool(csp) != (ext == "html") or (ext == "html" and "frame-ancestors 'none'" not in csp):
            zle["csp"].append(sc)
        if ext == "html" and ("frame-src https://www.google.com" in csp) != (rel.rsplit("/", 1)[-1] in ("kontakt.html", "contact.html")):
            zle["mapa"].append(sc)
        oczek = ("public, max-age=31536000, immutable" if CACHE_HASH.search(rel) else "no-cache" if ext in ("html", "css", "js", "xml", "txt")
                 else "public, max-age=604800" if ext in ("webp", "jpg", "jpeg", "png", "svg", "ico") else None)
        if oczek and h.get("cache-control") != oczek:
            zle["cache"].append(f"{sc}: {h.get('cache-control')}")
        if ext in ("html", "css", "js", "xml", "txt", "svg") and not blad404 and kodowanie not in ("gzip", "br") and len(tresc) >= 200:
            zle["kompresja"].append(sc)
        if ext == "woff2" and h.get("content-type") != "font/woff2":
            zle["mime"].append(f"{sc}: {h.get('content-type')}")
    opis = {"kod": "kody odpowiedzi", "tresc": "treść identyczna z wydaniem", "dostep": "publiczne: bez hasła i bez X-Robots-Tag",
            "bezp": "nosniff, Referrer-Policy, X-Frame-Options", "hsts": "HSTS zgodnie z decyzją", "csp": "CSP na stronach HTML (i tylko tam)",
            "mapa": "ramka Google dozwolona tylko na stronach kontaktu", "cache": "Cache-Control", "kompresja": "kompresja plików tekstowych", "mime": "typ font/woff2"}
    for k, v in zle.items():
        ok(f"{opis[k]} ({len(manifest)} pozycji manifestu)" if k == "kod" else opis[k], not v, f"{len(v)}: " + " | ".join(v[:5]))

    # 3. adresy czyste i błędy
    pary = [("/index.html", "/"), ("/cennik.html", "/cennik"), ("/cennik/", "/cennik"), ("/uslugi/", "/uslugi")]
    if (katalog / "en").is_dir():
        pary += [("/en", "/en/"), ("/en/index.html", "/en/"), ("/en/pricing.html", "/en/pricing")]
    for z, do in pary:
        kod, h, _ = get(z)
        ok(f"301 {z} → {do}", kod == 301 and urllib.parse.urlsplit(h.get("location", "")).path == do, f"{kod} {h.get('location')}")
    for prefiks in [""] + (["en/"] if (katalog / "en" / "404.html").is_file() else []):
        strona = (katalog / f"{prefiks}404.html").read_bytes()
        for z in ("nie-ma", "404"):
            kod, _, t = get(f"/{prefiks}{z}", {"Accept-Encoding": "identity"})
            ok(f"404 dla /{prefiks}{z} (strona błędu witryny)", kod == 404 and t == strona, kod)

    # 4. pliki, których nie wolno udostępnić
    for sc in ("/.htaccess", "/en/.htaccess", "/config/konfiguracja.php", "/vendor/autoload.php", "/src/Endpoint.php", "/composer.json", "/manifest.sha256"):
        kod, _, t = get(sc)
        ok(f"niedostępne: {sc}", kod in (400, 403, 404) and b"<?php" not in t, kod)

    # 5. formularz – bez wysyłania czegokolwiek
    if "kontakt-wyslij.php" in manifest:
        kod, h, t = get("/kontakt-znacznik.php")
        kod2, _, t2 = get("/kontakt-wyslij.php")
        ok("PHP wykonywane – kod źródłowy nie jest wysyłany", b"<?php" not in t + t2, "brak obsługi PHP")
        if x.php:
            try:
                dobry = kod == 200 and bool(json.loads(t)["znacznik"])
            except (ValueError, KeyError, TypeError):
                dobry = False
            ok("formularz: znacznik 200 JSON, bez cache", dobry and "no-store" in h.get("cache-control", ""), f"{kod} {t[:120]!r}")
            ok("formularz: GET na punkt wysyłki → 405", kod2 == 405, f"{kod2} {t2[:120]!r}")
        else:
            print(f"  info formularz (backend niesprawdzany, brak --php): znacznik {kod}, wysyłka {kod2}")

    print(f"\nZaliczone: {sum(wyniki)}, niezaliczone: {len(wyniki) - sum(wyniki)}")
    sys.exit(0 if all(wyniki) else 1)


if __name__ == "__main__":
    main()
