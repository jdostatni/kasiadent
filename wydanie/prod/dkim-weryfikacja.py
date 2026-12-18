#!/usr/bin/env python3
"""Sprawdza podpis DKIM otrzymanej wiadomości kluczami publicznymi z obu stref DNS. Tylko odczyt, bez bibliotek.

    python wydanie/prod/dkim-weryfikacja.py WIADOMOSC.eml

WIADOMOSC.eml – plik z Gmaila: „Pokaż oryginał” → „Pobierz oryginał”. Trzymać poza repozytorium (są w nim adresy).
Wystarczy też plik z samym nagłówkiem DKIM-Signature: wtedy narzędzie ustali tylko, którym kluczem podpisano.
Nie wypisuje treści ani adresów.

Jak czytać wynik:
  „podpisano tym kluczem” – klucz prywatny serwera pasuje do tego klucza publicznego,
  „treść zgodna” / „nagłówki zgodne” – wiadomość po podpisaniu nie została zmieniona.
"""
import base64
import hashlib
import importlib.util
import os
import re
import sys

TU = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('kontrola_dns', os.path.join(TU, 'kontrola-dns.py'))
dns = importlib.util.module_from_spec(_s)
_s.loader.exec_module(dns)

SKROT_SHA256 = bytes.fromhex('3031300d060960864801650304020105000420')   # DigestInfo (RFC 8017)


def _der(dane, i):
    """Jeden element DER od pozycji i -> (zawartość, pozycja za elementem)."""
    n = dane[i + 1]
    i += 2
    if n & 0x80:
        ile = n & 0x7f
        n = int.from_bytes(dane[i:i + ile], 'big')
        i += ile
    return dane[i:i + n], i + n


def klucz_publiczny(rekord):
    """Rekord TXT DKIM -> (n, e)."""
    p = re.search(r'p=([A-Za-z0-9+/=\s]+)', rekord).group(1)
    spki, _ = _der(base64.b64decode(''.join(p.split())), 0)
    _, i = _der(spki, 0)                              # identyfikator algorytmu
    bity, _ = _der(spki, i)
    rsa, _ = _der(bity[1:], 0)
    n, i = _der(rsa, 0)
    e, _ = _der(rsa, i)
    return int.from_bytes(n, 'big'), int.from_bytes(e, 'big')


def odzyskany_skrot(podpis, klucz):
    """Skrót SHA-256 zaszyty w podpisie RSA albo None, gdy podpisu nie zrobiono pasującym kluczem prywatnym."""
    n, e = klucz
    dl = (n.bit_length() + 7) // 8
    s = int.from_bytes(podpis, 'big')
    if len(podpis) != dl or s >= n:
        return None
    m = re.fullmatch(rb'\x00\x01\xff{8,}\x00' + re.escape(SKROT_SHA256) + rb'(.{32})', pow(s, e, n).to_bytes(dl, 'big'), re.S)
    return m.group(1) if m else None


def rozbierz(surowe):
    """Bajty wiadomości -> (lista nagłówków [(nazwa, całość)], treść)."""
    t = surowe.replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
    glowa, _, tresc = t.partition(b'\r\n\r\n')
    naglowki = []
    for linia in glowa.split(b'\r\n'):
        if linia[:1] in (b' ', b'\t') and naglowki:
            naglowki[-1][1] += b'\r\n' + linia
        elif b':' in linia:
            naglowki.append([linia.split(b':', 1)[0].strip().lower(), linia])
    return [tuple(x) for x in naglowki], tresc


def pola(naglowek):
    wartosc = naglowek.split(b':', 1)[1].decode('ascii', 'replace')
    return {k.strip(): ''.join(v.split()) for k, v in (x.split('=', 1) for x in wartosc.split(';') if '=' in x)}


def luzny_naglowek(calosc):
    nazwa, wartosc = calosc.split(b':', 1)
    wartosc = re.sub(rb'[ \t]+', b' ', wartosc.replace(b'\r\n', b'')).strip()
    return nazwa.strip().lower() + b':' + wartosc


def luzna_tresc(tresc):
    linie = [re.sub(rb'[ \t]+', b' ', x).rstrip(b' ') for x in tresc.split(b'\r\n')]
    while linie and not linie[-1]:
        linie.pop()
    return b''.join(x + b'\r\n' for x in linie)


def skrot_naglowkow(naglowki, podpisujacy, lista, popraw=lambda nazwa, calosc: calosc):
    zuzyte, dane = {}, b''
    for nazwa in (x.strip().lower().encode() for x in lista.split(':')):
        wszystkie = [c for n, c in naglowki if n == nazwa]
        k = zuzyte.get(nazwa, 0)
        zuzyte[nazwa] = k + 1
        if k < len(wszystkie):                        # kolejne wystąpienia liczone od dołu; brakujące nie wnoszą nic
            dane += luzny_naglowek(popraw(nazwa, wszystkie[-1 - k])) + b'\r\n'
    bez_b = re.sub(rb'((?:^|;)[ \t\r\n]*b[ \t\r\n]*=)[^;]*', rb'\1', podpisujacy.split(b':', 1)[1])
    dane += luzny_naglowek(b'DKIM-Signature:' + bez_b)
    return hashlib.sha256(dane).digest()


def bez_dopiski_spam(nazwa, calosc):
    return re.sub(rb'\[SPAM\] ?', b'', calosc) if nazwa == b'subject' else calosc


def sprawdz(surowe, klucze, domena='kasiadent.pl'):
    """klucze: {opis: (n, e)}. Zwraca listę wierszy wyniku."""
    naglowki, tresc = rozbierz(surowe)
    podpisy = [c for n, c in naglowki if n == b'dkim-signature' and pola(c).get('d') == domena]
    if not podpisy:
        return ['w pliku nie ma nagłówka DKIM-Signature dla domeny ' + domena]
    p = pola(podpisy[0])
    wynik = ['podpis: d=%s s=%s a=%s c=%s' % (p.get('d'), p.get('s'), p.get('a'), p.get('c')),
             'nagłówki objęte podpisem: ' + p.get('h', '(brak pola h)')]
    if p.get('a') != 'rsa-sha256' or p.get('c') != 'relaxed/relaxed':
        return wynik + ['nieobsługiwany algorytm lub kanonizacja']
    b = base64.b64decode(p.get('b', ''))
    pelna = bool(tresc.strip())
    if pelna:
        zgodna = base64.b64encode(hashlib.sha256(luzna_tresc(tresc)).digest()).decode() == p.get('bh')
        wynik.append('treść: ' + ('zgodna z podpisem (bh)' if zgodna else 'ZMIENIONA po podpisaniu (bh się nie zgadza)'))
    for opis, klucz in klucze.items():
        skrot = odzyskany_skrot(b, klucz)
        if skrot is None:
            wynik.append('klucz %s: NIE pasuje do podpisu' % opis)
            continue
        wynik.append('klucz %s: podpisano tym kluczem' % opis)
        if not pelna:
            continue
        if skrot_naglowkow(naglowki, podpisy[0], p.get('h', '')) == skrot:
            wynik.append('  nagłówki zgodne z podpisem')
        elif skrot_naglowkow(naglowki, podpisy[0], p.get('h', ''), bez_dopiski_spam) == skrot:
            wynik.append('  nagłówki zgodne po usunięciu „[SPAM]” z tematu – temat zmienił filtr antyspamowy')
        else:
            wynik.append('  nagłówki ZMIENIONE po podpisaniu')
    return wynik


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    with open(sys.argv[1], 'rb') as f:
        surowe = f.read()
    klucze = {}
    for opis, host in (('z publicznego DNS (AfterMarket)', dns.AFTERMARKET[0]), ('z serwerów NS Hostido', dns.HOSTIDO[0])):
        r = dns.pytaj(dns.ip_serwera(host), 'x._domainkey.kasiadent.pl', 'TXT', False, True)
        w = [x[3] for x in r[1] if x[1] == 'TXT'] if r else []
        if len(w) == 1:
            klucze[opis] = klucz_publiczny(w[0])
        else:
            print('nie udało się pobrać klucza %s' % opis)
    for wiersz in sprawdz(surowe, klucze):
        print(wiersz)
    return 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
