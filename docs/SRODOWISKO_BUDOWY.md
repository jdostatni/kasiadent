# Środowisko budowy wydania i generatory

Stan z 30.12.2026. Instrukcja odtworzenia budowy na nowym komputerze (Windows, Git Bash). Nic tu nie publikuje.

## 1. Układ katalogów (obok siebie, np. `C:\Kuguar\Strona`)
| Katalog | Źródło |
|---|---|
| `kasiadent/` | `git clone https://github.com/jdostatni/kasiadent.git` (publiczne) |
| `kasiadent-zrodla-witryny/`, `kasiadent-podstrony-raport/` | repozytorium prywatne `jdostatni/kasiadent-zrodla`, patrz niżej |
| `kasiadent-narzedzia/` | narzędzia lokalne (punkt 2), poza Gitem; można wskazać inne położenie zmienną `KD_NARZEDZIA` |
| `kasiadent-witryna/` | wyniki budowy (tworzony automatycznie) |

Źródła, w katalogu nadrzędnym **bez** tych dwóch folderów:

    git clone --bare https://github.com/jdostatni/kasiadent-zrodla.git kasiadent-zrodla.git
    git --git-dir=kasiadent-zrodla.git --work-tree=. checkout main

W katalogu nadrzędnym nigdy `git clean`, `reset --hard` ani `checkout -f` dla repozytorium źródeł (D-340).

## 2. Narzędzia i wersje
| Narzędzie | Wersja | Do czego | Gdzie |
|---|---|---|---|
| Git dla Windows (z Git Bash) | 2.56.1 | skrypty budowy | systemowo |
| Python | 3.13.17 (`python` w PATH) | generatory i budowa (biblioteka standardowa) | systemowo |
| Pillow | 13.0.0 | optymalizacja obrazów | `kasiadent-narzedzia/venv-pillow` |
| fontTools | 4.65.0 | czcionki WOFF2 | `kasiadent-narzedzia/venv/Lib/site-packages` |
| Node.js | 22.23.5 (win-x64, przenośny) | kompresja Brotli, parser JS | `kasiadent-narzedzia/node/node-v22.23.5-win-x64` |
| oxc-parser | 0.152.0 | usuwanie komentarzy z JS | `kasiadent-narzedzia/npm/node_modules` |
| PHP NTS x64 | 8.3.37 | usuwanie komentarzy z PHP, testy formularza | `kasiadent-narzedzia/php-8.3.37-nts-x64` |

Testy przeglądarkowe (nie są potrzebne do budowy): playwright-core 1.64.1. Pełna lista z sumami kontrolnymi pobrań: `kasiadent-narzedzia/WERSJE.md`.

Odtworzenie (instalacja wymaga zgody właściciela), w `kasiadent-narzedzia`:

    python -m venv venv-pillow
    venv-pillow/Scripts/python.exe -m pip install pillow==13.0.0
    python -m pip install --target venv/Lib/site-packages fonttools==4.65.0

Node i PHP: archiwa przenośne z nodejs.org i windows.php.net (sprawdzić SHA-256), rozpakowane do folderów z tabeli; następnie w `npm`: `npm install --save-exact oxc-parser@0.152.0`.

Uwaga: istniejące `venv/` samo się nie uruchamia (usunięty Python 3.10); używany jest wyłącznie jego katalog `site-packages`.

## 3. Budowa i kontrole
W `kasiadent/`:

    bash wydanie/prod/buduj-kandydata.sh 2026-12-18

Data `2026-12-18` – patrz `docs/UTRZYMANIE.md`. Wydanie z niezmienionych źródeł ma tę samą sumę manifestu co produkcja
(30.12.2026: `6925edf947e7ff49ffce2e6a1d74a0b4903d0f6260a74fbde76d59fac781d744`).

Zgodność generatorów (w `kasiadent-podstrony-raport/narzedzia`, tylko odczyt):

    ../../kasiadent-narzedzia/venv-pillow/Scripts/python.exe -I kontrola-generatorow.py

Oczekiwane: `zgodne: 33 z 33 stron z generatorów; polityka PL: zgodna`, `OK`. Porównanie jest bajtowe, bez tolerowanych różnic.

## 4. Status stron źródłowych (`kasiadent-zrodla-witryny/podstrony/`)
| Strony | Utrzymanie |
|---|---|
| usługi PL i EN, zbiorcze | `generuj.py` |
| Cennik PL i EN | `aktualizuj-cennik.py` |
| O mnie PL | `buduj-o-mnie.py` |
| Blog, Pierwsza wizyta PL | `buduj-blog-pw.py` |
| strony EN (poza usługami) i `kontakt-formularz-en.js` | `buduj-en.py` |
| **Kontakt PL** | **ręcznie**; `buduj-kontakt.py` i `buduj-kontakt-p3.py` wycofane (kończą się od razu komunikatem) |
| **strona główna PL** | **ręcznie** (bez generatora) |

Polityka prywatności PL i strony 404 powstają przy budowie wydania.

Kontakt EN powstaje przez tłumaczenie Kontaktu PL: po zmianie tekstu w `kontakt.html` trzeba uzupełnić tabelę `KONTAKT` w `buduj-en.py`.
Zatwierdzone strony PL mają przy przełączniku EN atrybut `data-proto-etap` (usuwany w wydaniu) – generatory go odtwarzają.

## 5. Blokady sum i aktualizacje
Każda z 35 stron w `podstrony/` ma w `uslugi.json` blokadę SHA-256. Budowa wydania odmawia, gdy strona różni się od blokady
albo nie ma blokady. Blokadę zmienia się tylko po akceptacji właściciela (numer decyzji `D-nnn`).

Kolejność po zaakceptowanej zmianie (w `narzedzia/`, przed commitem w repozytorium źródeł):
1. Zmień **źródło**, nie wynik: Markdown w `kasiadent/content/` lub generator. Strony ręczne (strona główna PL, Kontakt PL) edytuje się wprost.
2. Zbuduj stronę generatorem do nowego katalogu – kopii `podstrony-test/` o nazwie `podstrony-test-<nazwa>` (`--cel`) – i przenieś zatwierdzone pliki do `podstrony/`
   (usługi EN i pozostałe EN: najpierw `generuj.py`, potem `buduj-en.py` z tym samym `--cel`). Po zmianie Kontaktu PL zaktualizuj tabelę `KONTAKT` i Kontakt EN.
3. `python -I aktualizuj-blokady.py` – co różni się od blokad.
4. `python -I aktualizuj-blokady.py --plik podstrony/…` – próba; potem to samo z `--wykonaj --opis "D-nnn …"`.
5. `python -I kontrola-generatorow.py`, budowa kandydata, commit w obu repozytoriach.

Cennik: `aktualizuj-cennik.py` (blokady odnawia sam). Polityka prywatności PL: po zmianie `content/` –
`aktualizuj-blokady.py --plik podstrony-test/polityka-prywatnosci.html`.

Narzędzie odmawia, gdy choć jeden zmieniony plik nie został wymieniony, strona z generatora różni się od jego wyniku
albo brak zatwierdzonej poprzedniej wersji (ostatni commit źródeł lub `zaakceptowane-wersje/`) – dlatego uruchamiaj je przed commitem.
Blokady nie obejmują stron 404 ani wszystkich arkuszy, skryptów i obrazów.

Testy: `python -I test_blokady.py`, `python -I test_aktualizuj_cennik.py` (działają na kopii w `kasiadent-witryna/`).
