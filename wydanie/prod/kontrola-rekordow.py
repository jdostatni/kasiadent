#!/usr/bin/env python3
"""Kontrola rekordów po zastosowaniu szablonu DNS w AfterMarket (D-332). Tylko odczyt, bez bibliotek.

    python wydanie/prod/kontrola-rekordow.py [--domena kasiadent.pl|drkasiadent.pl] [--faza przed|po]

Faza „przed” (domyślna): rekordy A witryny wskazują jeszcze AfterMarket. Faza „po”: wskazują serwer Hostido.
Pyta oba serwery AfterMarket i trzy publiczne resolvery; każdy rekord porównuje w całości (DKIM z kluczem, który
publikuje Hostido), sprawdza, że SPF, DKIM i DMARC są pojedyncze, i że nie ma CAA ani AAAA.
Kod wyjścia: 0 – wszystko zgodne, 1 – są różnice lub brak odpowiedzi.
"""
import argparse
import importlib.util
import os
import re
import sys
import urllib.request

TU = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('kontrola_dns', os.path.join(TU, 'kontrola-dns.py'))
dns = importlib.util.module_from_spec(_s)
_s.loader.exec_module(dns)
dns.TYPY['CAA'] = 257
dns.NAZWY[257] = 'CAA'

PARKING = '185.253.212.22'                      # AfterMarket
SERWER = dns.ADRES                              # Hostido
DMARC = 'v=DMARC1; p=reject; adkim=s; aspf=s'
SPF = {'kasiadent.pl': 'v=spf1 include:spf.hostido.pl -all', 'drkasiadent.pl': 'v=spf1 -all'}
MX = {'kasiadent.pl': [['10 mail.kasiadent.pl']],
      'drkasiadent.pl': [['0 '], ['10 blackhole.aftermarket.pl']]}   # pusty MX albo zapasowo dotychczasowy


def oczekiwane(domena, faza, dkim):
    """Lista (nazwa, typ, dopuszczalne zbiory wartości)."""
    a = [[SERWER if faza == 'po' else PARKING]]
    w = [('', 'A', a), ('www.', 'A', a),
         ('nieistniejaca-nazwa.', 'A', [[PARKING]] if faza == 'przed' else [[PARKING], [SERWER], []]),
         ('', 'MX', MX[domena]), ('', 'TXT', [[SPF[domena]]]), ('_dmarc.', 'TXT', [[DMARC]]),
         ('', 'AAAA', [[]]), ('', 'CAA', [[]])]
    if domena == 'kasiadent.pl':
        w += [('mail.', 'A', [[SERWER]]), ('x._domainkey.', 'TXT', [[dkim]])]
    return w


def porownaj(domena, faza, dkim, pytaj):
    """pytaj(nazwa, typ) -> lista wartości albo None (brak odpowiedzi). Zwraca listę różnic."""
    roznice = []
    for przedrostek, typ, dozwolone in oczekiwane(domena, faza, dkim):
        nazwa = przedrostek + domena
        w = pytaj(nazwa, typ)
        if w is None:
            roznice.append('%s %s: brak odpowiedzi' % (nazwa, typ))
            continue
        if typ == 'TXT' and not przedrostek:          # obok SPF mogą być inne teksty (weryfikacje), liczy się SPF
            w = [t for t in w if t.startswith('v=spf1')]
        if sorted(w) not in [sorted(d) for d in dozwolone]:
            roznice.append('%s %s: jest %s, ma być %s' % (nazwa, typ, skrot(w), ' albo '.join(skrot(d) for d in dozwolone)))
    return roznice


def skrot(w):
    return ' | '.join(t if len(t) < 70 else '%s…%s (%d zn.)' % (t[:30], t[-12:], len(t)) for t in w) or '(brak)'


def pytacz(ip, rekurencja, tcp=False):
    def pytaj(nazwa, typ):
        r = dns.pytaj(ip, nazwa, typ, rekurencja, tcp)
        if r is None or r[0] not in (0, 3):
            return None
        return [w for _, t, _, w in r[1] if t == typ]
    return pytaj


def strona(url):
    """Kod i tytuł strony tak, jak widzi ją zwykła przeglądarka (AfterMarket odrzuca inne programy kodem 403)."""
    z = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130.0 Safari/537.36',
                                             'Accept': 'text/html', 'Accept-Language': 'pl'})
    try:
        with urllib.request.urlopen(z, timeout=20) as r:
            kod, tresc = r.status, r.read(20000)
    except urllib.error.HTTPError as e:
        kod, tresc = e.code, e.read(20000)
    except OSError as e:
        return 'brak odpowiedzi (%s)' % type(e).__name__
    t = re.search(rb'<title>(.*?)</title>', tresc, re.S | re.I)
    return '%d %s' % (kod, t.group(1).decode('utf-8', 'replace').strip() if t else '')


def main():
    a = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    a.add_argument('--domena', choices=list(SPF), default='kasiadent.pl')
    a.add_argument('--faza', choices=['przed', 'po'], default='przed')
    o = a.parse_args()
    dkim = pytacz(dns.ip_serwera(dns.HOSTIDO[0]), False)('x._domainkey.kasiadent.pl', 'TXT')
    if not dkim or len(dkim) != 1:
        print('nie udało się odczytać klucza DKIM z Hostido')
        return 1
    # AfterMarket po UDP potrafi oddawać kopię z pamięci do końca starego TTL; po TCP widać bieżący stan strefy
    serwery = [(h + t, dns.ip_serwera(h), False, bool(t)) for h in dns.AFTERMARKET for t in ('', ' (TCP)')]
    serwery += [(r, r, True, False) for r in dns.RESOLVERY]
    zle = 0
    for nazwa, ip, rekurencja, tcp in serwery:
        r = porownaj(o.domena, o.faza, dkim[0], pytacz(ip, rekurencja, tcp)) if ip else ['brak adresu serwera']
        zle += len(r)
        print('%-26s %s' % (nazwa, 'zgodne' if not r else 'RÓŻNICE: %d' % len(r)))
        for x in r:
            print('     ' + x)
    for host in (o.domena, 'www.' + o.domena):
        print('strona http://%s/ → %s' % (host, strona('http://%s/' % host)))
    print('WERDYKT: %s' % ('wszystkie rekordy zgodne' if not zle else 'różnice: %d (tuż po zapisaniu to może być pamięć podręczna – ponów)' % zle))
    return 1 if zle else 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
