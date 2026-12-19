# Kopia zapasowa i odtworzenie projektu

Stan na 19.12.2026. Układ projektu i oba repozytoria: `PROPOZYCJA_STRUKTURY.md`.

## 1. Co chronić
| Zasób w `C:\Kuguar\Strona` | Jest na GitHubie | Uwagi |
|---|---|---|
| `kasiadent` | tak (`jdostatni/kasiadent`, publiczne) | poza Gitem: `backend\vendor` (PHPMailer 7.4.1) |
| `kasiadent-zrodla-witryny`, część `kasiadent-podstrony-raport`, `kasiadent-zrodla.git` | prywatne `jdostatni/kasiadent-zrodla` (po pierwszym wysłaniu) | źródła i generator |
| `kasiadent-narzedzia` | nie | do budowy: `venv-pillow`, `venv`, `node`, `npm`, `php-8.3.37-nts-x64` |
| `kasiadent-witryna`, `logo`, zdjęcia, `kasiadent-ulotka`, pozostałe | nie | wydanie, dzienniki, materiały źródłowe |

Zestaw do budowy i cennika da się odtworzyć z obu repozytoriów i narzędzi. Reszta istnieje tylko na komputerze i w kopiach.

## 2. Czego nie kopiować
Foldery `_do-usuniecia-*`, worktree `kasiadent-wt-*` i kandydaci z prób (`kasiadent-witryna\kandydat-*` inni niż wdrożony, punkt 2 w `UTRZYMANIE.md`).

## 3. Wykonanie (PowerShell)
Kolejność: **spis źródła → kopia do nowego katalogu → porównanie**. Od spisu do końca kopiowania nikt nie zmienia projektu (żadna sesja Claude Code, `git` ani budowa). Nie dogrywaj do starej kopii i nie wybieraj w Eksploratorze „Pomiń”. Na dysku zewnętrznym działaj tylko w katalogach kopii projektu (`CLAUDE.md`, punkt 12).

W przykładzie nowy katalog to `D:\Praca_Jacek\Kuguar-kopia-2026-12-19-3`. Do każdej kolejnej kopii potrzebna jest nowa nazwa i akceptacja właściciela. Dopisz do `--pomin` i `/XD` aktualne katalogi z punktu 2.

```powershell
$cel = 'D:\Praca_Jacek\Kuguar-kopia-2026-12-19-3'; if (Test-Path $cel) { throw 'katalog istnieje' }; New-Item -ItemType Directory $cel
```
```powershell
python C:\Kuguar\Strona\kasiadent\wydanie\kopia_sumy.py spisz C:\Kuguar\Strona "$cel\spis-zrodla.sha256" --pomin "_do-usuniecia-*" --pomin "kasiadent-wt-*"
```
```powershell
robocopy C:\Kuguar\Strona "$cel\Strona" /E /XJ /XD "_do-usuniecia-*" "kasiadent-wt-*" /R:1 /W:1 /NP /NFL /NDL /LOG:"$cel\robocopy.txt"
```
```powershell
python C:\Kuguar\Strona\kasiadent\wydanie\kopia_sumy.py sprawdz "$cel\Strona" "$cel\spis-zrodla.sha256"
```
Kod robocopy 0–7 to powodzenie. Kopia jest przyjęta tylko przy `brakuje: 0`, `dodatkowe: 0`, `zmienione: 0`, `nieczytelnych: 0`. Na dysk USB ok. 1,1 GB zapisuje się ok. 8 min. Kiedy: po każdej publikacji i raz na kwartał; starszą kopię co kwartał sprawdź tym samym spisem.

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

## 5. Wykonane sprawdzenia (19.12.2026)
| Co | Wynik |
|---|---|
| Druga kopia `D:\Praca_Jacek\Kuguar-kopia-2026-12-19-2\Strona` | 21 766 plików zgodnych, 0 różnic; sprzed zmiany nazwy źródeł |
| Pierwsza kopia `D:\Praca_Jacek\Kuguar\Strona` | zachowana; repozytorium w niej nieaktualne |
| Odtworzenie z obu repozytoriów (źródła z lokalnego, strona z GitHuba) i narzędzi | suma wydania zgodna; Python 88 (1 pominięty); cennik 8/8 |

Próby na drugim komputerze nie było.
