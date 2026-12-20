# Kopia zapasowa i odtworzenie projektu

Stan na 20.12.2026. Układ projektu i oba repozytoria: `PROPOZYCJA_STRUKTURY.md`.

## 1. Co chronić
| Zasób w `C:\Kuguar\Strona` | Jest na GitHubie | Uwagi |
|---|---|---|
| `kasiadent` | tak (`jdostatni/kasiadent`, publiczne) | poza Gitem: `backend\vendor` (PHPMailer 7.4.1) |
| `kasiadent-zrodla-witryny`, część `kasiadent-podstrony-raport`, `kasiadent-zrodla.git` | prywatne `jdostatni/kasiadent-zrodla` | źródła i generator |
| `kasiadent-narzedzia` | nie | do budowy: `venv-pillow`, `venv`, `node`, `npm`, `php-8.3.37-nts-x64` |
| `kasiadent-witryna`, `logo`, zdjęcia, `kasiadent-ulotka`, pozostałe | nie | wydanie, dzienniki, materiały źródłowe |

Zestaw do budowy i cennika da się odtworzyć z obu repozytoriów i narzędzi. Reszta istnieje tylko na komputerze i w kopiach.

## 2. Czego nie kopiować
Foldery `_do-usuniecia-*` i worktree `kasiadent-wt-*` **bezpośrednio w `C:\Kuguar\Strona`** oraz kandydaci z prób (`kasiadent-witryna\kandydat-*` inni niż wdrożony, punkt 2 w `UTRZYMANIE.md`). Foldery o takich nazwach w głębi (np. `kasiadent\.git\worktrees\…`) zostają w kopii.

## 3. Wykonanie (PowerShell)
Kolejność: **spis źródła → kopia do nowego katalogu → porównanie**. Od spisu do końca kopiowania nikt nie zmienia projektu (żadna sesja Claude Code, `git` ani budowa). Nie dogrywaj do starej kopii i nie wybieraj w Eksploratorze „Pomiń”. Na dysku zewnętrznym działaj tylko w katalogach kopii projektu (`CLAUDE.md`, punkt 12).

Każda kopia ma nową nazwę z datą i akceptację właściciela. **Następna: ok. 27.12.2026** (D-342), nie po każdej zmianie.

Opcje `--pomin` muszą być takie same w obu poleceniach. Dopisz do nich aktualnych kandydatów z prób, np. `--pomin "kasiadent-witryna/kandydat-publikacja-2026-12-18-185618"`. Nie używaj ręcznego `robocopy /XD` z samą nazwą folderu.

```powershell
$cel = 'D:\Praca_Jacek\Kuguar-kopia-2026-12-27'; if (Test-Path $cel) { throw 'katalog istnieje' }; New-Item -ItemType Directory $cel
```
```powershell
python C:\Kuguar\Strona\kasiadent\wydanie\kopia_sumy.py spisz C:\Kuguar\Strona "$cel\spis-zrodla.sha256" --pomin "_do-usuniecia-*" --pomin "kasiadent-wt-*"
```
```powershell
python C:\Kuguar\Strona\kasiadent\wydanie\kopia_sumy.py kopiuj C:\Kuguar\Strona "$cel\Strona" "$cel\robocopy.txt" --pomin "_do-usuniecia-*" --pomin "kasiadent-wt-*"
```
```powershell
python C:\Kuguar\Strona\kasiadent\wydanie\kopia_sumy.py sprawdz "$cel\Strona" "$cel\spis-zrodla.sha256"
```
Kopia jest przyjęta tylko przy `brakuje: 0`, `dodatkowe: 0`, `zmienione: 0`, `nieczytelnych: 0`. Na dysk USB ok. 1,1 GB zapisuje się ok. 8 min. Dalej: po każdej publikacji i raz na kwartał; starszą kopię co kwartał sprawdź tym samym spisem.

Właściciel zrezygnował z szyfrowania (D-339).

## 4. Odtworzenie
Na nowym komputerze zainstaluj: Git for Windows, Python 3.13, GitHub CLI (`gh auth login`). Odtwarzaj zawsze do `C:\Kuguar\Strona`.

**A. Z kopii** (pełny projekt): skopiuj `Strona` z kopii do `C:\Kuguar\Strona` i sprawdź ją spisem.

**B. Z repozytoriów** (źródła, generator, strona; narzędzia z kopii). W pustym `C:\Kuguar\Strona`, najpierw źródła:
```powershell
git clone --bare https://github.com/jdostatni/kasiadent-zrodla.git C:\Kuguar\Strona\kasiadent-zrodla.git
```
```powershell
$g='--git-dir=C:\Kuguar\Strona\kasiadent-zrodla.git'; git $g config core.bare false; git $g config core.worktree C:/Kuguar/Strona; git $g config core.autocrlf false; git $g config remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*'; git $g checkout -f main
```
```powershell
git clone https://github.com/jdostatni/kasiadent.git C:\Kuguar\Strona\kasiadent
```
Potem skopiuj z kopii `kasiadent-narzedzia` i `kasiadent\backend\vendor`. `checkout -f` nadpisuje pliki – tylko do pustego katalogu.

**Po A lub B:**
- `venv-pillow` nie jest przenośny. Gdy nie działa, zmień mu nazwę i utwórz nowy: `python -m venv C:\Kuguar\Strona\kasiadent-narzedzia\venv-pillow`, potem `…\venv-pillow\Scripts\python.exe -m pip install pillow==13.0.0`. `venv` zostaw bez zmian.
- Próba rozstrzygająca (Git Bash w `kasiadent`): `bash wydanie/prod/buduj-kandydata.sh 2026-12-18`. Dla wydania z 18.12 suma to `c6439ca1effc902700068f2c9fbfb744ed38ad586c3260052b043f3e4d646cea`.
- Testy: `python -m unittest discover -s wydanie -p "test_*.py"`; cennik: `python -B test_aktualizuj_cennik.py` w `kasiadent-podstrony-raport\narzedzia`.
- Publikacja: nowy klucz SSH (nie kopiować starego), wpis `hostido` w `~/.ssh/config`, klucz publiczny w DirectAdmin. Hasła są w menedżerze haseł właściciela, nie w plikach.
- Gdy brakuje pliku, zajrzyj do historii antywirusa (19.12 w katalogu próbnym zniknął `backend/tests/run.php` w trakcie testów PHP, najpewniej przez Norton 360). Nie zmieniaj ustawień antywirusa bez decyzji właściciela.

## 5. Wykonane sprawdzenia (19–20.12.2026)
| Co | Wynik |
|---|---|
| **Trzecia kopia – obowiązująca** `D:\Praca_Jacek\Kuguar-kopia-2026-12-19-3\Strona` (20.12) | 22 283 pliki zgodne; brakujące, dodatkowe, zmienione, nieczytelne: 0 (po uzupełnieniu 8 plików, niżej) |
| Druga kopia `D:\Praca_Jacek\Kuguar-kopia-2026-12-19-2\Strona` | 21 766 plików zgodnych, 0 różnic; sprzed zmiany nazwy źródeł |
| Pierwsza kopia `D:\Praca_Jacek\Kuguar\Strona` | zachowana; repozytorium w niej nieaktualne |
| Odtworzenie z obu repozytoriów (źródła z lokalnego, strona z GitHuba) i narzędzi | suma wydania zgodna; Python 88 (1 pominięty); cennik 8/8 |

**Uzupełnienie trzeciej kopii:** pierwsze porównanie dało 8 braków – metadane worktree w `kasiadent\.git`, pominięte przez `robocopy /XD` z samą nazwą. Po potwierdzeniu, że te 8 plików w źródle zgadza się ze spisem, dograno je bez nadpisywania i sprawdzono całą kopię od nowa. Od tej pory kopiuje `kopia_sumy.py kopiuj` (test regresyjny w `test_kopia_sumy.py`).

Trzecia kopia zawiera repozytorium źródeł (`00ccc7f`) i gałąź PR #89 z chwili kopiowania (`c81ce49`); późniejsze zapisy tej gałęzi są na GitHubie. Próby na drugim komputerze nie było.
