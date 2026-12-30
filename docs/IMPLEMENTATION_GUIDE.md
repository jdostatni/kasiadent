# Wdrożenie dr KASIA DENT — aktualny punkt startowy

> **Po publikacji (18.12.2026):** zacznij od `docs/UTRZYMANIE.md`.

**Stan dokumentacji: 2026-11-15.** Dokument operacyjny dla Claude Code. Nie stanowi zgody na wdrożenie, merge, deployment, zakup hostingu ani modyfikację zatwierdzonych treści.

## Obowiązujące od 2026-12-12

- **Strony O mnie (D-351, D-352):** tryb „Wykluczenie nazwiska” zakończony; publikuje się wyłącznie wydanie z pełnymi stronami O mnie PL i EN (`wydanie/komplet_o_mnie.py`, `wydanie/pre/komplet.sh`). Produkcja (stan 2026-12-28, po publikacji D-354): pełne strony O mnie, sitemapa 34 adresy, pakiet 2 opublikowany 29.12 (D-357, D-358): mapa i odnośniki do wizytówki Google. Cennik PL i EN zaktualizowany i opublikowany 29.12 (D-361, D-362). Biogram O mnie PL i EN zaktualizowany 29.12 (D-359, D-360).
- **Polityka prywatności (D-302):** w `docs/archiwum/POLITYKA_PRYWATNOSCI_PROPOZYCJA.md` są wyłącznie wersje robocze; treści w `content/` bez zmian.

## Hierarchia źródeł prawdy

1. `CLAUDE.md` — zasady pracy, zakres uprawnień, technologia i wymóg odrębnej zgody na merge.
2. `docs/DECISIONS.md` — **oficjalny, append-only rejestr zatwierdzonych decyzji właściciela** (D-001 i kolejne; decyzje rozmowy 56–118 jako D-002–D-064).
3. `content/docs/DECISIONS_1-55.md` — historyczny rejestr decyzji rozmowy 1–55, wraz z późniejszą akceptacją tłumaczeń EN i mapy URL. Nie nadpisywać historii.
4. `content/docs/URL_MAP_PL_EN.md` — zatwierdzona mapa tras PL/EN, w tym artykułów i polityki prywatności.
5. `content/*_pl.md` i `content/*_en.md` — zatwierdzone treści; zmiany wymagają osobnej akceptacji.
6. `content/docs/CONTENT_AUDIT.md` — audyt, w tym historyczne uwagi oraz aktualizacja po akceptacji tłumaczeń; czytać najnowsze sekcje.
7. `content/WYMAGANIA_DLA_CLAUDE.md` — **archiwalne** wymagania; nie nadpisują powyższych decyzji.

## Najważniejsze wiążące decyzje

- **Technologia:** początkowo statyczny HTML/CSS/JS, bez Astro i bez obowiązkowego kroku build (decyzja rozmowy 3; CLAUDE.md).
- **PL/EN:** najpierw kompletna strona PL i jej publikacja na hostingu, dopiero potem wersja EN (D-169, pkt 1 i 5; kolejność dalszych prac wg D-189). Nowsza decyzja D-169 zmienia w tym zakresie wcześniejszą zasadę jednoczesnego startu z 1-55, pkt 52. Tłumaczenia EN zatwierdzone przez właściciela; weryfikacja medyczna pozostaje zadaniem przed publikacją. Stosować zatwierdzoną mapę URL.
- **Hosting:** Hostido/ViperHost lub inny wybór dopiero przed publikacją (56 C).
- **Testy:** prywatna wersja `https://www.kasiadent.pl/test/` z Basic Auth, wspólnym kontem, `noindex`, poza sitemap; wersja EN `/test/en/`; formularz oznaczony TEST (60 C, 65 A, 66 A, 110 A). **Wariant B decyzji 60 (wyłącznie lokalnie) został zastąpiony wariantem C w ramach tej samej decyzji D-006; status D-006 pozostaje bez zmian (Zatwierdzona).** Stan P2 (2026-12-05): witryna PL wdrożona tymczasowo na `https://host126812.xce.pl/test/` (D-256); kontrola po zalogowaniu 18/18, aktualizacja i wycofanie sprawdzone. Aktualizacja fotografii (2026-12-05): na `/test/` działa wydanie `wydanie-20261205-183747` z HERO 3 (D-257) i kadrem B1 (D-258); szczegóły w sekcji „Budowanie wydania i skrypty nieaktualne”. Adres docelowy z D-006 po dodaniu domeny i konfiguracji DNS.
- **Publikacja:** po zatwierdzonej checkliście, testach i osobnej zgodzie; kontrolowane przejście na domenę główną, rollback i 14 dni wzmożonej kontroli (74–78).
- **Formularz (stan z 2026-12-06):** obowiązkowe imię, e-mail, **telefon** i wiadomość (D-050); bez załączników i bez obowiązkowego pola polityki prywatności (D-212, D-260); zatwierdzone ostrzeżenie i klauzula informacyjna (D-213); PHP, PHPMailer i uwierzytelniony SMTP Hostido, odbiorca `kontakt@kasiadent.pl` z przekierowaniem na dotychczasowy Gmail gabinetu (D-214, D-261); zabezpieczenia wg D-215 i D-263; sukces tylko po przyjęciu wiadomości przez SMTP (D-267). Nie zbierać szczegółów leczenia. Szczegóły i warunki: sekcja „Formularz kontaktowy – pakiet P3”. *Zapis historyczny (nie stosować): Formspree, obowiązkowe zaznaczenie polityki, odbiorca `drkasiadent@gmail.com`, treść checkboxa – zastąpione przez D-212, D-214, D-260 i D-261.*
- **Wzorzec formularza:** nagłówek „Napisz do nas”, pola jedno pod drugim, przycisk „WYŚLIJ WIADOMOŚĆ”; użytkownik pokazał zrzut jako wzorzec układu (checkbox z linkiem do polityki – zapis historyczny, usunięty w D-260; klauzula z linkiem nad przyciskiem). Nie przenosić jego kolorystyki ani stylu jako automatycznie zatwierdzonej identyfikacji wizualnej.
- **Kontakt:** godziny przyjęć **tylko na stronie Kontakt** (92 B). Telefon na telefonach jako `tel:`, na komputerach jako zwykły tekst (90 B). Adres i parking według zatwierdzonego Markdown.
- **Blog:** bez dat publikacji na stronie i kartach (81 B), autor widoczny jako `dr KASIA DENT` (82 B); bez wyszukiwarki, powiązanych artykułów, przycisków udostępniania (84 A, 85 B, 88 B). Nowe artykuły wymagają akceptacji PL/EN i metadanych (77 A).
- **Nawigacja:** bez przycisku „Powrót na górę” (87 B), bez sekcji „Poznaj pozostałe usługi” (86 B), aktywna pozycja menu, hamburger z Escape i kliknięciem poza menu, sticky CTA. Bez dedykowanego linku „Przejdź do treści” (96 B); **możliwy konflikt z celem WCAG 2.2 AA**, do sprawdzenia i rozstrzygnięcia, bez jednostronnego nadpisywania decyzji.
- **SEO:** Reda, pobliskie miejscowości/wsie, Rumia i Wejherowo; bez dopisywania nazw na siłę. Wizytówka Google do utworzenia. Canonical, hreflang, sitemap.xml, 301, HTTPS, Open Graph, Search Console.
- **Jakość:** WCAG 2.2 AA jako cel, testy wielu przeglądarek i urządzeń, Lighthouse >=90 w czterech kategoriach na mobile i desktop; Lighthouse nie dowodzi WCAG.
- **Bezpieczeństwo:** honeypot, minimalny czas wypełnienia i ograniczenie częstotliwości wysyłania (D-215, D-263; bez Turnstile i reCAPTCHA na start – zapis o Turnstile historyczny, zastąpiony przez D-215), logi bez treści wiadomości, nagłówki CSP/HSTS, 2FA, backup hostingu i GitHub, monitoring HTTPS/uptime.
- **Proces:** każda aktualizacja przez PR i zgodę przed merge; poprawki z testów w uporządkowanym rejestrze; CI zostało zatwierdzone w D-049 (kontrola linków, podstawowej poprawności HTML oraz testów przy każdym PR), **ale nie zostało jeszcze zaimplementowane**; realizacja nastąpi na właściwym etapie technicznym. Nie instalować narzędzi ani zależności bez odrębnej zgody.

## Budowanie wydania i skrypty nieaktualne (D-259)

- **NIEAKTUALNE – nie używać:** `generuj-p1.py`, `przenies-p2-5.py`, `przenies-k5.py`, `przenies-c3.py`, `przenies-bp2.py`, `przenies-o2.py` (`kasiadent-podstrony-raport/narzedzia/`, poza repozytorium). Kończą się błędem przy każdej opcji; blokady nie usuwać, wycofywanie zmian wyłącznie za zgodą właściciela i z aktualnych kopii.
- **Wydanie:** wyłącznie `buduj-witryne.py`. Warunek budowy: wszystkie blokady plików z `kasiadent-zrodla-witryny/podstrony/` w `uslugi.json` zgodne (pliki istnieją, sumy zatwierdzone), w tym obowiązkowa blokada strony głównej `podstrony/index.html`. Przy niezgodności nic nie jest zapisywane.
- **Zmiana zablokowanego pliku:** tylko po akceptacji właściciela, jako kontrolowana aktualizacja (D-154): kopia poprzedniej wersji, wpis w „poprzednie”, nowa suma. Kontrola niczego nie aktualizuje sama.
- **Granice kontroli:** nie obejmuje stron i fotografii bez blokady w `podstrony/`; starsze katalogi `wydanie-*` mogą zawierać poprzednie fotografie – wysyłać tylko wskazane, aktualne wydanie.
- **Stan `/test/` (2026-12-05):** wydanie `wydanie-20261205-183747` (19 stron, 108 plików), wysłane `wdroz-test.sh`. Względem poprzedniego: `index.html` i `o-mnie.html` (odwołania do fotografii, wysokość B1) oraz wymiana plików fotografii: HERO 3 4096 × 2304 i B1 480/720/960/1280. `.htaccess` bez zmian.
- **Kontrola po wdrożeniu (tylko zmienione strony i fotografie):** 108/108 plików na serwerze zgodnych z wydaniem; po zalogowaniu 13/13 (obie strony, pięć nowych WebP, brak błędów obrazów, `noindex`); bez hasła i z błędnym hasłem 401 (odpowiedź 401 serwera LiteSpeed nie zawiera `X-Robots-Tag`). Wygląd desktop i telefon porównany lokalnie (Edge) na plikach wydania: układ bez różnic. Pełnego audytu nie wykonano.
- **Przywrócenie poprzedniej wersji `/test/`** (cofa fotografie D-257/D-258 na serwerze – tylko na polecenie właściciela), w Git Bash z katalogu `kasiadent-podstrony-raport/narzedzia`, z kluczem w agencie SSH: `bash wdroz-test.sh wycofaj poprzednie-20261205-183809`. Zastępowana wersja trafia do `~/wydania/wycofane-<czas>`; ponowne włączenie: `wycofaj` z tą nazwą. Po operacji sprawdzić 401 bez logowania.

## Formularz kontaktowy – pakiet P3 (D-260–D-280, 2026-12-06)

- **Zatwierdzone (decyzje):** D-260 (bez obowiązkowego pola polityki, klauzula, rozmieszczenie tekstów); D-261 (skrzynka `kontakt@kasiadent.pl`, przekierowanie na dotychczasowy Gmail gabinetu; **częściowo zastępuje D-214 pkt 4 i zdanie w pkt 5**, reszta D-214 w mocy); D-262 (retencja 180 dni, miesięczny ręczny przegląd); D-263 (parametry antyspamowe: 3 s, 3 wysyłki/60 min i 5/24 h z IP, 100/24 h globalnie, dane limitów do 24 h); D-264 (brak JavaScriptu, środowisko testowe); D-265 (lokalny PHP i Composer, kod w repozytorium, sekrety poza nim); D-266 (blokady Kontaktu po implementacji); D-267 (wymagania wysyłki); D-268 (zatwierdzone teksty: brak JavaScriptu, informacja testowa); D-269 (temat, treść i nadawca wiadomości e-mail); D-270 (semantyka liczników antyspamowych); D-271 (zasada dodatkowej ochrony endpointu – progi i architektura **jeszcze niezatwierdzone**); D-272 (zgoda na lokalną przenośną instalację PHP i Composer na warunkach); D-273 (odstępstwo od warunku D-272: PHP 8.3 NTS x64 lokalnie przed potwierdzeniem PHP WWW – obowiązek weryfikacji PHP WWW przed wdrożeniem pozostaje); D-274 (kierunek ochrony endpointu: SQLite, limity per IP, Origin; progi niezatwierdzone); D-275 (wygląd prototypu oczekuje na akceptację); D-276 (osobny pakiet CA z certyfikatem Nortona wyłącznie dla lokalnego PHP i Composer); D-277 (oznaczenie TEST w treści e-maila); D-278 (retencja: pełne ruchome okno, cron co minutę i czyszczenie przy żądaniu, projektowa retencja operacyjna do 24 h + 90 s; częściowo zastępuje D-263 w zakresie maksymalnej retencji); D-279 (kierunek techniczny: tylko urlencoded, bez limitu IPv6 /48).
- **Wdrożone:** niewdrożone. Formularz na `/test/` jest statyczny i **nie wysyła wiadomości** (po poprawnym wypełnieniu zawsze komunikat błędu, nigdy sukces – D-179); D-280 (zbiorcze zatwierdzenie 17 parametrów zabezpieczeń; limit żądania 32768 B; cron warunkowo) nadal zawiera stary checkbox i stare ostrzeżenie. Lokalny prototyp (P3.3, `kasiadent-zrodla-witryny/podstrony-test-p3-kontakt/`, poza Git) zawiera zatwierdzone teksty D-268 i **czeka na akceptację wyglądu**; nie zastępuje aktywnych plików. **Lokalnie zainstalowane (2026-12-06, poza repozytorium, `C:\Kuguar\Strona\kasiadent-narzedzia\`):** PHP 8.3.37 NTS x64 (`php-8.3.37-nts-x64\`, SHA-256 zgodna z `releases.json` php.net) z lokalnym `php.ini` oraz Composer 2.11.3 (`composer-2.11.3\composer.phar`, SHA-256 zgodna z getcomposer.org); rozszerzenia sprawdzone: openssl 3.0.22, mbstring, PDO i pdo_sqlite (SQLite 3.54.1, tryb WAL i `secure_delete` działają), curl, zip, intl, fileinfo. PHPMailer **niezainstalowany**. **Wersja PHP WWW na Hostido niepotwierdzona** (D-273 pkt 3: weryfikacja przed wdrożeniem obowiązkowa; CLI Hostido: 8.3.37). Composer łączy się z Packagist przez HTTPS z włączoną weryfikacją TLS dzięki osobnemu pakietowi `cacert-norton.pem` (oryginalny `cacert.pem` bez zmian; D-276) – program Norton skanuje ruch TLS; pakiet dotyczy wyłącznie lokalnego PHP i Composer, bez zmian Nortona, Windows i magazynu systemowego; nie używać go do ruchu z sekretami. `composer diagnose`: połączenia i audyt OK (kontrola kluczy podpisu `self-update` – brak, nieużywana).
- **Do przedstawienia przed implementacją backendu (propozycje oczekujące na akceptację):** mechanizm automatycznego usuwania danych limitów przy braku ruchu, max. 24 h (D-270 pkt 10); architektura, progi i retencja dodatkowej ochrony endpointu (D-271); plan domeny i poczty (MX, SPF, DKIM, DMARC, przekierowanie – bez zgody na wykonanie); procedura miesięcznego przeglądu (D-262); wybór wersji PHPMailer (D-272 pkt 7). Zamknięte: semantyka liczników (D-270), teksty brak-JS i informacji testowej (D-268), temat i treść wiadomości (D-269), oznaczenie TEST (D-277).
- **Warunki przed uruchomieniem formularza dla rzeczywistych pacjentów (blokady publikacji, niepotwierdzone):** podstawa prawna przetwarzania i usunięcie checkboxa; postępowanie z danymi dotyczącymi zdrowia otrzymanymi w wiadomościach; warunki korzystania z bezpłatnego Gmaila w gabinecie stomatologicznym (nie uznawać za zgodny z RODO automatycznie); role dostawców i wymagane umowy powierzenia; umowa powierzenia z Hostido; ewentualne transfery poza EOG; lokalizacja serwerów i kopii zapasowych; przetwarzanie pseudonimizowanych identyfikatorów IP i retencja danych antyspamowych oraz logów; realizacja retencji korespondencji; zgodność polityki prywatności z faktyczną konfiguracją poczty.
- **Warunki techniczne przed publikacją:** domena `kasiadent.pl` poza Hostido (MX wskazuje poza hosting) – skrzynka i przekierowanie wymagają konfiguracji domeny i poczty po osobnej zgodze; test doręczenia do Gmaila (D-077) z komputera i telefonu; kontrola braku elementów demonstracyjnych (D-179); weryfikacja WebKit/Safari (D-182). **Otwarte warunki hostingowe i prawne (D-278, D-279):** wersja PHP WWW na Hostido; `pdo_sqlite` w PHP WWW; lokalny (nie sieciowy) system plików katalogu domowego; katalog poza `public_html`; możliwość uruchamiania crona co minutę (niepotwierdzona); uprawnienia plików; logi dostępu i kopie zapasowe Hostido; weryfikacja prawna retencji; pozostałe warunki RODO z listy powyżej.
- **2026-12-14:** warunki prawne dotyczące Gmaila, mapy, danych identyfikacyjnych oraz formularza i polityki – pozytywna odpowiedź przekazana przez właściciela (D-312–D-315). Aktualna lista warunków: `docs/archiwum/WARUNKI_PUBLIKACJI.md`; starsze zapisy poniżej są historyczne.

### Ochrona endpointu – tabela v4 (stan backendu z PR #39; D-263, D-270, D-271, D-274, D-278, D-279, D-280)

Kolumna „Status”: **zatwierdzone** – decyzja właściciela (numer decyzji); **warunkowo** – zatwierdzone pod warunkiem spoza kodu; **propozycja** – szczegół niezatwierdzony (w implementacji konfigurowalny, w produkcji wymaga jawnej wartości lub pozostaje poza zakresem). **Zatwierdzone ustawienia projektowe nie są zgodą na uruchomienie produkcyjne** – obowiązują blokady wymienione niżej.

| # | Zabezpieczenie | Zasada / wartość w backendzie | Status |
|---|---|---|---|
| 1 | Rozmiar żądania | `max_rozmiar_zadania_b` = **32768 B**; `Content-Length` i faktyczna długość sprawdzane przed parsowaniem, 413 | **zatwierdzone (D-280)** |
| 2 | Typ i metoda | tylko POST i `application/x-www-form-urlencoded` (wielkość liter i parametry dowolne); `multipart/form-data` i inne – 415; inna metoda – 405 | **zatwierdzone (D-279)** |
| 3 | Origin | dodatkowa kontrola (D-274); `Origin`, przy braku `Referer`, musi wskazywać host z konfiguracji (w produkcji tylko `https`, bez localhost i adresów IP); niezgodny – 403; brak obu – dozwolone, ale limity pkt 4–5 × `bez_origin_wspolczynnik` | kierunek: **zatwierdzone (D-274)**; współczynnik 0,5: **zatwierdzone (D-280)** |
| 4 | Dopuszczone żądania POST z jednego IP | `zadania_ip_10min` = 20, `zadania_ip_24h` = 60; niezależne od limitu wysyłek; 429 z `Retry-After` | **zatwierdzone (D-280)** |
| 5 | Niepoprawne żądania z IP (walidacja, honeypot, czas < 3 s, zły podpis) | `niepoprawne_ip_60min` = 10; własny licznik, nie zużywa limitu wysyłek (D-270) | **zatwierdzone (D-280)** |
| 6 | Wysyłki | z IP: 3 / 60 min i 5 / 24 h; **globalnie 100 / 24 h**; minimalny czas wypełnienia 3 s; semantyka D-270 (atomowa rezerwacja przed SMTP, błąd SMTP nie zwalnia limitu) | **zatwierdzone (D-263, D-270; potwierdzone w D-280)**; ryzyko wyczerpania limitu globalnego przez rozproszonych nadawców – **otwarte** |
| 7 | Ochrona przed zablokowaniem formularza | licznik globalny liczy tylko żądania dopuszczone przez pkt 4–5; po przekroczeniu `presja_zadan_na_min` = 120 / min – **tryb obniżony** na `tryb_obnizony_s` = 300 s (3 POST / 10 min na IP – dolna granica wymuszona w konfiguracji; nie dotyczy limitów wysyłek), potem obowiązkowa przerwa `tryb_obnizony_przerwa_s` = 300 s; brak blokady globalnej | **zatwierdzone (D-280)** |
| 8 | Współbieżność | krótkie transakcje `BEGIN IMMEDIATE`, `busy_timeout` 2 s; rezerwacja limitu przed SMTP, SMTP poza transakcją | **zatwierdzone (D-270)** |
| 9 | Adres IP | wyłącznie `REMOTE_ADDR`; IPv4 pełny adres; IPv6 w prefiksie `ipv6_prefiks` = 64; **bez dodatkowego limitu /48** | /64: **zatwierdzone (D-280)**; /48: niezatwierdzony (D-279) |
| 10 | Pseudonimizacja i znacznik czasu | HMAC-SHA256, klucze poza repozytorium i `public_html`; ręczna rotacja z oknem nakładania dwóch kluczy ≤ 24 h; znacznik bezstanowy (bez cookies i bez zapisu), ważny od 3 s do `znacznik_max_wiek_s` = 7200 s, wielokrotne użycie nie omija limitów | HMAC i 3 s: **zatwierdzone (D-263)**; 7200 s: **zatwierdzone (D-280)**; rotacja – propozycja |
| 11 | Retencja i okno | pełne ruchome okno 24 h; usuwanie dopiero po wygaśnięciu okna; cron co minutę + czyszczenie przy każdym żądaniu; projektowa retencja operacyjna do 24 h + 90 s; pomiar największego wieku wpisu; brak deklaracji gwarancji usunięcia przy długotrwałej awarii crona | **zatwierdzone (D-278)**; wymaga weryfikacji prawnej i potwierdzenia crona co minutę na Hostido |
| 12 | Kontrola crona (fail closed) | znacznik życia crona zapisuje wyłącznie `bin/czyszczenie.php`; cisza dłuższa niż `cron_max_cisza_s` = 180 s albo brak crona po `cron_start_tolerancja_s` = 300 s od pierwszego żądania → 503 i brak wysyłki; w produkcji kontrola obowiązkowa | **warunkowo (D-280)** – cron co minutę na Hostido niepotwierdzony; mechanizm fail closed: D-278 |
| 13 | Tryb SQLite | `journal_mode=DELETE`, `secure_delete=ON`, `synchronous=FULL`; plik `0600` w katalogu `0700` poza `public_html` | kierunek zatwierdzony (D-274); szczegóły – propozycja |
| 14 | Pola formularza | `imie_max_znakow` = 100, `email_max_znakow` = 254, `telefon_max_znakow` = 40 (serwer); wiadomość ≤ 2000 znaków (D-118) | **zatwierdzone (D-280; D-118)** |
| 15 | Logi | tylko zdarzenia techniczne (czas i kod) bez IP, treści, imienia, telefonu i e-maila (D-058); `logi_retencja_dni` = 30 | **zatwierdzone jako ustawienie projektowe (D-280)**; weryfikacja prawna – warunek produkcji |
| 16 | Konfiguracja produkcyjna | produkcja nie uruchomi się bez jawnie ustawionych parametrów niezatwierdzonych i z nadpisaną wartością zatwierdzoną; ścieżki poza katalogiem publicznym; SMTP tylko szyfrowany i uwierzytelniony | zabezpieczenie implementacyjne (PR #39) |
| 17 | Kopie zapasowe | baza w katalogu wyłączonym z kopii Hostido, jeśli możliwe; inaczej retencja kopii do ustalenia | warunek prawny, **otwarty** |

Dodatkowo: wiersze globalnego licznika wysyłek nie zawierają identyfikatora IP (tylko znacznik czasu); dane limitów nie zawierają treści wiadomości.

**Zatwierdzone parametry (D-280) a otwarte warunki wdrożenia.** Parametry w tabeli są ustawieniami projektowymi. Nadal obowiązują i blokują uruchomienie dla prawdziwych pacjentów: RODO, Gmail, dane medyczne, umowy powierzenia, transfery danych, weryfikacja prawna retencji (w tym logów 30 dni), konfiguracja SMTP, poczty i DNS; Hostido – wersja PHP WWW, `pdo_sqlite`, lokalny system plików, katalog poza `public_html`, cron co minutę, uprawnienia, logi dostępu, kopie zapasowe; akceptacja wyglądu prototypu i budowa modułu JS; przegląd licencji PHPMailera.

### PHPMailer (propozycja, NIEZATWIERDZONA) i oznaczenie TEST (zatwierdzone, D-277)

- **PHPMailer – rekomendowana wersja 7.4.1** (2026-12-04): licencja LGPL-2.1-only; wymaga PHP ≥ 5.5 oraz `ext-ctype`, `ext-filter`, `ext-hash` (zalecane `mbstring`, `openssl`; wszystkie obecne w PHP 8.3 lokalnie). Wersje poniżej 7.4.0 objęte są 8 poradnikami bezpieczeństwa z 2026-12-04 (m.in. wstrzykiwanie nagłówków), dla 7.4.1 Packagist nie wykazuje poradników; wydanie jest bardzo świeże – przy instalacji przypiąć dokładną wersję w `composer.lock` i sprawdzić ponownie. Konsekwencje licencji LGPL (biblioteka bez modyfikacji) – do weryfikacji prawnej. Nie zainstalowano.
- **Oznaczenie TEST w treści e-maila (zatwierdzone, D-277):** pierwszy wiersz wiadomości testowej: „[TEST] Wiadomość z formularza testowego. To nie jest zgłoszenie pacjenta.”, następnie pusty wiersz i dalej wzorzec D-269; w produkcji wiersz nie występuje. Oznaczenie wynika z konfiguracji serwera.

## Rzeczy niewykonane i blokery publikacji

- Sama paczka `content/` zawiera Markdown, nie gotową witrynę HTML.
- Brak gotowych indeksów `/uslugi` i `/blog`; budować z zatwierdzonych treści, bez tworzenia nowych opisów bez zgody.
- Brak wersji EN polityki prywatności/cookies i strony 404 (D-229); treści PL zatwierdzone (D-222, D-225); strona HTML polityki wygenerowana lokalnie w pakiecie P1, wygląd zaakceptowany i zablokowany (D-250); formularz Kontaktu do zgodności z D-212 i D-213 – pakiet P3 w toku (D-251, D-260–D-267; backend niewdrożony); zdjęcia O mnie 29, 35 i 58 – zgody i prawa potwierdzone przez właściciela, wdrożone na /test/ (D-252, D-255); strona 404: wygląd zatwierdzony (D-233), test HTTP 404 przed publikacją (sekcja 404-PL). Korekta fotografii (2026-12-05): HERO 3 4096 px na stronie głównej PL (D-257) i kadr B1 portretu na O mnie (D-258) wdrożone w lokalnych materiałach i na `/test/` (wydanie `wydanie-20261205-183747`).
- Do potwierdzenia RODO: usługa formularza, zakres danych, podstawa przetwarzania i brzmienie checkboxa; mapa Google i ewentualne cookies. *[2026-12-06: checkbox usunięty, usługa zewnętrzna zastąpiona PHP/SMTP – D-260, D-261; potwierdzenie prawne nadal warunkiem publikacji formularza dla pacjentów.]*
- Potrzebne: ostateczna grafika Hero, zaakceptowana grafika Open Graph, licencje fontów, konfiguracja hostingu, uwierzytelnienie /test/, konfiguracja DNS/HTTPS, monitoring i backup.
- Zweryfikować możliwy konflikt 96 B z WCAG 2.2 AA; nie deklarować zgodności bez audytu.
- Ustalenia o domenie, URL i SEO są wymaganiami do wdrożenia, nie potwierdzeniem działania na produkcji.

## Minimalna checklista przed oddaniem do akceptacji

1. Zgodność tras z `content/docs/URL_MAP_PL_EN.md`; linki wewnętrzne, menu i breadcrumbs PL/EN.
2. Zgodność treści z zatwierdzonym Markdown; brak samodzielnych zmian copy i danych medycznych.
3. Formularz z wymaganym telefonem, **bez checkboxa polityki prywatności** (D-260; wcześniejsze brzmienie historyczne); testy poprawnej wysyłki, błędów, antyspamu, trybu TEST i RODO.
4. Testy mobile/desktop, klawiatury, dostępności, czytelności, WCAG, Lighthouse i ładowania obrazów.
5. HTTPS, przekierowania 301, canonical, hreflang, robots.txt, sitemap.xml, schema.org, Open Graph, GSC.
6. Backup/rollback, monitoring, ochrona /test/ hasłem, noindex i brak testowych URL w sitemap.
7. Ostateczny przegląd właściciela i **osobna zgoda na merge oraz deployment**.
8. Polityka prywatności PL (D-222–D-224): warunki przed publikacją, wszystkie nieodhaczone:
   - [ ] potwierdzenie aktualizacji CEIDG o adres gabinetu w Redzie (wydruk z 2026-12-04 go nie zawiera; wydruku nie przechowujemy w repozytorium);
   - [ ] umowa powierzenia z Hostido obejmująca hosting i pocztę, zawarta przed przetwarzaniem rzeczywistych danych osobowych;
   - [ ] potwierdzenie lokalizacji serwerów, zasad retencji logów i kopii zapasowych (zdanie o serwerach w Polsce, sekcja 7 treści);
   - [ ] warunki przetwarzania danych przez Gmail i podstawy transferu poza EOG (sekcja 7 treści);
   - [ ] podstawy prawne i zasady postępowania w przypadku danych dotyczących zdrowia otrzymanych w wiadomościach (sekcja 4 treści);
   - [ ] weryfikacja cookies, localStorage, połączeń zewnętrznych i logów na etapie testowania gotowej strony;
   - [ ] zgodność treści polityki z konfiguracją produkcyjną;
   - [ ] aktualizacja polityki przed uruchomieniem GA4 lub IQdental (zdanie w sekcji 9 treści o braku celów analitycznych);
   - [ ] audyt SEO przed publikacją (SEO.md, punkt 12.5).

## Zasada postępowania przy rozbieżnościach

Nie edytuj historycznych decyzji ani zatwierdzonych tekstów „dla spójności”. Stosuj nowszą wyraźnie zatwierdzoną decyzję, odnotuj konflikt i przedstaw go właścicielowi, jeśli nie da się go rozstrzygnąć bez nowej decyzji.

## Aktualizacja zatwierdzonych decyzji 119–191 (2026-11-15)

- Pełna treść decyzji: `docs/DECISIONS.md`, wpisy D-065–D-137. Wcześniejsze rozbieżności rozstrzygają nowsze decyzje: 181 A dopuszcza link „Przejdź do treści” widoczny przy fokusie klawiatury (zamiast 96 B); 184 B odkłada rozwój Google Business Profile na po uruchomieniu strony (zamiast 63 B).
- **Bezwzględna bramka projektowa:** przed pisaniem właściwej witryny Claude Design przygotowuje **trzy rzeczywiste, wyraźnie różne wizualne szkice strony głównej**, każdy desktop + mobile. Nie wystarczą opisy tekstowe. Stosować zatwierdzone treści, logo i kolorystykę; wykorzystać istniejący skill UI/UX Pro Max i ewentualne inne sprawdzone, dostępne skille. Instalacja nowych narzędzi wymaga osobnej zgody. Na tym etapie **nie** przygotowywać makiet podstron usług (189 B). Właściciel ocenia i może połączyć elementy propozycji; **bez jego akceptacji nie zaczynać implementacji**.
- Dopiero po akceptacji koncepcji: HTML/CSS/JS, etapami i osobnymi PR (180 A). Pierwszy etap: wspólny układ i homepage PL; wersja EN dopiero po publikacji PL (D-169); kolejne: pozostałe strony PL, integracje i testy. Merge oraz deployment wymagają osobnych zgód.
- **Blog:** bez widocznych dat; w metadanych `BlogPosting.datePublished` rzeczywiste daty: mycie zębów 2026-11-15, leczenie kanałowe 2026-11-20, licówki 2026-11-25. Dat przyszłych nie deklarować jako już opublikowanych przed faktyczną publikacją. Blog rozwijać regularnie dla ruchu organicznego, bez CMS; każdy artykuł zatwierdzany PL/EN.
- **Strategia:** wszystkie siedem usług równorzędne (182 B), lokalne SEO skoncentrowane na Redzie i naturalnych odniesieniach do Rumi/Wejherowa (183 A), Google Business Profile po starcie strony (184 B), Search Console na start, GA4 później (186 A).
- **Kontakt i prywatność:** Google Maps ładuje się bezpośrednio na Kontakcie (159 B), ale wyłącznie po weryfikacji zgodności z wymogami prywatności; jeśli wymagana zgoda, należy ją obsłużyć przed załadowaniem mapy, a konflikt przedstawić właścicielowi. Formularz z wymaganymi polami i zabezpieczeniami z wcześniejszych decyzji (zakres zabezpieczeń i checkboxa – zapis historyczny, patrz D-215, D-260, D-263); bez automatycznych odpowiedzi, z zachowaniem danych po błędzie. Nie dodawać osobnego komunikatu o pilnych przypadkach (149 B). Numer PL bez +48, EN z +48 (151 B).
- **Mobile i dostępność:** dolny CTA stale widoczny, ale nie zasłania treści ani formularza (168 A); sticky header stale widoczny (165 A); dopuszczony dyskretny skip link po fokusie (181 A); cel WCAG 2.2 AA pozostaje.
- **Operacje:** żadnych automatycznych deploymentów po merge, staging /test/ chroniony hasłem i oddzielnie zatwierdzany; testy realnego doręczenia formularza PL/EN na desktop/mobile; pełny odbiór i osobna zgoda na produkcję.

**Uwaga do wcześniejszych akapitów tego przewodnika:** w razie sprzeczności z niniejszą aktualizacją stosować nowsze decyzje 119–191, bez przepisywania historycznych zapisów.

## Aktualizacja 2026-12-04 (korekty po review PR #28): decyzje D-212–D-221

- **Zastąpione wpisy (status „Zastąpiona przez”):** D-002 → D-218 (hosting); D-003 → D-214 (technologia i odbiorca formularza); D-051 → D-212 (zgody); D-055 → D-215 (antyspam); D-176 → D-213 (formularz PL); D-208 (wpis z PR #28) → D-213 i D-214.
- **Częściowe zmiany bez zmiany statusu (D-204, pkt 4):** D-052 (adres odbiorcy, D-214; Reply-To bez zmian); D-018 (treść ostrzeżenia, D-213); D-139 i D-140 pkt 1 (wybór hostingu, D-218); D-177 pkt 1 i 3 (mapa, D-220); D-210 (mechanizm zgód, D-216). Wpisy z 1-55 (pkt 17, 18, 20) są historyczne i nie są zmieniane.
- **Nadal obowiązuje bez zmian:** D-132 (GA4 odłożone), D-050 (telefon obowiązkowy), D-057 (przesyłanie po weryfikacji RODO), D-077 (test dostarczenia), D-207, D-209, D-211.
- **Punkty wcześniejsze tego przewodnika:** „Hosting”, „Formularz”, „Bezpieczeństwo” (Turnstile) w sekcji „Najważniejsze wiążące decyzje” oraz „Kontakt i prywatność” w sekcji „Aktualizacja 119–191” są historyczne w zakresie opisanym powyżej oraz w D-260–D-267 (2026-12-06); obowiązują nowsze wpisy.
- **Zatwierdzone teksty nieaktualizowane:** wzorzec formularza (`docs/WZORZEC_KONTAKTU.md` pkt 4) i zatwierdzone treści podstron nadal zawierają poprzednie ostrzeżenie. Zmiana wymaga osobnego zadania wdrożeniowego; zatwierdzonych tekstów nie zmienia się „dla spójności”. *[Zaktualizowane 2026-12-06: wzorzec pkt 4 zmieniony zgodnie z D-213 i D-260 w ramach P3.2.]*
- **Kwestie otwarte (bez decyzji):**
  - podstawa prawna przetwarzania danych z formularza; zachowanie checkboxa, jeżeli nie ma innej podstawy (D-212) *[2026-12-06: checkbox usunięty, podstawa robocza wg polityki, potwierdzenie prawne nadal warunkiem – D-260]*;
  - potwierdzenie w CEIDG: pełna nazwa działalności, adres rejestrowy, REGON (nieustalony);
  - IOD: potwierdzenie braku ustawowego obowiązku (warunek D-207);
  - finalna treść polityki prywatności i cookies PL/EN; finalne brzmienie retencji;
  - weryfikacja Hostido przed uruchomieniem: pakiet, poczta, PHP, SMTP, zabezpieczenia, umowa powierzenia (D-214, D-218);
  - wykrywanie duplikatów zgłoszeń (1-55, pkt 17) nie zostało ujęte w D-215;
  - progi i algorytmy zabezpieczeń antyspamowych (D-215) *[2026-12-06: progi ustalone w D-263; algorytmy do akceptacji przed implementacją]*;
  - zakres pól obowiązkowych poza D-050;
  - mechanizm zgód: wygląd i teksty (D-216); weryfikacja cookies, pamięci przeglądarki i połączeń zewnętrznych przed publikacją (D-217);
  - GA4: szczegółowa konfiguracja i weryfikacja ryzyka ujawniania informacji o zdrowiu przez URL i zdarzenia (D-209);
  - Google Maps: techniczny sposób osadzenia; relacja D-220 pkt 3 do wariantu odrzuconego w D-177; weryfikacja prawna;
  - podstawa zatwierdzenia GSAP, ScrollTrigger i Lenis: brak wcześniejszego wpisu w rejestrze (D-219);
  - IQdental: aktualizacja polityki i weryfikacja ochrony danych przed integracją (D-211).

## Aktualizacja 2026-12-04: polityka prywatności PL (D-222–D-224)

- Treść PL zatwierdzona jako wersja przedpublikacyjna: `content/polityka-prywatnosci_pl.md` (D-222). Ustawienia SEO i metadane: D-223. Priorytet SEO i audyt przed publikacją: D-224.
- Nadal otwarte: weryfikacja prawna (D-004); wersja EN; strona 404 (D-044; treść, metadane i wygląd zatwierdzone – D-233; test HTTP 404 przed publikacją – sekcja 404-PL poniżej); wygenerowanie i weryfikacja strony HTML polityki; warunki z pozycji 8 listy kontrolnej.
- Wpis „Rzeczy niewykonane i blokery publikacji” o braku treści polityki prywatności PL jest nieaktualny w tym zakresie. Wersja EN i strona 404 pozostają otwarte.

## Aktualizacja 2026-12-04: strona 404 PL (zadanie 404-PL, D-225–D-233)

- Zatwierdzone: treść PL `content/strona-404_pl.md` (D-225), kierunek wizualny (D-226), jeden przycisk powrotu (D-227), metaTitle, metaDescription i SEO (D-228). Wersja EN na etapie tłumaczenia całej strony (D-229).
- Warianty produkcyjny (`/`) i testowy (`/test/`) z jednego szablonu; ograniczony wyjątek od D-142 wyłącznie dla dokumentu 404; zmiana generatora i wpis w mapie URL: D-230–D-232.
- Wykonano lokalnie: prototyp `kasiadent-zrodla-witryny/podstrony-test-404-pl-2/` (`404.html` i `test/404.html`); pomiar przy 390, 768 i 1440 px (bez poziomego przewijania; przycisk menu i przycisk powrotu działają); metadane zgodne z D-228; odnośniki i zasoby wyłącznie absolutne z prefiksem; wyniki stron usług i strony zbiorczej bez zmian (sha256).
- Zatwierdzenie końcowego wyglądu: wykonane (D-233); prototyp zablokowany w `uslugi.json`. Nie wykonano: konfiguracja hostingu i `ErrorDocument`; ścieżki generatora i `normcase()` (następny zbiorczy pakiet).
- Obowiązkowy test przedpublikacyjny, nie wykonany w tym zadaniu (w środowisku `/test/` kod 404 potwierdzony w P2, 2026-12-05; produkcja – otwarte): kod HTTP 404 dla nieistniejącego adresu na hostingu (z `ErrorDocument`, bez przekierowania i bez kodu 200); działanie stylów, logo i odnośnika przy adresach o różnej głębokości; to samo w środowisku `/test/`.
- Stary folder `kasiadent-zrodla-witryny/podstrony-test-404-pl/` (pierwsza próba) ma nazwy plików małymi literami przez normalizację ścieżek (`normcase`); nie używać, do ręcznego usunięcia przez właściciela. Poprawny wynik: `podstrony-test-404-pl-2/`.
- Otwarte: stała `STRONA` w `generuj.py` wskazuje `D:/Temp/...` i nie istnieje na tym komputerze (D-231 pkt 4); decyzja właściciela przed kolejnymi generowaniami.
