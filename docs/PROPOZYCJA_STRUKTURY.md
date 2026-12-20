# Struktura projektu (19.12.2026)

Układ docelowy (D-339, D-340). Nazwa pliku została po etapie propozycji.

## Katalogi
```
C:\Kuguar\Strona\
  kasiadent\                   repozytorium publiczne: treści, wydanie, backend, dokumenty
  kasiadent-podstrony-raport\  generator
  kasiadent-zrodla-witryny\    układ, style, czcionki, zdjęcia, obraz udostępniania, podstrony-test
  kasiadent-zrodla.git\        katalog Gita prywatnego repozytorium źródeł
  .gitignore, .gitattributes   reguły repozytorium źródeł
  kasiadent-narzedzia\         Python, Node, PHP (poza Git)
  kasiadent-witryna\           wydania, dzienniki, odczyty (poza Git)
```

## Dwa repozytoria
| | `jdostatni/kasiadent` | `jdostatni/kasiadent-zrodla` |
|---|---|---|
| Widoczność | publiczne | **prywatne** (zawiera nazwisko ukryte trybem D-303 i oryginały zdjęć) |
| Zawartość | treści `content/`, skrypty wydania, formularz, dokumenty | źródła układu i zdjęć, skrypty generatora, zatwierdzone wersje i blokady |
| Katalog roboczy | `kasiadent\` | `C:\Kuguar\Strona` z osobnym katalogiem Gita |

Budowa (`kasiadent\wydanie\prod\buduj-kandydata.sh`) łączy oba: generator i źródła bierze z katalogów obok, treści z `kasiadent\content`.

Osobny katalog Gita zamiast `git init`: w `C:\Kuguar\Strona` nie ma `.git`, więc `git` uruchomiony w innym podfolderze nie trafia przypadkiem w repozytorium źródeł. Ścieżki generatora bez zmian.

## Praca z repozytorium źródeł
```powershell
git --git-dir=C:\Kuguar\Strona\kasiadent-zrodla.git status
```
Zapis: `add -A`, `commit`, `push origin main` z tym samym `--git-dir`. **Nigdy `git clean`, `reset --hard` ani `checkout -f`** na zapełnionym katalogu.

`.gitignore` to ścisła lista dozwolonych: wszystko spoza niej jest pomijane, a w dozwolonych folderach przechodzą tylko znane typy plików. Nowy skrypt, folder lub typ pliku trzeba do niej dopisać. `.gitattributes` (`* -text`) pilnuje, by końce wierszy się nie zmieniały – od tego zależy suma wydania.

## Zmiana cennika
1. Nowe ceny (po akceptacji) w `kasiadent\content\cennik_pl.md` i `cennik_en.md`, gałąź i PR.
2. W `kasiadent-podstrony-raport\narzedzia`: `python -I aktualizuj-cennik.py` (próba), potem `--wykonaj --opis "D-xxx"` (`WZORZEC_CENNIKA.md`).
3. Budowa i publikacja: `UTRZYMANIE.md`, punkt 8.
4. Zapis zmian w obu repozytoriach.

Kopie i odtworzenie: `KOPIA_ZAPASOWA.md`.

## Stan repozytorium źródeł
Pierwsze wysłanie 20.12.2026 (D-341): commit `00ccc7f`, 375 plików, 114,6 MiB. Po wysłaniu sprawdzone: widoczność prywatna, drzewo i sumy wszystkich plików na GitHubie zgodne z lokalnymi, świeży klon pobiera 375 plików i przechodzi `git fsck`.

| Kontrola | Wynik |
|---|---|
| Klucze, tokeny, hasła, ścieżki profilu (wzorce) | brak |
| Ciągi 11-cyfrowe | tylko numer telefonu gabinetu |
| GPS i autor w EXIF/XMP zdjęć | brak |
| Prawa do zdjęć i grafik | potwierdzone przez właściciela (D-255, D-322) |
| Czcionki | OFL, teksty licencji w zestawie; obcego kodu brak |

Poza repozytorium: historyczne testy, plansze i plany z etapu prototypów, wycofany `generuj-p1.py`, narzędzia i wydania.
