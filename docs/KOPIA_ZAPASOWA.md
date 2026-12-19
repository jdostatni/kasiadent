# Kopia zapasowa i odtworzenie projektu (P4.1)

Stan na 19.12.2026. Pierwsza kopia na dysku zewnętrznym została sprawdzona (punkt 8), a próba odtworzenia na tym samym komputerze dała sumę wydania `c6439ca1…cea`. Próby na drugim komputerze nie było.

## 1. Co jest w `C:\Kuguar\Strona`
Po porządkach z 19.12.2026: ok. **1,1 GB, ok. 20 tys. plików** (przed: 11,0 GB, 185 tys.). Odłożone pliki (`_do-usuniecia-*`, ok. 9,8 GB) **nie wchodzą do kopii**.

| Katalog | Rozmiar | Co to jest | Git |
|---|---|---|---|
| `kasiadent-narzedzia` | 490 MB | Python, Node, PHP, Composer, Ghostscript | nie |
| `kasiadent-ulotka` | 128 MB | ulotka A5 | nie |
| `kasiadent-zrodla-witryny` | 118 MB | **źródła układu, stylów, zdjęć i obraz udostępniania** | **nie** (propozycja: prywatne repozytorium) |
| `logo` | 104 MB | logo i próby | częściowo |
| `kasiadent-witryna` | ok. 75 MB | wdrożone wydanie, dzienniki | nie |
| `kasiadent` | 76 MB | repozytorium | tak |
| `zdjecia-o-mnie-nowe`, `korekta-zdjec` | 111 MB | zdjęcia | nie |
| `kasiadent-podstrony-raport` | 20 MB | **generator strony** | **nie** |

Każda budowa dodaje ok. 190 MB w `kasiadent-witryna`.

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

### W katalogu (potrzebne do budowy)
`venv-pillow` (Pillow 13.0.0), `venv\Lib\site-packages` (fonttools 4.65.0), Node 22.23.5 z `npm\node_modules` (oxc-parser 0.152.0), PHP 8.3.37, PHPMailer 7.4.1 (`backend\vendor`, poza Git). Narzędzia testowe: `docs/NARZEDZIA_TESTOWE.md`.

### Zależność ścieżek
Generator i `buduj-kandydata.sh` wyznaczają katalogi względem siebie. Instrukcje właściciela używają `C:\Kuguar\Strona`, więc odtwarzaj w to samo miejsce.

## 3. Dane poufne w katalogu
Przeszukane po nazwach i wzorcach, bez wypisywania wartości (stan przed porządkami; część wskazanych katalogów jest teraz w `_do-usuniecia-*`).

| Rodzaj | Gdzie | Ocena |
|---|---|---|
| Wiadomość e-mail z adresami | `kasiadent-raport-dkim\proba.eml` | poufne; nie kopiować albo usunąć po zgodzie |
| Wizerunek osób | zdjęcia w `zdjecia-o-mnie-nowe`, `korekta-zdjec`, `prototypy` | dane osobowe |
| Nazwisko ukryte trybem D-303 | źródła stron „O mnie”, dokumenty | nie publikować |
| Dokumenty PDF (cennik źródłowy, ulotka, załączniki dla prawnika) | katalog główny, `ulotka`, `witryna\zalaczniki-prawnik-*` | wewnętrzne |
| Wpisy haseł w plikach PHP | tylko w przykładach i atrapach testów (`backend`, `witryna\proba-*`, `etap-b-*`, `przeglad-72-*`) | wartości testowe (ocena po położeniu plików, bez odczytu) |
| Bazy `.sqlite`, certyfikaty `.pem` | próby testowe, zestawy CA | bez danych osobowych z produkcji |

Hasło produkcyjne SMTP było wpisywane wyłącznie na serwerze.

**Szyfrowanie:** właściciel zrezygnował z szyfrowania kopii (D-339). Nośnik z kopią przechowuj jak dokumenty wewnętrzne.

## 4. Jeden wariant: pełna kopia
Po porządkach pełna i minimalna różnią się niewiele, więc kopiujemy całość bez folderów `_do-usuniecia-*`.

## 5. Wykonanie (PowerShell; `E:` = dysk zewnętrzny)
Kolejność jest ważna: **najpierw spis źródła, potem kopia, na końcu porównanie kopii ze spisem**. Spis zrobiony z kopii pokazuje tylko, czy kopia nie zmieniła się później, a nie czy jest pełna.

Od spisu do końca kopiowania nie zmieniaj niczego w projekcie (bez pracy w Claude Code, `git` i budowania). Każda kopia trafia do **nowego** katalogu. Jeżeli taki już istnieje, wybierz inną nazwę. Nie dogrywaj plików do starej kopii i nie wybieraj w Eksploratorze „Pomiń” – powstaje mieszanka starych i nowych plików.

1. Spis źródła (bez folderów `_do-usuniecia-*`):
```powershell
python C:\Kuguar\Strona\kasiadent\wydanie\kopia_sumy.py spisz C:\Kuguar\Strona E:\kopia-2026-12-19.sha256 --pomin "_do-usuniecia-*"
```
2. Sprawdzenie, że katalog kopii jest nowy (ma być `False`):
```powershell
Test-Path E:\kopia-2026-12-19
```
3. Kopia (bez `/MIR` i `/PURGE` – nic nie jest kasowane). Kod wyjścia 0–7 to powodzenie, 8 i więcej – błąd:
```powershell
robocopy C:\Kuguar\Strona E:\kopia-2026-12-19\Strona /E /XJ /XD "_do-usuniecia-*" /R:1 /W:1 /NP /NFL /NDL /LOG:E:\kopia-2026-12-19-robocopy.txt
```

Ile kopii: 3 ostatnie (ok. 4 GB) – wystarczy dysk lub pendrive **16 GB**. Kiedy: po każdej publikacji i raz na kwartał.

## 6. Sprawdzenie integralności
Porównanie kopii ze spisem źródła z punktu 5:
```powershell
python C:\Kuguar\Strona\kasiadent\wydanie\kopia_sumy.py sprawdz E:\kopia-2026-12-19\Strona E:\kopia-2026-12-19.sha256
```
Ma być: `brakuje: 0`, `dodatkowe: 0`, `zmienione: 0`, `nieczytelnych: 0`. Inny wynik = kopia niezaliczona: zrób nowy spis i nową kopię w nowym katalogu. To samo polecenie powtórz co kwartał na starszej kopii (wykrywa uszkodzenia dysku).

## 7. Odtworzenie na nowym komputerze
1. Zainstaluj Git for Windows, Python 3.13 i GitHub CLI.
2. Skopiuj `Strona` z kopii do `C:\Kuguar\Strona` i sprawdź ją spisem (punkt 6). Jeżeli brakuje pliku albo nie da się go utworzyć, zajrzyj do historii antywirusa (19.12 w odtworzonym katalogu zniknął `backend/tests/run.php` w trakcie testów PHP, najpewniej przez Norton 360).
3. Środowisko obrazów: skopiowany `venv-pillow` może nie działać – zmień mu nazwę (np. `venv-pillow-stary`) i utwórz nowy. Katalog `venv` zostaw bez zmian (czytane są tylko jego biblioteki).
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

## 8. Weryfikacja pierwszej kopii (19.12.2026)
| Sprawdzenie | Wynik |
|---|---|
| Pliki źródła (bez `_do-usuniecia-*`) w kopii | 21 754: brakuje 0, nieczytelnych 0 |
| Poza repozytorium `kasiadent` | identyczne (SHA-256) |
| Repozytorium `kasiadent` w kopii | **nieaktualne**: 23 pliki w starszej wersji i 2196 dodatkowych plików z prób (`backend/tests/tmp`); aktualna historia jest na GitHubie |
| `git fsck` w kopii | bez błędów |
| Budowa PL + EN z odtworzonej kopii | suma `c6439ca1…cea` zgodna |
| Testy w odtworzonej kopii | Python: 87 uruchomionych, 0 błędów, 1 pominięty; PHP: nieukończone (zob. punkt 7) |

Porównanie zrobiono ze spisem źródła wykonanym **po** kopiowaniu, bo spisu sprzed kopiowania nie odnaleziono. Następną kopię zrób już według punktu 5.

## 9. Druga kopia (19.12.2026) – obowiązująca
`D:\Praca_Jacek\Kuguar-kopia-2026-12-19-2\Strona` (spis źródła i dziennik obok). Wykonana według punktu 5: 21 766 plików zgodnych, 0 brakujących, dodatkowych, zmienionych i nieczytelnych. Zapis na dysk USB trwał ok. 8 min.

Kopia powstała **przed** zmianą nazwy na `kasiadent-zrodla-witryny` i przed przywróceniem `podstrony-test`. Zrób następną po scaleniu tych zmian, a foldery `_do-usuniecia-*` usuwaj dopiero po niej.
