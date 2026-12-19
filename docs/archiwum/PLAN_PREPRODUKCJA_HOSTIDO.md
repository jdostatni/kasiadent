# Plan: środowisko przedprodukcyjne na Hostido (2026-12-07)

**Status: plan zatwierdzony (D-297); etapy Z1–Z5 zatwierdzone. Stan wykonania – pkt 8.**

## 0. Kolejność prac do publikacji (D-296)

1. Przygotowanie i przetestowanie infrastruktury Hostido (ten plan, środowisko `/pre/`).
2. Wstrzymanie publicznego uruchomienia strony – do czasu ukończenia wersji angielskiej.
3. Przygotowanie kompletnej wersji angielskiej.
4. Końcowe testy witryny PL + EN.
5. Jednoczesna publikacja obu wersji językowych – wyłącznie po osobnej zgodzie właściciela.

Środowisko `/pre/` służy w kolejnych krokach także do testów wersji EN i końcowych testów PL + EN.

## 1. Cel i granice

Sprawdzić na prawdziwym serwerze to, czego nie da się potwierdzić lokalnie: PHP, cron, HTTPS, nagłówki bezpieczeństwa, kompresję i cache.

Poza zakresem: prawdziwa poczta, produkcyjna baza SQLite i `--inicjuj`, DNS i domena `kasiadent.pl`, HSTS, publikacja produkcyjna, dane prawdziwych osób.

## 2. Co wiadomo, a czego nie

| Wiadomo (P2, D-256) | Do ustalenia |
|---|---|
| Domena techniczna `host126812.xce.pl` z HTTPS; `/test/` z hasłem działa | Wersja PHP dla WWW i dla crona, rozszerzenia `pdo_sqlite`, `mbstring`, `openssl` |
| Serwer WWW: **LiteSpeed** | Czy LiteSpeed stosuje nasze reguły nagłówków, cache i odpowiedzi 304 (testowane tylko na Apache) |
| Dostęp SSH (`hostido`), klucz ładuje właściciel | Czy cron może działać co minutę; czy `open_basedir` pozwala czytać katalog poza `public_html` |
| Wdrożenia z zachowaniem poprzedniej wersji w `~/wydania/` | Czy `SetEnv` przekazuje `KD_KORZEN` do PHP; czy `REMOTE_ADDR` to adres odwiedzającego |

## 3. Układ na serwerze (rekomendacja)

Osobne katalogi; `/test/` i katalog główny domeny pozostają bez zmian.

| Element | Ścieżka |
|---|---|
| Strona | `~/domains/host126812.xce.pl/public_html/pre/` → `https://host126812.xce.pl/pre/` |
| Aplikacja (poza WWW, w katalogu domeny – `open_basedir` PHP; 0700) | `~/domains/host126812.xce.pl/kasiadent-pre/` (`src/`, `bin/`, `config/`, `vendor/`) |
| Testowa baza i dziennik (0700 / 0600) | `~/domains/host126812.xce.pl/kasiadent-pre/dane/` |
| Plik haseł (644, bcrypt – D-298) | `~/.htpasswd-kasiadent-pre` |

Odrzucone: subdomena (wymaga konfiguracji domeny) i katalog główny domeny technicznej (koliduje z `/test/`).

## 4. Dlaczego nie można wgrać kandydata produkcyjnego bez zmian

Jego `.htaccess` przekierowuje wszystko na `https://www.kasiadent.pl`, a `404.html` i `kontakt.html` mają ścieżki od katalogu głównego. Potrzebny jest wariant `/pre/` budowany z wyniku optymalizacji:

| | Przedprodukcja | Produkcja |
|---|---|---|
| Adres | `/pre/` na domenie technicznej | `https://www.kasiadent.pl/` |
| Dostęp | hasło (Basic Auth), `noindex` | publiczny |
| Przekierowanie | tylko na HTTPS | HTTPS i host `www` |
| Backend `srodowisko` | `test` (baza tworzy się sama, temat `[TEST]`) | `produkcja` (tryb ścisły) |
| Poczta | adresy `.invalid` – wysyłka celowo się nie udaje | prawdziwy SMTP |
| HSTS | nie | po potwierdzeniu HTTPS |

Reszta (strony, czcionki, zdjęcia, nagłówki, kompresja, cache) identyczna z produkcją.

## 5. Kolejność prac

### Etap 0 – rozpoznanie, tylko odczyt (zgoda Z1)
- [ ] Właściciel: załadowanie klucza SSH; odczyt w panelu wersji PHP dla domeny i minimalnego odstępu crona.
- [ ] Claude: przez SSH `php -v`, `php -m`, ścieżki plików PHP, `crontab -l`, uprawnienia i wolne miejsce. Bez zapisu.
- **Stop**, jeśli: brak PHP ≥ 8.3 lub `pdo_sqlite`, brak crona co minutę. Wtedy decyzja właściciela (ustawienie w panelu, zmiana pakietu, inne rozwiązanie).

### Etap 1 – przygotowanie lokalne, bez Hostido (zgoda Z2)
- [ ] `wydanie/przedprodukcja.py`: wariant `/pre/` z wyniku optymalizacji, z testami.
- [ ] Wzór konfiguracji testowej bez sekretów (adresy `.invalid`, `cron_wymagany` do włączenia w etapie 4).
- [ ] Skrypt kontroli serwera (nagłówki, kompresja, cache, 304, przekierowania, 404, 403); hasło wpisuje właściciel.
- [ ] Próba na lokalnym Apache; osobny PR.

### Etap 2 – strona statyczna: HTTPS, nagłówki, kompresja, cache (zgoda Z3)
- [ ] Właściciel ustawia hasło do `/pre/`.
- [ ] Wgranie strony bez plików PHP; kontrola sum.
- Kryteria zaliczenia:
  - [ ] HTTP → HTTPS, ważny certyfikat; bez hasła 401; `noindex`.
  - [ ] CSP na stronach (także 404), `nosniff`, `Referrer-Policy`, `X-Frame-Options`; brak HSTS od naszych reguł.
  - [ ] gzip lub brotli dla plików tekstowych; typ `font/woff2`.
  - [ ] `Cache-Control` zgodny z regułami; ponowne zapytanie daje 304.
  - [ ] Przekierowania `.html`, własna strona 404, `/.htaccess` → 403.
  - [ ] Przeglądarka: brak naruszeń CSP i błędów; telefon właściciela (w tym Safari, jeśli dostępny).
- Jeśli LiteSpeed zachowa się inaczej niż Apache: poprawka w skrypcie, nowy PR, ponowne wgranie.

### Etap 3 – PHP i formularz bez poczty (zgoda Z4)
- [ ] Wgranie aplikacji i `vendor/` do `~/domains/host126812.xce.pl/kasiadent-pre/`; dwa pliki PHP do `/pre/`.
- [ ] Właściciel tworzy `config/konfiguracja.php` i losowy klucz na serwerze (klucz nie trafia do czatu ani repozytorium).
- [ ] Tymczasowy plik diagnostyczny za hasłem (wersja PHP, rozszerzenia, `KD_KORZEN`, `REMOTE_ADDR`); po odczycie przeniesiony poza `public_html`.
- Kryteria zaliczenia (tylko fikcyjne dane):
  - [ ] Znacznik czasu 200; złe metoda, typ, rozmiar i pochodzenie odrzucone; walidacja 422.
  - [ ] Poprawne zgłoszenie kończy się 503 „błąd wysyłki” i zatwierdzonym komunikatem – **żadna wiadomość nie wychodzi**.
  - [ ] Limit wysyłek daje 429; pliki aplikacji, bazy i konfiguracji niedostępne z WWW; błędy PHP niewidoczne.
  - [ ] Baza i dziennik z uprawnieniami 0600; w dzienniku brak danych z formularza.

### Etap 4 – cron (zgoda Z5)
- [ ] Wpis `* * * * *` dla `bin/czyszczenie.php` (panel – właściciel, albo SSH po zgodzie).
- [ ] Po 15 minutach `--status`; po dobie ponownie (regularność, największy wiek wpisu).
- [ ] `cron_wymagany => true`; po zatrzymaniu crona formularz blokuje się po ok. 180 s, po wznowieniu wraca (D-280).

### Etap 5 – raport i porządek (zgoda Z6)
- [ ] Raport z wynikami i listą różnic względem produkcji.
- [ ] Wyłączenie crona; decyzja, czy `/pre/` zostaje (z hasłem), czy zostaje przeniesione poza `public_html`.

**Wycofanie na każdym etapie:** przeniesienie `/pre/` i katalogu aplikacji do `~/wydania/` i usunięcie wpisu crona. Nic nie jest kasowane; `/test/` nie jest dotykane.

## 6. Czynności wymagające zgody właściciela

| Zgoda | Obejmuje | Czynności właściciela |
|---|---|---|
| Z1 | połączenie SSH tylko do odczytu | klucz SSH, panel: PHP i cron |
| Z2 | nowy skrypt wariantu `/pre/` i kontroli, gałąź, commit, push, PR | akceptacja i merge PR |
| Z3 | wgranie strony statycznej do `/pre/`, w tym zatwierdzonych fotografii (D-255 dotyczy `/test/`) | hasło, test na telefonie |
| Z4 | wgranie backendu, testowa baza SQLite, plik diagnostyczny | konfiguracja i klucz na serwerze |
| Z5 | dodanie i usunięcie wpisu crona | ewentualnie wpis w panelu |
| Z6 | porządek po testach | decyzja o losie `/pre/` |

Każda zgoda osobno; ewentualna zmiana wersji PHP lub innych ustawień konta – dodatkowa zgoda.

## 7. Czego ten etap nie sprawdzi

Prawdziwej poczty i dostarczalności, trybu `produkcja` ze świadomą inicjalizacją bazy, domeny `kasiadent.pl` i jej certyfikatu, przekierowania na `www`, HSTS oraz wydajności pod prawdziwym ruchem. Kwestie prawne (RODO, umowa powierzenia, kopie zapasowe) pozostają otwarte w `docs/archiwum/WARUNKI_PUBLIKACJI.md`; ten etap ich nie zamyka, a dopóki są otwarte, formularz nie przyjmuje prawdziwych zgłoszeń.

## 8. Stan wykonania (2026-12-07)

| Etap | Stan |
|---|---|
| Z1 – rozpoznanie | **wykonane** – `docs/archiwum/AUDYT_PRE_BEZPIECZENSTWO.md`, pkt 8 |
| Z2 – narzędzia | **wykonane lokalnie**, w PR do akceptacji: `wydanie/przedprodukcja.py`, `wydanie/pre/wdroz-pre.sh` z `pre-serwer.sh`, `kontrola-pre.py`, `konfiguracja-pre.wzor.php`, `kd-diagnostyka.php`, `test-wdroz-pre.sh`; testy 23 (22 zaliczone, 1 pominięty na Windows), próba wdrożenia 25/25 |
| Przegląd bezpieczeństwa | **wykonany** – `docs/archiwum/AUDYT_PRE_BEZPIECZENSTWO.md` (cron, wycofanie, strażnicy ścieżek, ochrona `/test/`, blokada wysyłki `smtp.zablokowana`, diagnostyka PHP); backend 104/104 |
| Próba lokalna (Apache, hasło, PHP przez proxy) | 40/40 kontroli HTTP (z `--diagnostyka`); przeglądarka 10/10: strona 404 i formularz z prefiksem `/pre/`, wysyłka kończy się zatwierdzonym komunikatem błędu, bez naruszeń CSP; dziennik bez danych z formularza |
| Z3–Z5 | **wykonane** na wariancie `pre-20261207-d` (kod `main` 6ecfa67, aplikacja w `~/domains/host126812.xce.pl/kasiadent-pre/`) – `docs/archiwum/AUDYT_PRE_BEZPIECZENSTWO.md`, pkt 10–11; otwarte: kontrola crona po dobie, decyzje z pkt 11 |
| Z6 – raport i porządek | **niewykonane** – wymaga osobnej zgody |

Kolejność po spełnieniu warunków (wszystkie polecenia w `wydanie/pre/wdroz-pre.sh`):

1. `rozpoznanie` – zapis wyników w raporcie; przy braku PHP ≥ 8.3, `pdo_sqlite` lub crona co minutę – stop.
2. `strona <wariant> --bez-php`, potem `kontrola-pre.py <wariant>` (HTTPS, LiteSpeed, nagłówki, kompresja, cache, 304).
3. `aplikacja`, `konfiguracja`, `strona <wariant>` (z PHP).
4. `diagnostyka-wlacz`, `kontrola-pre.py <wariant> --php --diagnostyka`, `diagnostyka-wylacz` (wymagane: PHP wykonywany, `KD_KORZEN` w `getenv()`, publiczny `REMOTE_ADDR`; inaczej stop i decyzja); test w przeglądarce.
5. `cron-wlacz`, po 15 min `status` i `diagnoza`; `cron-przelacz true`; próba zatrzymania crona (`cron-wylacz`, po ok. 180 s formularz 503 „awaria”) i wznowienia; po dobie ponownie `status`.

Każde polecenie sprawdza odcisk `/test/` i kończy się błędem, gdy się zmienił. Wycofanie: `wycofaj` (przeniesienie do `~/wydania`); listę kopii daje `lista`. Testy wymagające Hostido: `docs/archiwum/AUDYT_PRE_BEZPIECZENSTWO.md`, pkt 7.

Wariant budowany jest z wyniku optymalizacji: `wydanie/przedprodukcja.py <produkcja-opt>/public_html <nowy-katalog>` (lokalnie sprawdzony: `kasiadent-witryna/pre-20261207-a`).
