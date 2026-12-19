# Kopia zapasowa i odtworzenie projektu (P4.1)

Stan na 19.12.2026. **Procedura nie została jeszcze wykonana** – kopiowanie i próba odtworzenia wymagają zgody właściciela.

## 1. Co jest w `C:\Kuguar\Strona`
Po porządkach z 19.12.2026: ok. **1,1 GB, ok. 20 tys. plików** (przed: 11,0 GB, 185 tys.). Odłożone pliki (`_do-usuniecia-*`, ok. 9,8 GB) **nie wchodzą do kopii**.

| Katalog | Rozmiar | Co to jest | Git |
|---|---|---|---|
| `kasiadent-narzedzia` | 490 MB | Python, Node, PHP, Composer, Ghostscript | nie |
| `kasiadent-ulotka` | 128 MB | ulotka A5 | nie |
| `kasiadent-prototypy` | 118 MB | **źródła układu, stylów i zdjęć** | **nie** |
| `logo` | 104 MB | logo i próby | częściowo |
| `kasiadent-witryna` | ok. 75 MB | wdrożone wydanie, dzienniki, obraz udostępniania | nie |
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

**Szyfrowanie:** kopia powinna być zaszyfrowana. Windows 11 Home nie tworzy dysków BitLocker. Propozycja: kontener VeraCrypt na dysku zewnętrznym (instalacja wymaga zgody). Hasło do kontenera trzymaj w menedżerze haseł, nie na tym dysku.

## 4. Jeden wariant: pełna kopia
Po porządkach pełna i minimalna różnią się niewiele, więc kopiujemy całość bez folderów `_do-usuniecia-*`.

## 5. Wykonanie (PowerShell; `E:` = otwarty kontener)
Każda kopia do **nowego** katalogu z datą. Bez `/MIR` i `/PURGE` – nic nie jest kasowane.

```powershell
robocopy C:\Kuguar\Strona E:\kopia-2026-12-19\Strona /E /XJ /XD "C:\Kuguar\Strona\_do-usuniecia-2026-12-19" "C:\Kuguar\Strona\_do-usuniecia-2026-12-19-b" "C:\Kuguar\Strona\_do-usuniecia-2026-12-19-c" /R:1 /W:1 /NP /NFL /NDL /LOG:E:\kopia-2026-12-19-robocopy.txt
```

Kod wyjścia robocopy 0–7 oznacza powodzenie, 8 i więcej – błąd. Ile kopii: 3 ostatnie (ok. 4 GB) – wystarczy dysk lub pendrive **16 GB**. Kiedy: po każdej publikacji i raz na kwartał. Dopóki foldery `_do-usuniecia-*` istnieją, spis z punktu 6 rób ze skopiowanego katalogu, nie ze źródła.

## 6. Sprawdzenie integralności
```powershell
python C:\Kuguar\Strona\kasiadent\wydanie\kopia_sumy.py spisz E:\kopia-2026-12-19\Strona E:\kopia-2026-12-19.sha256
```
```powershell
python C:\Kuguar\Strona\kasiadent\wydanie\kopia_sumy.py sprawdz E:\kopia-2026-12-19\Strona E:\kopia-2026-12-19.sha256
```
Ma być: `brakuje: 0`, `dodatkowe: 0`, `zmienione: 0`, `nieczytelnych: 0`. To drugie polecenie powtórz co kwartał na starszej kopii (wykrywa uszkodzenia dysku).

## 7. Odtworzenie na nowym komputerze
1. Zainstaluj Git for Windows, Python 3.13 i GitHub CLI.
2. Otwórz kontener i skopiuj `Strona` do `C:\Kuguar\Strona`; sprawdź sumy (punkt 6).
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
