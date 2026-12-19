#!/usr/bin/env python3
"""Odkładanie zbędnych plików do jednego folderu ze spisem SHA-256 i z przywracaniem. Niczego nie kasuje.

    python wydanie/porzadki.py spisz    FOLDER LISTA.txt   # FOLDER = nowy, wewnątrz katalogu projektu; LISTA = ścieżki względne
    python wydanie/porzadki.py przenies FOLDER
    python wydanie/porzadki.py sprawdz  FOLDER             # pliki w FOLDERZE zgodne ze spisem
    python wydanie/porzadki.py przywroc FOLDER [ŚCIEŻKA]   # wszystko albo jedna pozycja z listy (lub jej wnętrze)

Katalog projektu to folder nadrzędny FOLDERU. Istniejące pliki nie są nadpisywane.
"""
import os
import sys

from kopia_sumy import _dluga, sumy

LISTA, SPIS = 'pozycje.txt', 'spis.sha256'


def _czytaj(p):
    with open(p, encoding='utf-8-sig') as f:
        return [w for w in f.read().split('\n') if w.strip()]


def _skrot(p):
    """Słownik ścieżka -> suma dla pliku albo całego katalogu."""
    if os.path.isdir(_dluga(p)):
        w, zle = sumy(p)
    else:
        import hashlib
        try:
            with open(_dluga(p), 'rb') as f:
                w, zle = {'': hashlib.sha256(f.read()).hexdigest()}, []
        except OSError:
            w, zle = {}, [p]
    if zle:
        raise SystemExit('STOP: nieczytelne pliki, np. ' + zle[0])
    return w


def _pelne(pozycja, w):
    return {(pozycja + '/' + k if k else pozycja): s for k, s in w.items()}


def spisz(folder, lista):
    baza = os.path.dirname(os.path.abspath(folder))
    pozycje = sorted({w.strip().replace('\\', '/').strip('/') for w in _czytaj(lista)})
    for p in pozycje:
        if '..' in p.split('/') or os.path.isabs(p) or not os.path.exists(_dluga(os.path.join(baza, p))):
            raise SystemExit('STOP: zła albo brakująca pozycja: ' + p)
        if any(p.startswith(q + '/') for q in pozycje):
            raise SystemExit('STOP: pozycja zawarta w innej: ' + p)
    os.makedirs(folder, exist_ok=False)
    spis = {}
    for p in pozycje:
        spis.update(_pelne(p, _skrot(os.path.join(baza, p))))
    for nazwa, wiersze in ((LISTA, pozycje), (SPIS, ['%s  %d  %s' % (s, os.path.getsize(_dluga(os.path.join(baza, k))), k)
                                                     for k, s in sorted(spis.items())])):
        with open(os.path.join(folder, nazwa), 'x', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(wiersze) + '\n')
    print('pozycji: %d, plików: %d' % (len(pozycje), len(spis)))


def _spis(folder):
    w = {}
    for wiersz in _czytaj(os.path.join(folder, SPIS)):
        suma, _, sciezka = wiersz.split('  ', 2)
        w[sciezka] = suma
    return w


def _przesun(z, do):
    if os.path.exists(_dluga(do)):
        raise OSError('cel już istnieje')
    os.makedirs(_dluga(os.path.dirname(do)), exist_ok=True)
    os.rename(_dluga(z), _dluga(do))


def przenies(folder, powrot=False, tylko=None):
    folder = os.path.abspath(folder)
    baza = os.path.dirname(folder)
    pozycje = _czytaj(os.path.join(folder, LISTA))
    if tylko:
        tylko = tylko.replace('\\', '/').strip('/')
        if not any(tylko == p or tylko.startswith(p + '/') for p in pozycje):
            raise SystemExit('STOP: ścieżki nie ma na liście: ' + tylko)
        pozycje = [tylko]
    ile, bledy = 0, []
    for p in pozycje:
        a, b = os.path.join(baza, p), os.path.join(folder, p)
        z, do = (b, a) if powrot else (a, b)
        if not os.path.exists(_dluga(z)):
            continue
        try:
            _przesun(z, do)
            ile += 1
        except OSError as e:
            bledy.append('%s (%s)' % (p, e.strerror or e))
    print('%s pozycji: %d, błędów: %d' % ('przywrócono' if powrot else 'przeniesiono', ile, len(bledy)))
    for x in bledy:
        print('    ' + x)
    return 1 if bledy else 0


def sprawdz(folder):
    spis = _spis(folder)
    teraz = {}
    for p in _czytaj(os.path.join(folder, LISTA)):
        if os.path.exists(_dluga(os.path.join(folder, p))):
            teraz.update(_pelne(p, _skrot(os.path.join(folder, p))))
    brak = sorted(set(spis) - set(teraz))
    inne = sorted(k for k in teraz if spis.get(k) != teraz[k])
    print('w spisie: %d, na miejscu: %d, brakuje: %d, zmienione lub dodane: %d' % (len(spis), len(teraz), len(brak), len(inne)))
    for x in (brak + inne)[:20]:
        print('    ' + x)
    return 1 if brak or inne else 0


def main(a):
    if len(a) == 3 and a[0] == 'spisz':
        spisz(a[1], a[2])
        return 0
    if len(a) == 2 and a[0] == 'przenies':
        return przenies(a[1])
    if len(a) in (2, 3) and a[0] == 'przywroc':
        return przenies(a[1], True, a[2] if len(a) == 3 else None)
    if len(a) == 2 and a[0] == 'sprawdz':
        return sprawdz(a[1])
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main(sys.argv[1:]))
