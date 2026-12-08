# Backend formularza kontaktowego (P3.4) – wersja lokalna, NIEWDROŻONA

Status: **lokalna implementacja i testy**. Nie jest podłączona do aktywnej strony ani do prototypu formularza, nie jest wdrożona na Hostido i nie wysyła żadnych wiadomości poza testową atrapą SMTP. Decyzje: D-260–D-279 w `docs/DECISIONS.md`.

## Układ

| Ścieżka | Rola |
|---|---|
| `public/kontakt-wyslij.php`, `public/kontakt-znacznik.php` | jedyne pliki dostępne z WWW (cienkie punkty wejścia) |
| `src/` | cała logika (przestrzeń nazw `KasiaDent\Kontakt`) |
| `bin/czyszczenie.php` | czyszczenie danych limitów (cron co minutę, tylko CLI) |
| `config/konfiguracja.przyklad.php` | wzór konfiguracji z fikcyjnymi wartościami; prawdziwy `config/konfiguracja.php` jest w `.gitignore` |
| `tests/` | testy (własny, prosty runner – bez PHPUnit, bez nowych zależności) |
| `composer.json`, `composer.lock` | PHP ≥ 8.3, `phpmailer/phpmailer` 7.4.1 (wersja przypięta, LGPL-2.1-only – do przeglądu licencji przed wdrożeniem) |

Na serwerze katalogi `src/`, `bin/`, `config/`, `vendor/` oraz baza i dziennik muszą leżeć **poza katalogiem publicznym**; publiczne są wyłącznie dwa pliki z `public/` (`KD_KORZEN` lub katalog nadrzędny wskazuje korzeń aplikacji).

## Konfiguracja

1. Skopiuj `config/konfiguracja.przyklad.php` do `config/konfiguracja.php` (plik poza Git) i uzupełnij własnymi wartościami.
2. `tajne_klucze`: base64 z co najmniej 32 losowych bajtów (np. `base64_encode(random_bytes(48))`); pierwszy klucz bieżący, kolejne to poprzednie (rotacja; okno nakładania ≤ 24 h). Klucza wzorcowego z przykładu konfiguracja nie przyjmie.
3. `srodowisko`: `test` albo `produkcja`. W środowisku testowym pierwszy wiersz wiadomości i temat mają oznaczenie `[TEST]` (D-277); `secure: none` jest dozwolone wyłącznie tam (atrapa SMTP). Produkcja wymaga szyfrowanego, uwierzytelnionego SMTP. Opcja `smtp.zablokowana` (domyślnie `false`, tylko w środowisku `test`, D-297): `true` zastępuje transport `TransportZablokowany`, który nie nawiązuje żadnego połączenia i zawsze kończy się `503 wysylka`; w produkcji wartość `true` jest odrzucana.
4. Hasła i klucze nigdy nie trafiają do repozytorium.
5. **Produkcja nie uruchomi się** (wyjątek przy wczytaniu konfiguracji → 503), jeśli: zmieniono którąkolwiek wartość zatwierdzoną (D-118, D-263, D-280) albo ustawiono nowy, niezatwierdzony próg bez jawnej wartości (obecnie brak niezatwierdzonych progów); brak `katalogi_publiczne`; baza, dziennik lub plik konfiguracji leży w katalogu publicznym (lub ścieżka jest względna / zawiera `..`); plik konfiguracji jest czytelny dla „innych” (POSIX); brakuje rozszerzenia `mbstring`, `openssl` lub `pdo_sqlite` albo PHP < 8.3; SMTP jest bez szyfrowania, bez uwierzytelnienia lub wskazuje localhost; host dozwolony to localhost / adres IP / `.example`; `cron_wymagany` wyłączony. Progi są sprawdzane pod kątem zakresów, typów i spójności (np. 3/60 min ≤ 5/24 h ≤ globalnie).

## Kontrakt modułu JS (moduł: `klient/kontakt-wysylka.js`, P3.5 – lokalny, niewdrożony)

- `GET kontakt-znacznik.php` → `{"ok":true,"znacznik":"<czas>.<podpis>"}` (bez cookies, bez stanu).
- `POST kontakt-wyslij.php`, wyłącznie `application/x-www-form-urlencoded` (bez `multipart`, D-279), pola: `imie`, `email`, `telefon`, `wiadomosc`, `znacznik`, `adres_www` (honeypot – ukryte, musi być puste); opcjonalnie `jezyk=en` – wysyłane przez moduł JS na stronach z `<html lang="en">` (D-300). Dodaje w treści wiadomości do gabinetu wiersz „Wersja językowa formularza: angielska (EN).”; temat i pozostała treść bez zmian. Inne wartości są ignorowane.
- Odpowiedzi JSON: `200 {"ok":true}`; błędy `{"ok":false,"blad":"…"}`: `405 metoda`, `415 typ`, `413 rozmiar`, `403 origin`, `422 walidacja` (z `pola`) lub `422 odrzucone`, `429 limit` (nagłówek `Retry-After`), `503 wysylka` (błąd SMTP), `503 awaria` (awaria mechanizmu – fail closed). Treści komunikatów dla użytkownika pozostają w zatwierdzonym JS formularza, nie w backendzie.

## Moduł JS i lokalna integracja (P3.5)

- `klient/kontakt-wysylka.js` rejestruje `form.kontaktWysylka(FormData)` → Promise, którą woła zatwierdzony `kontakt-formularz.js` (spełniona = przyjęte przez SMTP; odrzucona = zatwierdzony komunikat błędu; bez modułu zawsze błąd, nigdy sukces – D-179). Adresy endpointów w atrybutach `data-endpoint` i `data-znacznik` elementu `<script>`. Bez tekstów dla użytkownika, bez cookies i localStorage, bez bibliotek; dodaje ukryte pole pułapkę `adres_www`; znacznik pobierany wcześnie (wiek ≥ 3,2 s przed wysyłką), odświeżany po 55 min i po błędzie.
- `dev/router.php` – router lokalnego `php -S` (tylko testy; nie jest częścią wdrożenia). Zmienne: `KD_KORZEN` (katalog z testową konfiguracją), `KD_WSTRZYKNIJ` (ścieżka strony, do której w locie dołączany jest `<script>` modułu – pliki prototypu nie są zmieniane).
- `tests/e2e/integracja-js.cjs` – test przeglądarkowy (Playwright, Edge), cały ruch na `127.0.0.1`, atrapa SMTP, fikcyjne dane. Uruchomienie: `node backend/tests/e2e/integracja-js.cjs` (wymaga `playwright-core`; zmienna `KD_WYNIK` – katalog wyników; domyślnie `tests/tmp/`). Sprawdza m.in.: sukces desktop/mobile, treść i nagłówki wiadomości (znacznik TEST, Reply-To), brak danych w URL, brak cookies/localStorage, błąd sieci → zatwierdzony komunikat z zachowanymi danymi, pułapkę, limit 3/60 min, walidację bez żądania, tryb bez JS (D-264), brak modułu → błąd, dziennik bez danych osobowych, identyczny wygląd formularza z modułem i bez.

## Limity i okno (D-263, D-270, D-278)

Okna są ruchome i pełne: liczone są zdarzenia z `ts > teraz − okno`; usuwane są dopiero wpisy z `ts <= teraz − 86400`. Poprawnie zwalidowana próba rezerwuje limit atomowo (`BEGIN IMMEDIATE`) przed SMTP, SMTP działa poza transakcją, błąd SMTP nie zwalnia rezerwacji, błędy walidacji nie zużywają limitu wysyłek. Każdy wyjątek mechanizmu antyspamowego/magazynu daje `503` bez wysyłki (fail closed).

**Kontrola crona (fail closed):** czyszczenie przy żądaniach nie dowodzi, że cron działa, dlatego `bin/czyszczenie.php` zapisuje osobny znacznik życia (`cron_ostatni`). Gdy kontrola jest włączona (w produkcji zawsze), żądania dostają `503 awaria` i nic nie jest wysyłane, jeśli od ostatniego uruchomienia crona minęło więcej niż `cron_max_cisza_s` (180 s). Pierwsze uruchomienie aplikacji: do `cron_start_tolerancja_s` (300 s) od pierwszego żądania brak crona jest tolerowany, potem – fail closed. Stan przetrwa restart (jest w bazie). Skasowanie bazy w produkcji blokuje wysyłkę do świadomej interwencji (niżej); w środowisku testowym zeruje limity i okno tolerancji.

**Presja globalna:** wzrost liczby żądań włącza „tryb obniżony” (3 żądania / 10 min na IP – dolna granica wymuszona w konfiguracji, nie dotyczy limitów wysyłek), na ograniczony czas (`tryb_obnizony_s`) i z obowiązkową przerwą (`tryb_obnizony_przerwa_s`), więc rozproszony atak nie utrzyma go bez końca ani nie zablokuje nikogo całkowicie. **Nierozwiązane (wynika z zatwierdzonego D-263):** limit 100 wysyłek / 24 h jest globalny – atakujący z ≥ 20 adresów IP przechodzący walidację może go wyczerpać na dobę; ograniczenie wymaga decyzji właściciela (np. dodatkowa weryfikacja, rezerwa limitu, alert).

**Znacznik czasu:** jest bezstanowy (bez nowego magazynu danych), można go użyć wielokrotnie w ciągu 2 h; nie omija to limitów, bo limity liczone są per IP (i globalnie), atomowo, niezależnie od znacznika (testy sekwencyjne i równoległe). Znacznik chroni wyłącznie przed wysyłką szybszą niż 3 s.

**Inicjalizacja a utrata bazy – produkcja (tryb ścisły, przegląd 2026-12-06):**
- W produkcji ani punkt wejścia, ani cron **nie tworzą bazy**. Bazę tworzy wyłącznie świadoma interwencja administratora (CLI, poza WWW). Inicjalizacja zapisuje losowy identyfikator instalacji w bazie (`meta.instalacja`) i w pliku znacznika obok bazy (`<baza>.instalacja`, 0600, bez danych osobowych). Otwierana jest tylko baza, której identyfikator zgadza się ze znacznikiem.
- Stany i kody (dziennik; odpowiedź zawsze `503 awaria`, bez szczegółów, bez wysyłki):
  - `magazyn_niezainicjowany` – brak bazy i brak znacznika (nowa instalacja przed inicjalizacją albo utrata obu plików naraz);
  - `magazyn_utracony` – znacznik jest, a baza zniknęła, ma 0 B lub nie ma schematu (**nieoczekiwana utrata**);
  - `magazyn_obcy` – baza bez znacznika, z innym identyfikatorem albo znacznik uszkodzony (np. podmieniony plik, baza z innej instalacji lub ze środowiska testowego).
  
  Blokada trwa do interwencji, a każde odrzucone żądanie jest odnotowane.
- Interwencja (`bin/czyszczenie.php`, kody wyjścia: 0 OK, 1 awaria, 3 baza niedostępna – wysyłka zablokowana, 4 odmowa inicjalizacji):
  - `php bin/czyszczenie.php --inicjuj` – nowa instalacja → `magazyn_zainicjowany`;
  - `php bin/czyszczenie.php --inicjuj --po-utracie` – po utracie (znacznik istnieje) → `magazyn_odtworzony_po_utracie`, nowy identyfikator, `tryb_inicjalizacji=po_utracie` w `--status`. **Limity zaczynają się od zera** – zdarzenie do wyjaśnienia w przeglądzie miesięcznym (D-262).
  - Odmowy (kod 4): `juz_zainicjowana` (działająca baza tej instalacji – także z `--po-utracie`), `utrata_wymaga_potwierdzenia` (znacznik jest, brak `--po-utracie`), `plik_bazy_istnieje` (niepusty stary lub uszkodzony plik – usunięcie albo przeniesienie go to decyzja administratora; skrypt nigdy go nie nadpisuje).
- Przywrócenie kopii bazy **tej samej** instalacji (ten sam identyfikator) otwiera się normalnie; znacznik crona z kopii jest stary → 503 do najbliższego uruchomienia crona (≤ 60 s), a wpisy starsze niż 24 h są usuwane przy pierwszym czyszczeniu.
- Środowisko testowe (`srodowisko: test`, e2e, testy lokalne) zachowuje tryb nieścisły: brak pliku, 0 B lub brak tabeli → schemat tworzony automatycznie, w bazie zapisywane jest `utworzono`, a w dzienniku pojawia się `magazyn_utworzony`.
- Cron przy utracie bazy w produkcji kończy się kodem 3 i niczego nie tworzy, więc nie ukrywa utraty. Kontrola crona (`cron_max_cisza_s`, `cron_start_tolerancja_s`) działa po inicjalizacji jak dotychczas.
- Uszkodzony plik → wyjątek przy otwarciu → 503 (bez wysyłki). Zablokowana baza → 503 po `busy_timeout` (2 s).
- Cron i aplikacja muszą wskazywać **tę samą** bazę i działać jako **ten sam użytkownik** systemu (plik 0600): inna ścieżka lub inny właściciel = 503 po tolerancji startowej (fail closed, test).
- Dziennik: pliki dzienne `kontakt-RRRR-MM-DD.log` (UTC) – retencja `logi_retencja_dni` dotrzymana z dokładnością do doby (pliki miesięczne pozwalały na ok. 61 dni).

Czyszczenie: cron **co minutę** (`* * * * * php /ścieżka/bin/czyszczenie.php`) oraz dodatkowo przy każdym żądaniu. Projektowa retencja operacyjna ≤ 24 h + 90 s. **Przy długotrwałej awarii crona (i braku ruchu) rozwiązanie nie gwarantuje usunięcia danych w tym czasie.** `php bin/czyszczenie.php --status` wypisuje liczby do przeglądu miesięcznego (D-262).

### Parametry zatwierdzone
- **D-118, D-263, D-270 (bez zmian):** 3 s minimalny czas wypełnienia; 3 wysyłki / 60 min i 5 / 24 h na IP (HMAC; IPv6 – prefiks); **100 wysyłek / 24 h globalnie**; wiadomość ≤ 2000 znaków.
- **D-280 (17 parametrów, ustawienia projektowe):** `max_rozmiar_zadania_b` 32768; `zadania_ip_10min` 20; `zadania_ip_24h` 60; `niepoprawne_ip_60min` 10; `presja_zadan_na_min` 120; `tryb_obnizony_s` 300; `tryb_obnizony_zadania_ip_10min` 3; `tryb_obnizony_przerwa_s` 300; `bez_origin_wspolczynnik` 0,5; `znacznik_max_wiek_s` 7200; `ipv6_prefiks` 64; `imie_max_znakow` 100; `email_max_znakow` 254; `telefon_max_znakow` 40; `logi_retencja_dni` 30 (weryfikacja prawna – warunek produkcji); `cron_max_cisza_s` 180 i `cron_start_tolerancja_s` 300 (**warunkowo** – wymagają potwierdzenia crona co minutę na Hostido; `Konfiguracja::WARUNKOWE`).
- Parametry niezatwierdzone: brak (`Konfiguracja::PROPOZYCJE` jest pusta; mechanizm jawnej wartości w produkcji pozostaje dla przyszłych progów).
- Limit żądania 32768 B wynika z kodowania procentowego: 2000 znaków 4-bajtowych (emoji) to ok. 24 KB; najgorszy legalny przypadek (wszystkie pola na maksimum) to ok. 25 KB, czyli z zapasem poniżej limitu (testy).

**Zatwierdzone parametry ≠ zgoda na uruchomienie produkcyjne.** Warunki wdrożenia (niżej) pozostają otwarte.

## Kopie zapasowe hostingu – wyłączenie bazy limitów (przygotowanie, bez zmian na Hostido)

Cel (D-278 pkt 6): dane limitów (pseudonimy IP HMAC i czasy) nie powinny być przechowywane w kopiach dłużej niż projektowe 24 h + 90 s.

**Stan rozpoznania (publiczne materiały Hostido, 2026-12-06; do potwierdzenia u dostawcy):**
- panel DirectAdmin, kopie JetBackup;
- pliki kopiowane co 24 h (plus kopie tygodniowe), bazy danych co 24/12/6 h zależnie od pakietu;
- retencja od 14 dni (NVME2) do 56 dni (NVME5/6).

Plik SQLite jest **plikiem na koncie**, więc trafia do kopii plików. Publiczna dokumentacja nie opisuje wyłączania katalogów z kopii przez klienta. Część stron pomocy i JetBackup nie była dostępna bez logowania, więc jest to „nieudokumentowane”, a nie „niemożliwe”.

**Przygotowanie po stronie aplikacji (gotowe):**
- Baza i znacznik instalacji mogą leżeć w **osobnym katalogu** poza publicznym, np. `~/kasiadent-dane/limity/` (`baza` w konfiguracji). W tym katalogu nie ma nic, co trzeba odtwarzać z kopii.
- Jeśli kopie obejmą znacznik, ale nie bazę, przywrócenie da `magazyn_utracony` → blokada wysyłki do `--inicjuj --po-utracie` (świadoma decyzja, a nie ciche zerowanie limitów).
- Jeśli kopie obejmą oba pliki, przywrócenie da starą bazę tej instalacji → 503 do najbliższego crona, a pierwsze czyszczenie usuwa wpisy starsze niż 24 h.

**Do ustalenia z Hostido przed wdrożeniem (projekt pytania – NIEWYSŁANY, wymaga zgody właściciela):**
> Czy na pakiecie [nazwa] można wyłączyć z automatycznych kopii JetBackup wybrany katalog konta poza `public_html` (np. `~/kasiadent-dane/`)? Jeśli tak – w jaki sposób (panel, zgłoszenie) i czy dotyczy to także kopii tygodniowych? Jeśli nie – jak długo przechowywane są kopie plików i czy można zlecić usunięcie wybranego pliku z istniejących kopii?

**Warianty do decyzji właściciela (żaden nie jest wdrożony):**
- (a) wyłączenie katalogu z kopii – jeśli dostawca to umożliwia;
- (b) akceptacja przechowywania w kopiach (14–56 dni) w weryfikacji prawnej (pseudonimy HMAC, bez treści wiadomości);
- (c) dodatkowo rotacja klucza HMAC: po usunięciu starego klucza pseudonimy w kopiach nie dają się powiązać z nowymi. Nie anonimizuje to danych w kopii – do oceny prawnej.

## Testy

```
php tests/run.php            # wszystkie
php tests/run.php limity     # filtr po nazwie
```

Testy używają fikcyjnych danych, atrapy transportu oraz lokalnej atrapy SMTP na `127.0.0.1` (`tests/serwer-testowy-poczty.php`) – żadna wiadomość nie opuszcza komputera. Test integracji z atrapą SMTP wymaga pliku `tests/serwer-testowy-poczty.php`; jeśli antywirus przeniesie go do kwarantanny, test jest raportowany jako pominięty. Pliki tymczasowe: `tests/tmp/` (w `.gitignore`; można usuwać ręcznie).

## Warunki przed wdrożeniem produkcyjnym (nierozstrzygnięte)

Wersja PHP dla WWW na Hostido i `pdo_sqlite`; lokalny system plików i katalog poza publicznym; możliwość crona co minutę; uprawnienia plików; jednorazowa inicjalizacja bazy (`--inicjuj`) po wgraniu; logi dostępu i kopie zapasowe Hostido (odpowiedź dostawcy w sprawie wyłączenia katalogu bazy z kopii); weryfikacja prawna retencji (w tym logów 30 dni); potwierdzenie crona co minutę (warunek zatwierdzenia `cron_max_cisza_s` i `cron_start_tolerancja_s`, D-280); otwarte ryzyko wyczerpania globalnego limitu 100 wysyłek / 24 h przez rozproszonych nadawców; RODO, Gmail, dane medyczne, umowy powierzenia, transfery poza EOG; konfiguracja poczty/DNS (niewykonana); akceptacja wyglądu prototypu i moduł JS; przegląd licencji PHPMailer.
