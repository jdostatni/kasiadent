#!/usr/bin/env python3
"""Kontrola DNS obu domen przed i po zmianie serwerów nazw. Tylko odczyt (publiczne zapytania DNS), bez bibliotek.

    python wydanie/prod/kontrola-dns.py [KATALOG]

KATALOG (domyślnie ../../../kasiadent-witryna/dns) dostaje przy każdym uruchomieniu NOWY zrzut rekordów oraz plik
`ds-nieobecny.json` z chwilą, w której po raz pierwszy żaden serwer rejestru .pl nie podał rekordu DS. Dopiero po
upływie zmierzonego TTL rekordu DS od tej chwili wolno uznać, że jego kopie w pamięciach resolverów wygasły.
Niczego nie uruchamia w tle – skrypt trzeba uruchomić ponownie.

Kod wyjścia: 0 – odczyt kompletny, 1 – któryś serwer nie odpowiedział (werdykty mogą być niepełne).
"""
import datetime
import json
import os
import random
import socket
import struct
import sys

DOMENY = ['kasiadent.pl', 'drkasiadent.pl']
ADRES = '185.110.48.173'                       # serwer konta Hostido (A w strefach Hostido)
HOSTIDO = ['ns1.hostido.net.pl', 'ns2.hostido.net.pl', 'ns3.hostido.net.pl']
AFTERMARKET = ['ns1.aftermarket.pl', 'ns2.aftermarket.pl']
RESOLVERY = ['1.1.1.1', '8.8.8.8', '9.9.9.9']
# Klucz publiczny do klucza prywatnego, którym Exim naprawdę podpisuje pocztę (sprawdzone na podpisie wiadomości
# próbnej 18.12.2026); publikują go NS Hostido. DirectAdmin pokazuje inny – nie jest wzorcem (D-334).
DKIM = 'v=DKIM1; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAzOoa1gmE0gFtQkEjsbPQpQH1KxtAYxBY8yfoGJqM49YYa5/l7wgkZPq5/vZ1O3ymq8qBwPWWAf6ylvzgCdrf2lVydbLozFzgre28SUxXYrLq7SFMrY1Qd/W41folMpbvN4UtOgxq5mpmeXYjQJo7UhFDkLNbFjH6FeLhIJlCipPo35ZyMw8Zh26MY3QgGWCk8nwL72StILT8hWmIJD/F1g+dDakMz/3H1GaxKMAMXyI6WUofARJGFlD19qdSIH/CD29Gc9vfHWfEuRtXUI7H2iL8Y5lpbxEhEBeyFY0Gb1FZqqdiOHSQvHP7IhiyJ51Ks3MuDLX04+KHljCa6bQMOQIDAQAB'
TTL_DS_ZAPAS = 86400                           # zmierzony 2026-12-14; używany, gdy DS już zniknął przed pierwszym pomiarem
TYPY = {'A': 1, 'NS': 2, 'CNAME': 5, 'SOA': 6, 'MX': 15, 'TXT': 16, 'AAAA': 28, 'DS': 43, 'DNSKEY': 48}
NAZWY = {v: k for k, v in TYPY.items()}
braki_odpowiedzi = []


def _nazwa(b, i):
    czesci, koniec = [], None
    for _ in range(128):
        n = b[i]
        if n == 0:
            i += 1
            break
        if n & 0xC0 == 0xC0:
            koniec = koniec or i + 2
            i = ((n & 0x3F) << 8) | b[i + 1]
            continue
        czesci.append(b[i + 1:i + 1 + n].decode('ascii', 'replace'))
        i += 1 + n
    return '.'.join(czesci), koniec or i


def _wartosc(b, i, typ, dl):
    d = b[i:i + dl]
    if typ == 1:
        return socket.inet_ntoa(d)
    if typ == 28:
        return socket.inet_ntop(socket.AF_INET6, d)
    if typ in (2, 5):
        return _nazwa(b, i)[0]
    if typ == 15:
        return '%d %s' % (struct.unpack('>H', d[:2])[0], _nazwa(b, i + 2)[0])
    if typ == 6:
        serwer, j = _nazwa(b, i)
        _, j = _nazwa(b, j)
        return '%s serial=%d' % (serwer, struct.unpack('>I', b[j:j + 4])[0])
    if typ == 16:
        tekst, j = b'', 0
        while j < dl:
            tekst += d[j + 1:j + 1 + d[j]]
            j += 1 + d[j]
        return tekst.decode('utf-8', 'replace')
    if typ == 43:
        return 'tag=%d alg=%d digest=%d' % (struct.unpack('>H', d[:2])[0], d[2], d[3])
    if typ == 48:
        return 'flags=%d alg=%d' % (struct.unpack('>H', d[:2])[0], d[3])
    return d.hex()


def pytaj(ip, nazwa, typ, rekurencja=False, tcp=False):
    """Zwraca (rcode, odpowiedź, sekcja authority) albo None, gdy serwer nie odpowiada."""
    ident = random.randrange(65536)
    q = struct.pack('>HHHHHH', ident, 0x0100 if rekurencja else 0, 1, 0, 0, 1)
    q += b''.join(bytes([len(c)]) + c.encode() for c in nazwa.rstrip('.').split('.')) + b'\0'
    q += struct.pack('>HH', TYPY[typ], 1) + b'\0' + struct.pack('>HHIH', 41, 1232, 0, 0)
    for _ in range(3):
        try:
            if tcp:
                with socket.create_connection((ip, 53), 5) as s:
                    s.sendall(struct.pack('>H', len(q)) + q)
                    f = s.makefile('rb')
                    b = f.read(struct.unpack('>H', f.read(2))[0])
            else:
                with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                    s.settimeout(3)
                    s.sendto(q, (ip, 53))
                    while True:
                        b, skad = s.recvfrom(4096)
                        if skad[0] == ip and struct.unpack('>H', b[:2])[0] == ident:
                            break
            _, flagi, qd, an, ns, _ = struct.unpack('>HHHHHH', b[:12])
            if flagi & 0x0200 and not tcp:
                return pytaj(ip, nazwa, typ, rekurencja, True)
            i = 12
            for _ in range(qd):
                i = _nazwa(b, i)[1] + 4
            sekcje = []
            for ile in (an, ns):
                rekordy = []
                for _ in range(ile):
                    wlasciciel, i = _nazwa(b, i)
                    t, _, ttl, dl = struct.unpack('>HHIH', b[i:i + 10])
                    i += 10
                    rekordy.append((wlasciciel.lower(), NAZWY.get(t, str(t)), ttl, _wartosc(b, i, t, dl)))
                    i += dl
                sekcje.append(rekordy)
            return flagi & 0x000F, sekcje[0], sekcje[1]
        except (OSError, struct.error, IndexError):
            continue
    return None


def ip_serwera(host):
    r = pytaj('1.1.1.1', host, 'A', True) or pytaj('8.8.8.8', host, 'A', True)
    adresy = [w for _, t, _, w in (r[1] if r else []) if t == 'A']
    if not adresy:
        braki_odpowiedzi.append('adres serwera ' + host)
    return adresy[0] if adresy else None


def rekordy(ip, nazwa, typ, rekurencja=False, opis=''):
    r = pytaj(ip, nazwa, typ, rekurencja) if ip else None
    if r is None:
        braki_odpowiedzi.append('%s %s @%s' % (nazwa, typ, opis or ip))
        return None
    return {'rcode': r[0], 'dane': [(ttl, w) for _, t, ttl, w in r[1] if t == typ],
            'authority': [(ttl, w) for _, t, ttl, w in r[2] if t == typ]}


def strefa(ip, d, opis):
    wynik = {}
    for klucz, nazwa, typ in [('SOA', d, 'SOA'), ('NS', d, 'NS'), ('A', d, 'A'), ('AAAA', d, 'AAAA'), ('www A', 'www.' + d, 'A'),
                              ('MX', d, 'MX'), ('TXT', d, 'TXT'), ('DMARC', '_dmarc.' + d, 'TXT'),
                              ('DKIM x', 'x._domainkey.' + d, 'TXT'), ('mail A', 'mail.' + d, 'A'), ('DNSKEY', d, 'DNSKEY')]:
        r = rekordy(ip, nazwa, typ, opis=opis)
        wynik[klucz] = None if r is None else sorted(w for _, w in r['dane'])
        if r and r['dane']:
            wynik[klucz + ' TTL'] = max(t for t, _ in r['dane'])
    return wynik


def braki_strefy(d, s):
    """Czy strefa Hostido ma to, czego potrzebuje domena po przełączeniu."""
    b = []
    if s.get('A') != [ADRES]:
        b.append('A')
    if s.get('www A') != [ADRES]:
        b.append('www A')
    spf = [t for t in (s.get('TXT') or []) if t.startswith('v=spf1')]
    dmarc = ' '.join(s.get('DMARC') or []).replace(' ', '').rstrip(';')
    if 'p=reject' not in dmarc:
        b.append('DMARC p=reject (jest: %s)' % (' '.join(s.get('DMARC') or []) or 'brak'))
    if d == 'kasiadent.pl':
        if s.get('MX') != ['10 mail.kasiadent.pl']:
            b.append('MX')
        if len(spf) != 1 or 'include:spf.hostido.pl' not in spf[0] or not spf[0].endswith(('-all', '~all')):
            b.append('SPF')
        if not any('p=' in t for t in (s.get('DKIM x') or [])):
            b.append('DKIM')
    else:
        if spf != ['v=spf1 -all']:
            b.append('SPF „v=spf1 -all” (domena bez poczty; jest: %s)' % (spf[0] if spf else 'brak'))
        if (s.get('MX') or []) not in ([], ['0 .', '0 ']):
            b.append('MX „0 .” – pusty MX (RFC 7505), domena bez poczty (jest: %s)' % ' | '.join(s.get('MX')))
    return b


def braki_aftermarket(d, am, hostido):
    """Wariant bez zmiany serwerów nazw: rekordy w AfterMarket. Zwraca (braki poczty, braki strony)."""
    poczta, strona = [], [k for k in ('A', 'www A') if am.get(k) != [ADRES]]
    spf = [t for t in (am.get('TXT') or []) if t.startswith('v=spf1')]
    if 'p=reject' not in ' '.join(am.get('DMARC') or []).replace(' ', ''):
        poczta.append('DMARC p=reject')
    if d == 'kasiadent.pl':
        if am.get('MX') != ['10 mail.kasiadent.pl']:
            poczta.append('MX „10 mail.kasiadent.pl”')
        if am.get('mail A') != [ADRES]:
            poczta.append('A dla mail')
        if spf != ['v=spf1 include:spf.hostido.pl -all']:     # bez „a”: rekord A bywa adresem parkingu AfterMarket
            poczta.append('SPF „v=spf1 include:spf.hostido.pl -all”')
        if am.get('DKIM x') != [DKIM]:
            poczta.append('DKIM x._domainkey (inny niż ten, którym podpisuje serwer, albo brak)')
    else:
        if spf != ['v=spf1 -all']:
            poczta.append('SPF „v=spf1 -all”')
    return poczta, strona


def main():
    tu = os.path.dirname(os.path.abspath(__file__))
    katalog = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tu, '..', '..', '..', 'kasiadent-witryna', 'dns')
    os.makedirs(katalog, exist_ok=True)
    teraz = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
    plik_ds = os.path.join(katalog, 'ds-nieobecny.json')
    try:
        with open(plik_ds, encoding='utf-8') as f:
            stan_ds = json.load(f)
    except FileNotFoundError:
        stan_ds = {}

    r = rekordy('1.1.1.1', 'pl', 'NS', True)
    serwery_pl = sorted(w.lower() for _, w in r['dane']) if r else []
    if not serwery_pl:
        braki_odpowiedzi.append('lista serwerów rejestru .pl')
    rejestr = [(h, ip_serwera(h)) for h in serwery_pl]
    hostido = [(h, ip_serwera(h)) for h in HOSTIDO]
    old = [(h, ip_serwera(h)) for h in AFTERMARKET]
    zrzut = {'czas_utc': teraz.isoformat(), 'domeny': {}}
    print('czas (UTC):', teraz.isoformat())

    for d in DOMENY:
        z = zrzut['domeny'][d] = {}
        print('\n===== %s' % d)

        ds_rejestr, ns_rejestr, ds_ttl = {}, {}, stan_ds.get(d, {}).get('ttl', TTL_DS_ZAPAS)
        for h, ip in rejestr:
            r = rekordy(ip, d, 'DS', opis=h)
            if r is not None and r['rcode'] == 0:
                ds_rejestr[h] = r['dane']
                if r['dane']:
                    ds_ttl = max(t for t, _ in r['dane'])
            r = rekordy(ip, d, 'NS', opis=h)
            if r is not None:
                ns_rejestr[h] = sorted(w.lower() for _, w in r['authority'] + r['dane'])
        z['rejestr DS'], z['rejestr NS'] = ds_rejestr, ns_rejestr
        z_ds = [h for h, v in ds_rejestr.items() if v]
        delegacje = sorted({','.join(v) for v in ns_rejestr.values() if v})
        print('rejestr .pl: odpowiedziało %d z %d serwerów; delegacja: %s' % (len(ds_rejestr), len(rejestr), ' / '.join(delegacje) or '?'))
        print('rejestr .pl: rekord DS %s' % ('OBECNY na %d serwerach (TTL %d s): %s' % (len(z_ds), ds_ttl, sorted({w for _, w in ds_rejestr[z_ds[0]]})) if z_ds else 'nieobecny'))

        ds_res = {}
        for ip in RESOLVERY:
            r, a = rekordy(ip, d, 'DS', True), rekordy(ip, d, 'A', True)
            ds_res[ip] = None if r is None or r['rcode'] != 0 else r['dane']
            z['resolver ' + ip] = {'DS': ds_res[ip], 'A': a and a['dane'], 'rcode A': a and a['rcode']}
            print('resolver %-8s DS: %-28s A: %s%s' % (
                ip, 'brak odpowiedzi' if ds_res[ip] is None else ('jest, jeszcze %d s' % max(t for t, _ in r['dane']) if r['dane'] else 'nie ma'),
                a and ', '.join(w for _, w in a['dane']), '  SERVFAIL!' if a and a['rcode'] == 2 else ''))

        for h, ip in old[:1]:
            z['aftermarket'] = strefa(ip, d, h)
        for h, ip in hostido:
            z[h] = strefa(ip, d, h)
        for nazwa, s in (('AfterMarket', z.get('aftermarket', {})), ('Hostido', z['ns1.hostido.net.pl'])):
            print('strefa %s:' % nazwa)
            for k in ('A', 'www A', 'AAAA', 'MX', 'TXT', 'DMARC', 'DKIM x', 'NS', 'DNSKEY'):
                v = s.get(k)
                tekst = 'brak odpowiedzi' if v is None else (' | '.join(v) or '-')
                print('   %-7s %s%s' % (k, tekst[:110] + ('…' if len(tekst) > 110 else ''), '   (TTL %d)' % s[k + ' TTL'] if k + ' TTL' in s else ''))
        rozne = [h for h, _ in hostido[1:] if any(z[h].get(k) != z[HOSTIDO[0]].get(k) for k in ('SOA', 'A', 'www A', 'MX', 'TXT', 'DMARC', 'DKIM x'))]
        braki = braki_strefy(d, z['ns1.hostido.net.pl'])

        # ---------- werdykty ----------
        brak_ds = bool(rejestr) and len(ds_rejestr) == len(rejestr) and not z_ds   # zegar TTL biegnie od zniknięcia DS z rejestru
        kopie = [ip for ip, v in ds_res.items() if v != []]
        if z_ds:
            stan_ds[d] = {'ttl': ds_ttl}
            w = 'DS opublikowany – NIE zmieniaj serwerów nazw'
        elif brak_ds:
            wpis = stan_ds.setdefault(d, {'ttl': ds_ttl})
            od = datetime.datetime.fromisoformat(wpis.setdefault('nieobecny_od', teraz.isoformat()))
            po = od + datetime.timedelta(seconds=wpis['ttl'])
            w = ('DS wygasł (nieobecny od %s, TTL %d s) – można zmieniać serwery nazw' % (od.isoformat(), wpis['ttl']) if teraz >= po and not kopie
                 else 'DS usunięty z rejestru, ale kopie mogą jeszcze żyć%s – NIE zmieniaj serwerów nazw, ponów po %s'
                      % (' (mają je: %s)' % ', '.join(kopie) if kopie else '', po.isoformat()))
        else:
            w = 'nie można potwierdzić braku DS (brak odpowiedzi albo resolver nadal go ma) – NIE zmieniaj serwerów nazw'
        podpis = z.get('aftermarket', {}).get('DNSKEY')
        if podpis is not None:
            print('podpisywanie strefy AfterMarket: %s' % ('TAK (DNSKEY jest)' if podpis else 'NIE (brak DNSKEY)'))
        if not podpis and podpis is not None and (z_ds or any(ds_res.values())):
            w = 'ALARM: AfterMarket już nie podpisuje strefy, a DS nadal istnieje (rejestr albo pamięć resolverów) – walidujące resolvery mogą zwracać SERVFAIL do wygaśnięcia DS; NIE zmieniaj serwerów nazw'
        print('WERDYKT DNSSEC: ' + w)
        print('WERDYKT strefa Hostido: %s%s' % ('kompletna' if not braki else 'do poprawy: ' + '; '.join(braki),
                                                 '; serwery ns2/ns3 różnią się od ns1: %s' % rozne if rozne else ''))
        am_poczta, am_strona = braki_aftermarket(d, z.get('aftermarket', {}), z['ns1.hostido.net.pl'])
        print('WERDYKT AfterMarket (bez zmiany serwerów nazw): poczta %s; strona %s' % (
            'gotowa' if not am_poczta else '– do poprawy: ' + ', '.join(am_poczta),
            'wskazuje serwer Hostido' if not am_strona else '– jeszcze nie przełączona (%s)' % ', '.join(am_strona)))
        z['werdykt'] = {'dnssec': w, 'braki': braki, 'aftermarket': {'poczta': am_poczta, 'strona': am_strona}}

    with open(plik_ds, 'w', encoding='utf-8') as f:
        json.dump(stan_ds, f, indent=1)
    nazwa = os.path.join(katalog, 'zrzut-%s.json' % teraz.strftime('%Y%m%d-%H%M%S'))
    with open(nazwa, 'x', encoding='utf-8') as f:
        json.dump(zrzut, f, ensure_ascii=False, indent=1)
    print('\nzrzut rekordów: ' + os.path.abspath(nazwa))
    if braki_odpowiedzi:
        print('BRAK ODPOWIEDZI: ' + '; '.join(braki_odpowiedzi[:12]))
    return 1 if braki_odpowiedzi else 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
