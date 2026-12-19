# Kopia zapasowa i odtworzenie projektu (P4.1)

Stan na 19.12.2026. **Procedura nie została jeszcze wykonana** – kopiowanie i próba odtworzenia wymagają zgody właściciela.

## 1. Co jest w `C:\Kuguar\Strona`
11,0 GB, 185 103 pliki; brak dowiązań i ścieżek ≥ 260 znaków.

| Katalog | Rozmiar | Co to jest | Git |
|---|---|---|---|
| `kasiadent-witryna` | 7,0 GB (157 tys. plików) | wydania, kandydaci, wyniki prób | nie |
| `logo` | 1,5 GB, z czego 1,36 GB to instalator `.exe` w `logo\proby` | logo i próby | nie (logo także w repo) |
| `kasiadent-narzedzia` | 1,4 GB | PHP, Node, przeglądarki testowe, instalatory | nie |
| `kasiadent-podstrony-raport` | 476 MB (327 MB zrzutów) | **generator strony** | **nie** |
| `kasiadent-prototypy` | 163 MB | **źródła układu, stylów i zdjęć** | **nie** |
| `kasiadent-ulotka` | 128 MB | ulotka A5 (osobny, zakończony projekt) | nie |
| `kasiadent` | 125 MB | repozytorium | tak (GitHub) |
| `zdjecia-o-mnie-nowe` | 76 MB | oryginały zdjęć | nie |
| pozostałe (`analiza-*`, `korekta-zdjec`, `prototyp-d-raport` i in.) | ok. 120 MB | historia prac | nie |

## 2. Zależności

### Spoza katalogu (trzeba je mieć na nowym komputerze)
| Co | Wersja dziś | Uwagi |
|---|---|---|
| Windows 11 z klientem OpenSSH | 10.0.26300, ssh 9.5 | |
| Git for Windows (bash, tar, sha256sum, curl) | 2.56.1 | |
| Python | 3.13.17 | baza środowiska `venv-pillow`, które nie jest przenośne |
| Pillow | 13.0.0 | dokładnie ta wersja – od niej zależą sumy obrazów |
| GitHub CLI i logowanie do GitHub | | do PR |
| Klucz SSH do Hostido i wpis `hostido` w `~/.ssh/config`; klucz w agencie Windows | | **nie kopiować – na nowym komputerze wygenerować nowy** i dodać w DirectAdmin |
| Hasła: GitHub, Hostido/DirectAdmin, AfterMarket, Gmail gabinetu | | w menedżerze haseł właściciela, nie w plikach |
| Pamięć Claude Code (`~\.claude\projects\C--Kuguar-Strona-kasiadent\memory`, 60 KB) | | opcjonalnie; wiedzę projektową zawiera `docs/` |

### W katalogu
PHP 8.3.37 (próby), Composer 2.11.3, PHPMailer 7.4.1 (`backend/vendor`, poza Git). Node 22.23.5, Playwright, Lighthouse, axe, Apache, vnu, Ghostscript – tylko do testów i ulotki, nie do budowy strony. Wersje i źródła: `kasiadent-narzedzia\WERSJE.md`.

### Zależność ścieżek
Generator i `buduj-kandydata.sh` wyznaczają katalogi względem siebie. Stare skrypty testów wizualnych mają wpisane na sztywno ścieżki z poprzedniego komputera – do budowy i publikacji nie są potrzebne. Instrukcje właściciela używają `C:\Kuguar\Strona`, więc odtwarzaj w to samo miejsce.

## 3. Dane poufne w katalogu
Przeszukane po nazwach i wzorcach, bez wypisywania wartości.

| Rodzaj | Gdzie | Ocena |
|---|---|---|
| Wiadomość e-mail z adresami | `kasiadent-raport-dkim\proba.eml` | poufne; nie kopiować albo usunąć po zgodzie |
| Wizerunek osób | zdjęcia w `zdjecia-o-mnie-nowe`, `korekta-zdjec`, `prototypy` | dane osobowe |
| Nazwisko ukryte trybem D-303 | źródła stron „O mnie”, dokumenty | nie publikować |
| Dokumenty PDF (cennik źródłowy, ulotka, załączniki dla prawnika) | katalog główny, `ulotka`, `witryna\zalaczniki-prawnik-*` | wewnętrzne |
| Wpisy haseł w plikach PHP | tylko w przykładach i atrapach testów (`backend`, `witryna\proba-*`, `etap-b-*`, `przeglad-72-*`) | wartości testowe (ocena po położeniu plików, bez odczytu) |
| Bazy `.sqlite`, certyfikaty `.pem` | próby testowe, zestawy CA | bez danych osobowych z produkcji |

Hasło produkcyjne SMTP było wpisywane wyłącznie na serwerze.

**Szyfrowanie:** kopia powinna być zaszyfrowana. Windows 11 Home nie tworzy dysków BitLocker. Propozycja: kontener VeraCrypt na dysku zewnętrznym (instalacja wymaga zgody). Hasło do kontenera trzymaj w menedżerze haseł, nie na tym dysku.

## 4. Warianty

| | A. Pełna | B. Minimalna |
|---|---|---|
| Zawartość | cały `C:\Kuguar\Strona` | lista poniżej |
| Rozmiar | 11 GB | ok. 0,7 GB |
| Plików | 185 tys. | ok. 10–15 tys. (szacunek) |
| Ryzyko pominięcia czegoś | brak (w obrębie katalogu) | jest, dopóki nie przejdzie próba odtworzenia |

**Zalecenie:** pierwsza kopia **pełna** (nic nie zginie), potem **minimalna** po każdej zmianie strony – dopiero gdy próba odtworzenia z minimalnej da tę samą sumę wydania.

### Zawartość wariantu B
- `kasiadent` (z `.git` i `backend\vendor`, bez `backend\tests\tmp`)
- `kasiadent-prototypy`
- `kasiadent-podstrony-raport`: `narzedzia`, `assets`, `index.html`, pliki `*.md`
- `kasiadent-witryna`: `cennik-main-a0f008b` (obraz udostępniania), `wydanie-koncowe-20261216`, `kandydat-publikacja-2026-12-18-181032\wydanie` i `\opt`
- `kasiadent-narzedzia`: `WERSJE.md`, `php-8.3.37-nts-x64`, `composer-2.11.3`
- `logo` bez `proby`, `szyld_wewn`, `zdjecia-o-mnie-nowe`, `kasiadent-korekta-zdjec`, `kasiadent-ulotka`, PDF cennika z katalogu głównego

## 5. Wykonanie (PowerShell; `E:` = otwarty kontener)
Każda kopia do **nowego** katalogu z datą. Bez `/MIR` i `/PURGE` – nic nie jest kasowane. Przed kopią zamknij edytory i serwery testowe.

```powershell
robocopy C:\Kuguar\Strona E:\kopia-2026-12-19\Strona /E /XJ /R:1 /W:1 /NP /NFL /NDL /LOG:E:\kopia-2026-12-19-robocopy.txt
```

Kod wyjścia robocopy 0–7 oznacza powodzenie, 8 i więcej – błąd. Wariant B: osobne polecenia dla pozycji z listy; skrypt przygotuję po wyborze wariantu i sprawdzę na próbie odtworzenia.

Ile kopii: trzymaj 3 ostatnie (ok. 35 GB dla pełnych). Potrzebne miejsce: **co najmniej 64 GB, zalecany dysk 128 GB lub większy**. Kiedy: po każdej publikacji i raz na kwartał. Dysk odłączaj po kopii i trzymaj poza biurkiem z komputerem.

## 6. Sprawdzenie integralności
```powershell
python C:\Kuguar\Strona\kasiadent\wydanie\kopia_sumy.py spisz C:\Kuguar\Strona E:\kopia-2026-12-19.sha256
```
```powershell
python C:\Kuguar\Strona\kasiadent\wydanie\kopia_sumy.py sprawdz E:\kopia-2026-12-19\Strona E:\kopia-2026-12-19.sha256
```
Ma być: `brakuje: 0`, `dodatkowe: 0`, `zmienione: 0`, `nieczytelnych: 0`. To drugie polecenie powtórz co kwartał na starszej kopii (wykrywa uszkodzenia dysku).

## 7. Odtworzenie na nowym komputerze
1. Zainstaluj Git for Windows, Python 3.13 i GitHub CLI.
2. Otwórz kontener i skopiuj `Strona` do `C:\Kuguar\Strona`; sprawdź sumy (punkt 6).
3. Środowisko obrazów. W wariancie B katalogu nie ma. W wariancie A skopiowany folder `venv-pillow` może nie działać – zmień mu najpierw nazwę (np. `venv-pillow-stary`), potem utwórz nowy:
```powershell
python -m venv C:\Kuguar\Strona\kasiadent-narzedzia\venv-pillow
```
```powershell
C:\Kuguar\Strona\kasiadent-narzedzia\venv-pillow\Scripts\python.exe -m pip install pillow==13.0.0
```
4. `gh auth login`; w `kasiadent`: `git fetch` i porównanie z `origin/main`.
5. **Próba rozstrzygająca** (Git Bash, nic nie wysyła): `bash wydanie/prod/buduj-kandydata.sh 2026-12-18`. Dla wydania z 18.12 suma musi być `c6439ca1effc902700068f2c9fbfb744ed38ad586c3260052b043f3e4d646cea`.
6. Testy: `python -m unittest discover -s wydanie -p "test_*.py"`.
7. Dopiero gdy potrzebna publikacja: nowy klucz SSH, wpis `hostido` w `~/.ssh/config`, klucz publiczny dodany w DirectAdmin.
