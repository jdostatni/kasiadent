# Struktura projektu (19.12.2026)

Kroki A i B wykonane (D-339). Krok C przygotowany – **czeka na akceptację**, nic nie zostało utworzone ani wysłane na GitHub.

## Od czego zależy budowa poza repozytorium
| Zależność | Do czego |
|---|---|
| `kasiadent-podstrony-raport\narzedzia` (+ `index.html`, `assets`) | generator |
| `kasiadent-zrodla-witryny\{assets,d,hero,o-mnie-zdjecia,podstrony,shared}` | układ, style, czcionki, zdjęcia, obraz udostępniania (`assets\img\og-kasiadent.jpg`) |
| `kasiadent-zrodla-witryny\podstrony-test` | zmiana cennika (`aktualizuj-cennik.py`) i blokady D-154 |
| `kasiadent-narzedzia`: `venv-pillow`, `venv` (fontTools), `node`, `npm` (oxc-parser), `php-8.3.37…` | obrazy, czcionki, skrypty |

Budowa nie korzysta już z żadnego dawnego wydania w `kasiadent-witryna`.

## Wykonane
- **A.** Obraz udostępniania skopiowany do `kasiadent-zrodla-witryny\assets\img\` (ta sama suma SHA-256); `buduj-kandydata.sh` bierze go stamtąd.
- **B.** `kasiadent-prototypy` → `kasiadent-zrodla-witryny`: kod generatora, `buduj-kandydata.sh`, testy formularza i aktualne dokumenty. Historyczne dokumenty, rejestr decyzji i komentarze w CSS zachowują starą nazwę.
- Przy okazji naprawione: `webp-hero.cjs` miał ścieżki z innego komputera; `podstrony-test` (odłożony w porządkach P4.1, a potrzebny do zmiany cennika) przywrócony jako kopia.
- Sprawdzone: suma wydania `c6439ca1…cea` bez zmian; testy Pythona 88 (1 pominięty), formularz PL 26/0 i EN 11/0, zmiana cennika 8/8.

## C. Prywatne repozytorium źródeł – do akceptacji
**Zawartość** (ok. 370 plików, ok. 115 MiB, największy 16 MiB):
- `kasiadent-zrodla-witryny\` – całość z oryginałami zdjęć i `podstrony-test`;
- `kasiadent-podstrony-raport\` – `index.html`, `assets\`, a z `narzedzia\` tylko skrypty budowy, zmiany cennika i wariantów zdjęć, `szablony\`, `uslugi.json`, `zaakceptowane-wersje\`, `zrodla-lokalne\`.

**Poza repozytorium** (zostają na dysku i w kopii): historyczne testy, plansze, plany i raporty z etapu prototypów, wycofany `generuj-p1.py`, narzędzia (`kasiadent-narzedzia`), wydania (`kasiadent-witryna`).

**Sprawdzenie zestawu:** złożony w osobnym katalogu buduje wydanie z tą samą sumą, a narzędzie zmiany cennika przechodzi 8/8.

**Kontrola przed wysłaniem**
| Obszar | Wynik |
|---|---|
| Klucze, tokeny, hasła (wzorce) | brak |
| Ścieżki profilu użytkownika, stare `D:\Temp` | brak |
| Adresy e-mail | jeden adres Gmail (kontaktowy z treści strony) i adresy przykładowe |
| GPS i dane autora w EXIF (133 obrazy) | brak |
| Dane osobowe | zdjęcia właścicielki gabinetu i nazwisko w źródłach „O mnie” (D-303) – dlatego **tylko prywatne** |
| Czcionki | licencja OFL, teksty licencji w zestawie |
| Kod obcy | brak (biblioteki są w `kasiadent-narzedzia`, poza zestawem) |
| Zdjęcia | prawa autora zdjęć z gabinetu „do potwierdzenia” (`WZORZEC_O_MNIE.md`); pochodzenie grafik Hero nie jest opisane w dokumentach |

Kontrola wzorcami nie zastępuje przejrzenia listy plików przed pierwszym wysłaniem.

**Układ:** repozytorium Git wprost w `C:\Kuguar\Strona` (bez przenoszenia i kopii), z listą dozwolonych plików. Repozytorium strony `kasiadent` jest przez nią pomijane. Skutek uboczny: `git` uruchomiony np. w `logo\` zobaczy to repozytorium.

**Po akceptacji:** `git init` w `C:\Kuguar\Strona`, poniższe pliki, przegląd `git status`, pierwszy zapis, utworzenie **prywatnego** repozytorium `jdostatni/kasiadent-zrodla` i wysłanie.

`.gitattributes` (bez zamiany końców wierszy – inaczej zmieniłaby się suma wydania):
```
* -text
```
`.gitignore`:
```
/*
!/.gitignore
!/.gitattributes
!/kasiadent-zrodla-witryny/
!/kasiadent-podstrony-raport/
/kasiadent-zrodla-witryny/podstrony-test-*/
/kasiadent-podstrony-raport/*
!/kasiadent-podstrony-raport/index.html
!/kasiadent-podstrony-raport/assets/
!/kasiadent-podstrony-raport/narzedzia/
/kasiadent-podstrony-raport/narzedzia/*
!/kasiadent-podstrony-raport/narzedzia/aktualizuj-cennik.py
!/kasiadent-podstrony-raport/narzedzia/buduj-blog-pw.py
!/kasiadent-podstrony-raport/narzedzia/buduj-cennik.py
!/kasiadent-podstrony-raport/narzedzia/buduj-en.py
!/kasiadent-podstrony-raport/narzedzia/buduj-o-mnie.py
!/kasiadent-podstrony-raport/narzedzia/buduj-polityka.py
!/kasiadent-podstrony-raport/narzedzia/buduj-witryne-produkcja.py
!/kasiadent-podstrony-raport/narzedzia/buduj-witryne.py
!/kasiadent-podstrony-raport/narzedzia/generuj.py
!/kasiadent-podstrony-raport/narzedzia/kontrola-en.py
!/kasiadent-podstrony-raport/narzedzia/test_aktualizuj_cennik.py
!/kasiadent-podstrony-raport/narzedzia/twarde-spacje.py
!/kasiadent-podstrony-raport/narzedzia/uslugi.json
!/kasiadent-podstrony-raport/narzedzia/webp-hero.cjs
!/kasiadent-podstrony-raport/narzedzia/szablony/
!/kasiadent-podstrony-raport/narzedzia/zaakceptowane-wersje/
!/kasiadent-podstrony-raport/narzedzia/zrodla-lokalne/
__pycache__/
```
