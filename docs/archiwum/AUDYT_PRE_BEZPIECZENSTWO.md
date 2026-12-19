# Przegląd bezpieczeństwa skryptów /pre/ (2026-12-07, PR #47)

Zakres: `wydanie/pre/` (wdrożenie, wycofanie, cron, diagnostyka, kontrola), `wydanie/przedprodukcja.py`, blokada wysyłki w backendzie. Bez połączenia z Hostido; testy serwerowe są w punkcie 7 jako otwarte.

## 1. Cron: awarie i diagnostyka bez danych osobowych
- Cron uruchamia skrypt `~/kasiadent-pre/cron-pre.sh`, a nie bezpośrednio PHP. Skrypt jest generowany przez `cron-wlacz`, a wpis w crontabie oznacza komentarz `# kasiadent-pre`. Przed każdą zmianą zapisywana jest kopia crontabu; wpisy właściciela zostają.
- Blokada `flock -n` (jeśli jest dostępna) zapobiega nakładaniu się uruchomień.
- Błędy (kod ≠ 0 albo wyjście na stderr) trafiają do `dane/cron-bledy.log` (0600). Wpis zawiera czas UTC, kod i komunikat do 300 znaków. Adresy e-mail i IP są w nim maskowane, a sam formularz nie zapisuje danych w komunikatach. Plik powyżej 256 KB przechodzi do `.1`.
- `diagnoza` pokazuje stan crona (`--status`), ostatnie wpisy dziennika błędów (ponownie maskowane), uprawnienia oraz to, czy wpis crona istnieje. `status` zwraca wyłącznie wartości liczbowe i logiczne.

## 2. Wdrażanie i wycofywanie bez niekompletnego /pre/
- Pakiet jest rozpakowywany do katalogu tymczasowego w `~/wydania`, na tym samym systemie plików. Przed podmianą sprawdzane są: odrzucenie dowiązań i plików specjalnych, `sha256sum -c`, kompletność względem manifestu oraz `.htaccess` (hasło na początku, noindex, `SetEnv KD_KORZEN`, brak HSTS i istniejący plik haseł).
- Podmiana to dwie operacje `mv` (stary katalog trafia do `~/wydania/pre-…-CZAS`). Jeśli druga się nie powiedzie, stary katalog wraca na miejsce. Gdy po wgraniu zapytanie bez hasła nie zwraca 401, wykonywane jest automatyczne `strona-przywroc`.
- Aplikacja jest podmieniana element po elemencie (`src`, `bin`, `vendor`) z wycofaniem całości przy błędzie. Wcześniej wykonywane są `php -l` i próba wczytania klasy.
- Konfiguracja nigdy nie jest nadpisywana. Nowa powstaje obok, jest walidowana (tryb test, blokada wysyłki, adres `.invalid`) i dopiero wtedy przenoszona.
- `pre-serwer.sh` jest wysyłany na serwer po usunięciu znaków CR. `.gitattributes` wymusza LF dla `*.sh`, więc checkout na Windows z `core.autocrlf` nie psuje skryptów.
- Skrypty nie usuwają plików: test sprawdza brak `rm`, `rmdir`, `unlink`, `--force` i `find -delete`. Wycofanie to przeniesienie do `~/wydania`.

## 3. Ścieżki, dowiązania, uprawnienia, ochrona /test/
- Katalog domowy jest ustalany przez `pwd -P`. Sprawdzane jest, że `readlink -f` katalogu `public_html` wskazuje na niego samego.
- Dowiązaniem symbolicznym nie może być żaden z elementów: `/pre/`, `~/kasiadent-pre`, `~/wydania`, plik haseł, `config`, `dane`, `dziennik`.
- Cel nigdy nie leży w `/test/`, a aplikacja nigdy w `public_html`. Argumenty poleceń są ograniczone do znaków `[A-Za-z0-9._/-]`. Nazwy kopii są sprawdzane wyrażeniem regularnym.
- `przedprodukcja.py` odrzuca wejście zawierające dowiązania, a archiwum jest rozpakowywane z `--no-same-owner --no-same-permissions`.
- Uprawnienia: strona 755/644, aplikacja 700/600, `umask 077`.
- `/test/` jest tylko odczytywany. Każde polecenie liczy jego odcisk (ścieżki, typy, rozmiary, czasy, uprawnienia) przed i po operacji. Każda zmiana kończy się kodem 8 i komunikatem.

## 4. Testowa konfiguracja SMTP nie może wysłać wiadomości
Zastosowano podwójne zabezpieczenie:
1. Nowa opcja `smtp.zablokowana`. Gdy ma wartość `true`, backend używa `TransportZablokowany`, który nie otwiera żadnego połączenia i zawsze zgłasza błąd wysyłki (503, zatwierdzony komunikat). Opcja jest dopuszczalna tylko w trybie `test`; w trybie `produkcja` konfiguracja jest odrzucana.
2. Host SMTP, nadawca i odbiorca mają domenę `.invalid` (RFC 6761), która nie jest rozwiązywana.

`pre-serwer.sh` po zapisaniu konfiguracji wczytuje ją przez klasę `Konfiguracja` i przerywa, jeśli nie ma trybu test, `zablokowana === true` i adresu `.invalid`. Test backendu sprawdza, że przy nasłuchującym serwerze TCP punkt wejścia zwraca 503, a połączenie nie zostaje przyjęte.

## 5. KD_KORZEN i PHP przez LiteSpeed
- `KD_KORZEN` jest przekazywany przez `SetEnv` w `.htaccess` (`/pre/`). Punkt wejścia odczytuje go przez `getenv()`. Gdy zmienna nie dotrze, PHP szuka aplikacji obok `public_html`, nie znajdzie jej i zwraca 503 bez szczegółów (zamknięcie bezpieczne).
- Tymczasowy `kd-diagnostyka.php` (za hasłem /pre/, `no-store`, `noindex`) zwraca wyłącznie wartości logiczne i wersje. Obejmuje to wersję PHP i SAPI, LiteSpeed, rozszerzenia, `KD_KORZEN` (getenv, `$_SERVER`, `REDIRECT_`), korzeń poza katalogiem WWW, `display_errors`, HTTPS oraz rodzaj i publiczność `REMOTE_ADDR` (bez samego adresu).
- Plik jest włączany poleceniem `diagnostyka-wlacz` i po odczycie przenoszony do `~/wydania` poleceniem `diagnostyka-wylacz`.
- `kontrola-pre.py --diagnostyka` ocenia wynik. Wszystkie punkty wejścia są dodatkowo sprawdzane pod kątem ujawnienia źródła (`<?php` w odpowiedzi), czyli tego, czy PHP jest wykonywany.

## 6. Testy lokalne (2026-12-07, stan końcowy)
| Zestaw | Wynik |
|---|---|
| Backend (`backend/tests/run.php`), w tym nowy test blokady wysyłki | 104/104 |
| `wydanie/test_przedprodukcja.py` (htaccess, HTML, ścieżki, skrypty: brak usuwania, strażnicy, /test/ tylko do odczytu, blokada w konfiguracji, diagnostyka bez danych, cron, końce wierszy LF) | 22 zaliczone, 1 pominięty (dowiązania na Windows niedostępne) |
| `wydanie/pre/test-wdroz-pre.sh`: próba z udawanym katalogiem domowym, crontabem i serwerami 401/200, z wstrzykniętymi awariami (zła suma, niekompletny pakiet, brak hasła, brak 401 → przywrócenie, zła konfiguracja, cron z błędem, maskowanie danych, ochrona /test/) | 25/25 (`kasiadent-witryna/test-wdroz-pre-20261207-g`) |
| Lokalny Apache z wariantem `/pre/` i PHP: `kontrola-pre.py --php --diagnostyka` | 40/40 kontroli HTTP |
| Przeglądarka (Edge, desktop i mobile): 404, formularz, 503 bez poczty, CSP, dziennik bez danych | 10/10 bloków |
| `bash -n` skryptów, `php -l` nowych plików PHP | bez błędów |

Lokalnie nie sprawdzono testu odrzucania dowiązań (Windows) ani zachowania LiteSpeed.

## 7. Otwarte – do wykonania na serwerze (po kluczu SSH, pliku haseł i scaleniu PR)
- [ ] `rozpoznanie`: PHP ≥ 8.3, `pdo_sqlite`, `flock`, `crontab`, `readlink`, ten sam system plików `~/wydania` i `public_html`.
- [ ] LiteSpeed czyta `.htaccess`: 401 bez hasła, noindex, plik haseł czytelny dla serwera.
- [ ] `diagnostyka-wlacz` → `kontrola-pre.py --php --diagnostyka` → `diagnostyka-wylacz`. Sprawdzić, czy `SetEnv KD_KORZEN` dociera do `getenv()`. Jeśli nie, potrzebna decyzja co do alternatywy (np. `.user.ini` / `auto_prepend_file` albo stała ścieżka w punkcie wejścia) i osobna zgoda.
- [ ] PHP wykonywany w `/pre/` (brak ujawnienia źródła); `display_errors` wyłączone; `REMOTE_ADDR` publiczny (od tego zależy limit wysyłek).
- [ ] Cron: wpis działa, `diagnoza` i `status` po 15 min i po dobie, dziennik błędów bez danych.
- [ ] Po każdej operacji odcisk `/test/` bez zmian.

## 8. Hostido – rozpoznanie Z1 (2026-12-07) i poprawka
- PHP CLI 8.3.37 (`/usr/local/bin/php8.3` → `/opt/alt/php83/usr/bin/php`) z `pdo_sqlite`, `mbstring`, `openssl`. W CLI `open_basedir` nie jest ustawione, a `disable_functions` jest puste.
- Dostępne są `flock`, `crontab`, `sha256sum`, `tar`, `readlink` i `stat`. `~/wydania` i `public_html` leżą na jednym systemie plików, a na ścieżce nie ma dowiązań.
- Crontab zawiera tylko zmienne `MAILTO=""` i `PATH`. `PATH` zaczyna się od `/usr/local/php74/bin`, więc cron musi używać bezwzględnej ścieżki PHP 8.3 (`KD_PHP_CLI=/opt/alt/php83/usr/bin/php`).
- Serwer ma bash 4.4 (CageFS) **bez `/dev/fd`**. Podstawianie procesów `<(…)` nie działa. Pierwsza próba `strona --bez-php` zatrzymała się bezpiecznie na kontroli kompletności: `/pre/` nie powstało, a pakiet został w `~/wydania`. Poprawka zastępuje `<(…)` zmiennymi i here-stringiem; test pilnuje, by `<(…)` nie wróciło.
- Plik haseł `/pre/` ma uprawnienia 600, a działający plik `/test/` ma 644. To, czy LiteSpeed odczyta plik 600, sprawdzi kontrola 401; jeśli nie odczyta, wdrożenie wycofa się samo.

## 9. Strona 404 na LiteSpeed – diagnoza i poprawka (2026-12-07)
Diagnozę wykonano w katalogu próbnym `/pre/kd-proba-404/` z jednorazowym hasłem; po próbie katalog przeniesiono do `~/wydania`.

**Przyczyna.** LiteSpeed nie udostępnia regułom przepisywania zmiennej `%{ENV:REDIRECT_STATUS}` (PHP ją widzi: `REDIRECT_STATUS=404`), a podczas obsługi dokumentu błędu ponownie przetwarza reguły. Z regułami z generatora:

| Adres | Obecne reguły | Po poprawce |
|---|---|---|
| `/nie-ma`, `/nie-ma.html`, `/x/nie-ma` | 404, ale domyślna strona serwera zamiast strony witryny | 404 ze stroną witryny |
| `/404` | 404 ze stroną witryny | bez zmian |
| `/404.html` | **500** (pętla `R=404` ↔ `ErrorDocument`) | 301 → `/404` → 404 (D-228: bez przekierowania na stronę główną) |
| `/a.html`, `/a`, `/a?x=1` | 301 / 200 / 200 | bez zmian |

**Poprawka** (`wydanie/optymalizuj.py`, `REGULY_404`):
- Przebieg wewnętrzny rozpoznawany jest także po różnicy ścieżki bieżącej i żądanej: `RewriteCond %{REQUEST_URI}::%{THE_REQUEST} !^([^:]*)::\S+\s\1[\s?]`. Działa w LiteSpeed i Apache.
- Wymuszone 404 dotyczy tylko adresu `/404`.

Dotyczy także produkcyjnego `.htaccess`. Generator `buduj-witryne-produkcja.py` nie jest zmieniany (D-228 pkt 7); poprawkę wykonuje krok wydania `optymalizuj.py`, który już uzupełnia `.htaccess`.

Wyniki:
- Kandydaci `produkcja-opt-20261207-e` i `pre-20261207-c` różnią się od poprzednich (`-d`, `-b`) wyłącznie `.htaccess`.
- Lokalny Apache: `kontrola-pre.py` 41/41 (wzmocnione kontrole 404 porównują treść ze stroną witryny), przeglądarka 10/10.
- LiteSpeed: wynik wariantu V4 z katalogu próbnego jak w tabeli.

## 10. Testy Z3–Z5 na Hostido (2026-12-07, wariant `pre-20261207-b`, kod `main` dd0a220)
**Wyniki potwierdzone**
- Logowanie z hasłem bcrypt przy 644 działa (HTTP 200); bez hasła i ze złym hasłem odpowiedź 401.
- HTTP przekierowuje na HTTPS (301). Wszystkie pliki odpowiadają kodem 200 z treścią zgodną z wariantem.
- Na wszystkich plikach: `X-Robots-Tag: noindex`, `nosniff`, `Referrer-Policy`, `X-Frame-Options`, brak HSTS. CSP tylko na stronach HTML.
- Kompresja: gzip i brotli (LiteSpeed). Pliki poniżej progu serwera (`polityka.css`, 99 B) wysyłane są bez kompresji.
- `Cache-Control` zgodny z regułami; ponowne zapytania warunkowe dają 304.
- Przekierowania 301 `.html` i ukośnika działają; `.htaccess` → 403.
- PHP: wykonywany (kod źródłowy nie jest wysyłany), SAPI `litespeed`, PHP 8.3.37 z `pdo_sqlite`, `mbstring`, `openssl`, `display_errors` wyłączone.
- `KD_KORZEN` dociera do `getenv()`; HTTPS widoczny w PHP; `REMOTE_ADDR` to publiczny adres odwiedzającego, bez nagłówka `X-Forwarded-For`.
- Pliki aplikacji i konfiguracji niedostępne przez HTTP.
- Bez uwierzytelnienia (`wydanie/pre/kontrola-bez-hasla.py`; 852 zapytania: pliki, adresy kanoniczne, warunkowe, Range, gzip/br, złe hasło), przed i po zapełnieniu cache kontrolą z hasłem:
  - żadnej treści witryny, odpowiedzi 2xx ani 304;
  - 401, 301 w obrębie `/pre/`, 403 dla `.htaccess`, 500 dla `/pre/404.html` (pkt 9).
- Cron: co minutę od 14:21 do 18:45 UTC z PHP 8.3 (ścieżka bezwzględna), bez błędów; `cron_wymagany=true`.
- `/test/`: odcisk bez zmian przy każdej operacji; 401 bez hasła.

**Problem: `open_basedir` PHP strony.** Wartość obejmuje katalog domeny `~/domains/host126812.xce.pl/` oraz ścieżki systemowe; `~/kasiadent-pre` jest dla PHP niedostępny. Punkty wejścia kończą się więc bezpiecznie kodem 503 „awaria” – bez wysyłki i bez ujawnienia danych; formularz w tym stanie nie działa.
- Poprawka: aplikacja w `~/domains/host126812.xce.pl/kasiadent-pre/` – poza `public_html`, w zasięgu `open_basedir`, bez zmiany ustawień konta.
- Strażnik w `pre-serwer.sh` wymaga, aby aplikacja leżała w katalogu domeny i poza `public_html`.
- Ten sam układ obowiązuje w produkcji (`~/domains/<domena>/…`).

**Do powtórzenia po scaleniu poprawek:** formularz (znacznik, 405/415/403/413/422, 503 „wysylka” bez poczty), blokada po zatrzymaniu crona (503 „awaria”) i jej ustąpienie po wznowieniu, limit 429, strona 404 (pkt 9), test przeglądarki (`o-mnie`: jedno zdjęcie niezaładowane w pierwszym przebiegu – do ponownego sprawdzenia z listą adresów). Wyniki powtórzenia: pkt 11.

## 11. Z4–Z5 po scaleniu PR #49 (2026-12-07, wariant `pre-20261207-d`, kod `main` 6ecfa67)
**Przeniesienie aplikacji**
- Aplikacja działa w `~/domains/host126812.xce.pl/kasiadent-pre/` (700; konfiguracja i baza limitów 600), poza `public_html`, w zasięgu `open_basedir`.
- Poprzedni katalog `~/kasiadent-pre` przeniesiono do `~/wydania/kasiadent-pre-stary-20261207-190144`; pod starą ścieżką nic nie istnieje.
- Konfiguracja testowa bez zmian: `srodowisko_test=true`, `wysylka_zablokowana=true` (transport `smtp.zablokowana`), `cron_wymagany=true`. Do formularza trafiały wyłącznie fikcyjne dane testowe.

**Cron**
- Crontab zawiera dokładnie jeden wpis `/pre/`: `* * * * * /bin/bash "/home/host126812/domains/host126812.xce.pl/kasiadent-pre/cron-pre.sh" # kasiadent-pre`. Stara ścieżka występuje 0 razy.
- Uruchamiacz używa PHP 8.3 przez ścieżkę bezwzględną (`/opt/alt/php83/usr/bin/php`).
- `diagnoza`: brak błędów crona; znacznik `cron_ostatni` aktualizowany co minutę z nowego katalogu.

**Kontrola z hasłem** (`kontrola-pre.py --php --diagnostyka`, hasło wpisane przez właściciela w ukrytym polu): 41/44.
- Zaliczone:
  - 401 bez hasła i ze złym hasłem;
  - HTTP → HTTPS;
  - treść wszystkich plików zgodna z wariantem;
  - noindex, nagłówki bezpieczeństwa, brak HSTS, CSP tylko na stronach HTML;
  - `font/woff2`, 304;
  - przekierowania 301;
  - 404 ze stroną witryny dla `/pre/nie-ma`, `/pre/uslugi/nie-ma`, `/pre/nie-ma.html`, `/pre/404`;
  - `.htaccess` → 403.
- PHP i formularz:
  - punkty wejścia wykonywane, kod źródłowy nie jest wysyłany;
  - znacznik 200 bez cache;
  - kody 405, 415, 403 (obce pochodzenie), 413, 422;
  - poprawne zgłoszenie → 503 „wysylka” – wiadomość nie została wysłana;
  - pliki aplikacji niedostępne przez HTTP.
- Diagnostyka PHP: 8.3.37, `litespeed`, `KD_KORZEN` w `getenv()`, autoload i konfiguracja dostępne, katalog aplikacji poza WWW, `display_errors` wyłączone, HTTPS, publiczny `REMOTE_ADDR` bez `X-Forwarded-For`. Diagnostykę wyłączono po kontroli (`kd-diagnostyka.php` przeniesiony z `/pre/` do `~/wydania`).
- Niezaliczone (3) – szczegóły i rekomendacje niżej:
  1. `polityka.css` (99 B): brak kompresji i niezgodne porównanie `Cache-Control`;
  2. `/pre/404.html` → 200 zamiast 301.

**Przeglądarka** (Playwright, Edge; desktop i mobile):
- strona 404 (status 404, style, odnośniki `/pre/`): ok;
- formularz → 503 „wysylka” z komunikatem formularza: ok;
- brak naruszeń CSP i błędów konsoli: ok;
- 9 stron z kodem 200 i stylami: ok. Zgłoszony „niezaładowany obraz” na `o-mnie` to element `<img class="lightbox-zdjecie">` powiększenia galerii, który do otwarcia galerii celowo nie ma `src` (`assets/js/galeria.js`). Jest to artefakt testu, a nie błąd strony; wszystkie zdjęcia z adresem załadowały się.

**Cron – blokada i limit** (desktop):
- cron zatrzymany o 19:24:31; po 210 s formularz → 503 „awaria”;
- cron wznowiony o 19:28:09; po 100 s formularz → 503 „wysylka”;
- kolejne zgłoszenie → 429 „limit” (3 na godzinę na IP, D-263).

**Bez uwierzytelnienia po zapełnieniu cache** (`kontrola-bez-hasla.py`, 852 zapytania):
- 401: 726, 301 w obrębie `/pre/`: 120, 403 (`.htaccess`): 6;
- żadnej odpowiedzi 2xx ani 304, żadnej treści witryny;
- `/pre/404.html` bez hasła → 301 `/pre/404` (wcześniej 500).

**`/test/`**: odcisk przed i po wszystkich zmianach identyczny: `d6d42b26b2c01478`, treść `b76c8866f15fcdeb`, 108 plików, `.htaccess` `68315c010f09fb1d`, plik haseł `644:1796470569`.

**Uwagi wymagające decyzji**

1. `/pre/404.html` → 200 (próba w katalogu `/pre/kd-proba-kol/`, jednorazowe hasło, po próbie przeniesiony do `~/wydania`):
   - Zanim serwer poda stronę błędu, `/404.html` daje 301 → `/404`.
   - Po dowolnym 404 (podanie dokumentu błędu `/404.html`) bezpośrednie `/404.html` daje 200 ze stroną 404 – niezależnie od nagłówka `Accept-Encoding`.
   - LiteSpeed krótko zapamiętuje wynik dla tej ścieżki i wtedy pomija reguły przepisywania. Próba czasowa w `/pre/kd-proba-czas/`: 200 bezpośrednio po 404, a już po 20 s i później (do 240 s) 301.
   - Skutek: przez kilkanaście sekund po dowolnym 404 adres `/404.html` zwraca 200 ze stroną 404 zamiast 301. Strona ma `noindex, follow`, a odpowiedź nie ujawnia niczego poza stroną 404. Bez hasła `/pre/404.html` daje 301.
   - Odchylenie od D-228 dotyczy tylko tego jednego adresu i dotyczyłoby także produkcji.
   - Rekomendacja: przyjąć jako ograniczenie serwera. Zamknięcie wymagałoby zmiany adresu dokumentu błędu (np. plik o innej nazwie), czyli zmiany generatora i D-228, nieproporcjonalnej do skutku.
2. `polityka.css` (99 B) – **nie jest błędem strony, poprawiono kontrolę**:
   - Przez HTTP/1.1 LiteSpeed wysyła `Cache-Control: no-cache` z dopełnieniem spacjami; HTTP/2 – bez nich. Wartość jest prawidłowa, a spacje końcowe nie mają znaczenia (RFC 9110). `kontrola-pre.py` porównywał je dosłownie, teraz obcina wartości nagłówków.
   - LiteSpeed nie kompresuje bardzo małych plików: 99 B bez kompresji, `robots.txt` 219 B z kompresją. `kontrola-pre.py` traktuje brak kompresji poniżej 200 B jako informację; większe pliki nadal muszą być skompresowane.
   - Poprawionej kontroli nie uruchomiono ponownie na serwerze, bo wymaga to hasła właściciela. Poprawkę sprawdzono lokalnie (składnia; obcinanie wartości przez `http.client`).
3. Test przeglądarki (`przegladarka-pre.cjs`, poza repozytorium) zgłaszał element powiększenia galerii bez `src`; teraz pomija `.lightbox-zdjecie` (poprzednia wersja zachowana jako `przegladarka-pre-v2.cjs`).
4. Kontrola crona po dobie (`status`, `diagnoza`) – do wykonania 2026-12-08.
