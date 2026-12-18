#!/usr/bin/env python3
"""Kontrola przekierowań 301 i odpowiedzi czterech nazw witryny. Tylko odczyt (zapytania HTTP/HTTPS), bez bibliotek.

    python wydanie/prod/kontrola-witryny.py --ip 185.110.48.173   # po publikacji „przed-dns”, przed zmianą rekordów A
    python wydanie/prod/kontrola-witryny.py                       # po zmianie rekordów A (przez zwykły DNS)

Z --ip łączy się prosto z serwerem i nie sprawdza certyfikatu (może go jeszcze nie być).
Bez --ip certyfikat jest sprawdzany przez ten komputer – antywirus skanujący HTTPS to przesłania, więc o certyfikacie
rozstrzyga `wdroz-prod.sh tls-sprawdz` (z serwera).
Kod wyjścia: 0 – wszystko zgodne, 1 – są różnice.
"""
import argparse
import http.client
import socket
import ssl
import sys

KANONICZNA = 'www.kasiadent.pl'
NAZWY = ['kasiadent.pl', KANONICZNA, 'drkasiadent.pl', 'www.drkasiadent.pl']
SCIEZKI = ['/', '/cennik?kontrola=1']


def pobieracz(ip=None):
    def pobierz(schemat, host, sciezka):
        port = 443 if schemat == 'https' else 80
        s = socket.create_connection((ip or host, port), 20)
        if schemat == 'https':
            ctx = ssl.create_default_context()
            if ip:
                ctx.check_hostname, ctx.verify_mode = False, ssl.CERT_NONE
            s = ctx.wrap_socket(s, server_hostname=host)
        c = http.client.HTTPConnection(host, port, timeout=20)
        c.sock = s
        try:
            c.request('GET', sciezka, headers={'Host': host, 'User-Agent': 'kontrola-witryny', 'Connection': 'close'})
            r = c.getresponse()
            return r.status, r.getheader('Location') or ''
        finally:
            c.close()
    return pobierz


def sprawdz(pobierz):
    """Zwraca listę (zgodne, opis). Tylko https://www.kasiadent.pl/ odpowiada 200; reszta: jeden skok 301 na ten adres."""
    wyniki = []
    for host in NAZWY:
        for schemat in ('http', 'https'):
            for sciezka in SCIEZKI:
                adres = '%s://%s%s' % (schemat, host, sciezka)
                kanoniczny = schemat == 'https' and host == KANONICZNA
                oczekiwane = (200, '') if kanoniczny else (301, 'https://%s%s' % (KANONICZNA, sciezka))
                try:
                    status, cel = pobierz(schemat, host, sciezka)
                except (OSError, http.client.HTTPException) as e:
                    wyniki.append((False, '%s: brak odpowiedzi (%s)' % (adres, type(e).__name__)))
                    continue
                ok = status == oczekiwane[0] and (kanoniczny or cel == oczekiwane[1])
                wyniki.append((ok, '%s: %d %s' % (adres, status, cel)))
    return wyniki


def main():
    a = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    a.add_argument('--ip', help='adres serwera (przed zmianą DNS)')
    wyniki = sprawdz(pobieracz(a.parse_args().ip))
    for ok, opis in wyniki:
        print('%s %s' % ('ok  ' if ok else 'BŁĄD', opis.rstrip()))
    zle = sum(not ok for ok, _ in wyniki)
    print('zgodne: %d, różnice: %d' % (len(wyniki) - zle, zle))
    return 1 if zle else 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
