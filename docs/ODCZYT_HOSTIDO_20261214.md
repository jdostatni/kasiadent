# Odczyt konta Hostido – 2026-12-14 (D-311)

Jedna sesja: `wdroz-prod.sh rozpoznanie` i `wdroz-prod.sh lista`, oba zakończone kodem 0. Polecenia tylko czytają; na serwerze nic nie zapisano. Wiersz `odczyt D-311` istniał wyłącznie na czas sesji, potem skrypt ponownie odmawiał połączenia. Pełne wyniki są lokalnie, poza repozytorium (`kasiadent-witryna/odczyt-20261214/`).

## Stan konta

| Obszar | Wynik |
|---|---|
| Katalog domeny `kasiadent.pl` | jest: `public_html`, `public_ftp`; bez `private_html`, bez dowiązań |
| Alias `drkasiadent.pl` | bez własnego katalogu; samego wskaźnika skrypt nie odczytuje (stan potwierdzony przez właściciela w panelu) |
| `public_html` | jeden plik `index.html` (strona domyślna); strony gabinetu brak |
| Uprawnienia | katalog domowy 710, `domains` 711, domena 711, `public_html` 755, `~/wydania` 700 |
| PHP | dostępne 8.0–8.6; CLI 8.3.37 z `pdo_sqlite`, `mbstring`, `openssl`, `ctype`, `filter`, `hash` |
| Aplikacja produkcyjna | brak znacznika, konfiguracji i bazy |
| Cron | produkcja 0, `/pre/` 1, inne zadania 2 |
| `~/wydania` | istnieje, ten sam dysk co domena; pozostałości prac na `/pre/`, brak wydań produkcyjnych (Z6 nadal niezatwierdzone) |
| Narzędzia | `flock`, `crontab`, `sha256sum`, `tar`, `find`, `stat`, `readlink` |
| Wolne miejsce | 4,7 TB na systemie plików (nie jest to limit pakietu) |
| Odcisk `public_html` | `1ff3e717ae9e2e27cd27faef4db3ea98d2292c6fd02107045f3ecdae348d5c61` |

## Czego odczyt nie pokazał

- właściciela katalogów domeny (pliki w `~/wydania` należą do konta);
- wersji PHP ustawionej dla WWW domeny ani `open_basedir` – układ z aplikacją poza `public_html` działał na `/pre/`, dla `kasiadent.pl` sprawdzi się po konfiguracji;
- zajętości i limitów pakietu (DirectAdmin);
- treści pozostałych dwóch zadań crona – konfiguracja produkcyjna ich nie zmienia.
