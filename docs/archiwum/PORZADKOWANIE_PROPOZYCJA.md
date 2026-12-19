# Porządkowanie projektu – propozycja (19.12.2026)

**Nic nie zostało usunięte.** Każde usunięcie lub przeniesienie wymaga osobnej zgody właściciela.

## Stan
- PR otwarte przed tym audytem: **0**.
- Gałęzie: 79 lokalnych, 87 zdalnych; poza `origin/content/pl-en-decisions-1-55` (15.11) wszystkie są scalone z `main`. Jedno drzewo robocze, brak stash.
- Niezatwierdzony plik: `backend/tests/atrapa-smtp.php`.
- Zaplanowane zadania w aplikacji: jedno jednorazowe, wyłączone (`kasiadent-pre-cron-24h`).

## Zachować
| Gdzie | Co |
|---|---|
| GitHub | `main`; gałąź `content/pl-en-decisions-1-55` (niescalona – najpierw sprawdzić zawartość) |
| `C:\Kuguar\Strona` | `kasiadent`, `kasiadent-podstrony-raport`, `kasiadent-prototypy`, `kasiadent-narzedzia`, `kasiadent-ulotka`, `logo`, `szyld_wewn`, `zdjecia-o-mnie-nowe` |
| `kasiadent-witryna` | `kandydat-publikacja-2026-12-18-181032` (wdrożone), `wydanie-koncowe-20261216`, `cennik-main-a0f008b` (obraz udostępniania, potrzebny do budowy), dziennik `sesja-publikacja-*` |
| Serwer `~/wydania` | `prod-poprzednie-20261218-…` z `.sha256`, `prod-nowe-…sha256`, najnowsze `aplikacja-nowa-20261216-…` i `aplikacja-poprzednia-20261216-…`, `kopia-20261214-…`, ostatni `crontab-20261216-…` |

## Zarchiwizować (kopia poza komputerem lub jeden folder `archiwum`)
- `kasiadent-analiza-c4`, `-c5`, `-c6`, `kasiadent-korekta-zdjec`, `kasiadent-prototyp-d-raport`, `kasiadent-prototypy-backup-before-hero`.
- W `kasiadent-witryna`: starsze `wydanie-*`, `kandydat-*`, `produkcja-*`, `wykluczenie-*`, zrzuty, `zalaczniki-prawnik-*`, dzienniki `sesja-*`.

## Potencjalnie usunąć po zgodzie
| Gdzie | Co | Uwagi |
|---|---|---|
| Git | scalone gałęzie lokalne i zdalne | historia zostaje w `main` |
| `kasiadent-witryna` | `proba-aplikacja-*`, `proba-publikacja-*`, `proba-daty-*`, `test-wdroz-*`, `testy-*` | wyniki prób na atrapie |
| `kasiadent-witryna` | `kandydat-publikacja-2026-12-19-181100` (nieudana budowa z datą przyszłą), `kandydat-publikacja-2026-12-18-154840` (kopia kontrolna wdrożonego) | |
| `kasiadent-raport-dkim` | `proba.eml` | zawiera adresy; po zakończeniu sprawy DKIM |
| Aplikacja | zadanie `kasiadent-pre-cron-24h` | wykonane |
| Serwer `~/wydania` | `proba-*`, `skrypty-prob`, `sonda-*`, `kd-diagnostyka-*.php`, `ustaw-konfiguracje-*`, starsze `aplikacja-*`, `pre-*`, `poprzednie-20261205-…`, `wycofane-20261205-…`, `konfiguracja-wzor-*`, `konfiguracja-pre-*`, `kasiadent-pre-stary-…`, starsze `crontab-*` | `konfiguracja-*` i `kasiadent-pre-stary` mają wpisy hasła środowiska testowego (wysyłka zablokowana) |
| Serwer | środowisko `/pre/` (`domains/host126812.xce.pl/kasiadent-pre`) i jego cron | decyzja, czy ma zostać jako środowisko testowe |

`backend/tests/atrapa-smtp.php`: rozstrzygnąć, czy dodać do repozytorium, czy usunąć.
