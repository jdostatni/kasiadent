#!/usr/bin/env python3
"""Kontrola opublikowanej witryny przez HTTPS. Tylko odczyt, bez bibliotek; formularz nie wysyła wiadomości.

    python wydanie/prod/kontrola-po-publikacji.py --ip 185.110.48.173   # przed zmianą rekordów A (bez sprawdzania certyfikatu)
    python wydanie/prod/kontrola-po-publikacji.py                       # po zmianie rekordów A

Sprawdza: każdy adres z sitemap.xml (200, canonical, hreflang, brak noindex), robots.txt, stronę 404,
niedostępność plików prywatnych i odrzucanie błędnych zapytań do formularza.
Z zewnątrz zapora hostingu blokuje (429) serie zapytań, zwłaszcza o pliki prywatne: używaj --przerwa i --bez-prywatnych.
Przekierowania 301: kontrola-witryny.py. Kod wyjścia: 0 – zgodne, 1 – różnice.
"""
import argparse
import http.client
import re
import socket
import ssl
import sys
import time

HOST = 'www.kasiadent.pl'
BAZA = 'https://' + HOST
PRYWATNE = ['/config/konfiguracja.php', '/konfiguracja.php', '/dane/limity.sqlite', '/limity.sqlite', '/.env',
            '/.git/config', '/src/Konfiguracja.php', '/vendor/autoload.php', '/composer.json', '/cron-prod.sh',
            '/wydania/', '/manifest.sha256', '/raport.json']


def pobieracz(ip=None, przerwa=0.0):
    def pobierz(sciezka, metoda='GET', naglowki=None, dane=None):
        time.sleep(przerwa)
        s = socket.create_connection((ip or HOST, 443), 20)
        ctx = ssl.create_default_context()
        if ip:
            ctx.check_hostname, ctx.verify_mode = False, ssl.CERT_NONE
        c = http.client.HTTPConnection(HOST, 443, timeout=20)
        c.sock = ctx.wrap_socket(s, server_hostname=HOST)
        try:
            c.request(metoda, sciezka, body=dane,
                      headers={'Host': HOST, 'User-Agent': 'kontrola-witryny', 'Connection': 'close', **(naglowki or {})})
            r = c.getresponse()
            return r.status, {k.lower(): v for k, v in r.getheaders()}, r.read().decode('utf-8', 'replace')
        finally:
            c.close()
    return pobierz


def sprawdz_strone(adres, naglowki, tresc, adresy):
    bledy = []
    kanon = re.findall(r'<link rel="canonical" href="([^"]*)"', tresc)
    if kanon != [adres]:
        bledy.append('canonical %s' % (kanon or 'brak'))
    if re.search(r'<meta name="robots"[^>]*noindex', tresc) or 'noindex' in naglowki.get('x-robots-tag', ''):
        bledy.append('noindex')
    for jezyk, cel in re.findall(r'<link rel="alternate" hreflang="([^"]*)" href="([^"]*)"', tresc):
        if cel not in adresy:
            bledy.append('hreflang %s spoza sitemap: %s' % (jezyk, cel))
    return bledy


def sprawdz(pobierz, prywatne=PRYWATNE):
    """Zwraca listę (zgodne, opis)."""
    w = []

    def dodaj(ok, opis):
        w.append((bool(ok), opis))

    def zapytaj(sciezka, *args):
        try:
            return pobierz(sciezka, *args)
        except (OSError, http.client.HTTPException) as e:
            return 0, {}, type(e).__name__

    kod, _, mapa = zapytaj('/sitemap.xml')
    adresy = re.findall(r'<loc>([^<]+)</loc>', mapa)
    dodaj(kod == 200 and adresy and all(a.startswith(BAZA + '/') for a in adresy), 'sitemap.xml: %d, adresów %d' % (kod, len(adresy)))
    for adres in adresy:
        kod, naglowki, tresc = zapytaj(adres[len(BAZA):])
        bledy = ['kod %d' % kod] if kod != 200 else sprawdz_strone(adres, naglowki, tresc, adresy)
        dodaj(not bledy, '%s %s' % (adres[len(BAZA):], '; '.join(bledy)))
    kod, _, tresc = zapytaj('/robots.txt')
    dodaj(kod == 200 and 'Sitemap: %s/sitemap.xml' % BAZA in tresc and not re.search(r'User-agent: \*\s*\nDisallow: /\s*$', tresc, re.M),
          'robots.txt: %d' % kod)
    for sciezka in ['/nie-ma-takiej-strony', '/en/no-such-page']:
        kod = zapytaj(sciezka)[0]
        dodaj(kod == 404, '404 %s: %d' % (sciezka, kod))
    for sciezka in prywatne:
        kod, naglowki, _ = zapytaj(sciezka)
        if kod == 301 and naglowki.get('location', '').startswith(BAZA + '/'):   # np. ukośnik na końcu: liczy się cel
            kod = zapytaj(naglowki['location'][len(BAZA):])[0]
        dodaj(kod in (403, 404), 'plik prywatny %s: %d' % (sciezka, kod))
    kod = zapytaj('/kontakt-wyslij.php')[0]
    dodaj(kod == 405, 'formularz, zła metoda: %d' % kod)
    kod = zapytaj('/kontakt-wyslij.php', 'POST', {'Origin': 'https://obcy.example', 'Content-Type': 'application/x-www-form-urlencoded'}, 'x=1')[0]
    dodaj(kod == 403, 'formularz, obcy Origin: %d' % kod)
    return w


def main():
    a = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    a.add_argument('--ip', help='adres serwera (przed zmianą DNS)')
    a.add_argument('--przerwa', type=float, default=0.0, help='sekundy między zapytaniami')
    a.add_argument('--bez-prywatnych', action='store_true', help='pomiń zapytania o pliki prywatne')
    o = a.parse_args()
    wyniki = sprawdz(pobieracz(o.ip, o.przerwa), [] if o.bez_prywatnych else PRYWATNE)
    for ok, opis in wyniki:
        if not ok:
            print('BŁĄD ' + opis)
    zle = sum(not ok for ok, _ in wyniki)
    print('zgodne: %d, różnice: %d' % (len(wyniki) - zle, zle))
    return 1 if zle else 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
