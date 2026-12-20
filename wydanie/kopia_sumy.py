#!/usr/bin/env python3
"""Spis sum SHA-256 katalogu i sprawdzenie kopii ze spisem. Plików źródłowych tylko dotyczy odczyt.

    python wydanie/kopia_sumy.py spisz   KATALOG  SPIS.sha256  [--pomin WZORZEC]...   # nowy plik spisu (istniejącego nie nadpisze)
    python wydanie/kopia_sumy.py sprawdz KATALOG  SPIS.sha256  [--pomin WZORZEC]...   # porównanie katalogu ze spisem
    python wydanie/kopia_sumy.py kopiuj  KATALOG  CEL  DZIENNIK  [--pomin WZORZEC]...   # Windows: robocopy do NOWEGO katalogu

"kopiuj" i "spisz" wyznaczają pomijane foldery tak samo, więc z tymi samymi --pomin kopia zawiera dokładnie to, co spis.
Nie zastępuj tego ręcznym robocopy /XD z samą nazwą: pominęłoby foldery o tej nazwie także w głębi (np. w .git).

--pomin (można powtarzać) pomija folder o pasującej ścieżce względem KATALOGU, np. "_do-usuniecia-*"
albo "kasiadent-witryna/kandydat-*".
Spis do kontroli kopii rób ze ŹRÓDŁA przed kopiowaniem, a potem sprawdzaj nim kopię.

Spis zapisuj poza spisywanym katalogiem. Kod wyjścia: 0 – zgodne, 1 – różnice albo pliki nieczytelne, 2 – błąd użycia.
"""
import fnmatch
import hashlib
import os
import subprocess
import sys


def _dluga(p):
    """Windows: ścieżki dłuższe niż 260 znaków (w kopii bywa o poziom głębiej)."""
    p = os.path.abspath(p)
    return '\\\\?\\' + p if os.name == 'nt' and not p.startswith('\\\\') else p


def _odsiej(baza, d, podkatalogi, pomin):
    """Usuwa z listy foldery pasujące ścieżką względem bazy; zwraca pełne ścieżki usuniętych."""
    tu = os.path.relpath(d, baza).replace(os.sep, '/')
    odsiane = [x for x in podkatalogi if any(fnmatch.fnmatch(x if tu == '.' else tu + '/' + x, w) for w in pomin)]
    podkatalogi[:] = [x for x in podkatalogi if x not in odsiane]
    return [os.path.join(d, x) for x in odsiane]


def kopiuj(katalog, cel, dziennik, pomin=()):
    """Kopia robocopy do nieistniejącego katalogu. 0 – powodzenie, 1 – błąd robocopy, 2 – cel już istnieje."""
    katalog, cel = os.path.abspath(katalog), os.path.abspath(cel)
    if os.path.exists(cel):
        print('STOP: cel już istnieje: ' + cel)
        return 2
    xd = []
    for d, podkatalogi, _ in os.walk(katalog):
        xd += _odsiej(katalog, d, podkatalogi, pomin)
    polecenie = ['robocopy', katalog, cel, '/E', '/XJ', '/R:1', '/W:1', '/NP', '/NFL', '/NDL', '/LOG:' + os.path.abspath(dziennik)]
    kod = subprocess.run(polecenie + (['/XD'] + xd if xd else []), stdout=subprocess.DEVNULL).returncode
    print('pominięte foldery: %d' % len(xd))
    for x in xd:
        print('    ' + x)
    print('robocopy: kod %d (%s)' % (kod, 'powodzenie' if kod < 8 else 'BŁĄD'))
    return 0 if kod < 8 else 1


def sumy(katalog, pomin=()):
    """(słownik ścieżka względna -> SHA-256, lista nieczytelnych)."""
    baza, w, zle = _dluga(katalog), {}, []
    for d, podkatalogi, pliki in os.walk(baza, onerror=lambda e: zle.append(str(e.filename))):
        _odsiej(baza, d, podkatalogi, pomin)
        podkatalogi.sort()
        for f in sorted(pliki):
            p = os.path.join(d, f)
            rel = os.path.relpath(p, baza).replace(os.sep, '/')
            try:
                h = hashlib.sha256()
                with open(p, 'rb') as plik:
                    for blok in iter(lambda: plik.read(1 << 20), b''):
                        h.update(blok)
                w[rel] = h.hexdigest()
            except OSError:
                zle.append(rel)
    return w, zle


def porownaj(spis, teraz):
    return {'brakuje': sorted(set(spis) - set(teraz)), 'dodatkowe': sorted(set(teraz) - set(spis)),
            'zmienione': sorted(k for k in set(spis) & set(teraz) if spis[k] != teraz[k])}


def main(arg):
    pomin = []
    while len(arg) >= 5 and arg[-2] == '--pomin':
        pomin.append(arg[-1])
        arg = arg[:-2]
    if len(arg) == 4 and arg[0] == 'kopiuj' and os.path.isdir(arg[1]):
        return kopiuj(arg[1], arg[2], arg[3], pomin)
    if len(arg) != 3 or arg[0] not in ('spisz', 'sprawdz') or not os.path.isdir(arg[1]):
        print(__doc__)
        return 2
    tryb, katalog, plik = arg
    if tryb == 'spisz':
        if os.path.exists(plik):
            print('STOP: spis już istnieje: ' + plik)
            return 2
        w, zle = sumy(katalog, pomin)
        with open(plik, 'x', encoding='utf-8', newline='\n') as f:
            f.writelines('%s  %s\n' % (s, k) for k, s in w.items())
        print('spisano plików: %d, nieczytelnych: %d' % (len(w), len(zle)))
    else:
        with open(plik, encoding='utf-8') as f:
            spis = {w[66:]: w[:64] for w in f.read().split('\n') if w}
        teraz, zle = sumy(katalog, pomin)
        r = porownaj(spis, teraz)
        for nazwa, lista in r.items():
            print('%s: %d' % (nazwa, len(lista)))
            for x in lista[:20]:
                print('    ' + x)
        print('sprawdzono plików: %d, nieczytelnych: %d' % (len(teraz), len(zle)))
        if any(r.values()):
            zle = zle or ['różnice']
    for x in zle[:10]:
        print('    nieczytelny lub różnica: ' + x)
    return 1 if zle else 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main(sys.argv[1:]))
