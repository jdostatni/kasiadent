# Warunki uruchomienia produkcyjnego (stan: 2026-12-08)

Zbiorcza lista rzeczy, które muszą być rozstrzygnięte lub wykonane przed publikacją. Nie zmienia zasad zgód z `CLAUDE.md`. Wdrożenie, poczta i DNS wymagają osobnej zgody właściciela. Publikacja nastąpi jednocześnie w wersji PL i EN (D-296).

## 1. RODO i prawo
- [ ] Weryfikacja prawna retencji: logi 30 dni (`logi_retencja_dni`) i dane limitów (pseudonimy IP HMAC, okno 24 h).
- [ ] Umowy powierzenia przetwarzania z hostingiem (Hostido) i dostawcą poczty/SMTP.
- [ ] Gmail jako skrzynka odbiorcza: ocena transferu poza EOG i ryzyka danych zdrowotnych w wiadomościach (formularz zabrania ich podawania – D-213).
- [ ] Polityka prywatności zgodna z faktycznym przetwarzaniem (formularz, logi, limity, hosting, poczta). Strona ma `noindex`.
- [ ] Mapa Google na Kontakcie (D-105/D-177): ocena prawna i zgody przed osadzeniem; do tego czasu bez mapy.
- [ ] Licencje i zgody do fotografii (D-255), w tym fotografia w obrazie Open Graph (D-289).
- [ ] Polityka prywatności EN (D-300 D2): weryfikacja prawna tłumaczenia przed publikacją, razem z wersją PL. Wersja EN zawiera dopisek o pierwszeństwie wersji polskiej.
- [ ] Polityka prywatności PL i EN a model poczty D-261 (formularz → SMTP Hostido → kontakt@kasiadent.pl → automatyczne przekierowanie do Gmaila). Niezgodności wykryte 2026-12-08, treści nie zmieniano (zmiany sekcji 4, 6 i 7 wymagają osobnej akceptacji – D-261 pkt 7):
  - sekcja 4: wiadomości z formularza trafiają do skrzynki na Hostido i są przekierowywane do Gmaila; polityka wspomina tylko skrzynkę u dostawcy hostingu. Brak też informacji, czy na Hostido zostaje kopia (D-261 pkt 4 – do ustalenia);
  - sekcja 6: Google jest wskazany jako odbiorca tylko „w przypadku kontaktu za pośrednictwem adresu Gmail gabinetu”, a po przekierowaniu otrzymuje także wiadomości z formularza;
  - sekcja 7: przekazanie poza EOG dotyczy również wiadomości z formularza; podstawa i zabezpieczenia transferu do Google oraz zdanie o serwerach w Polsce (D-222 pkt 3) – do potwierdzenia;
  - sekcje 5 i 9: backend przechowuje pseudonimy IP (HMAC) do limitów (okno 24 h) i dziennik zdarzeń 30 dni, bez danych osobowych w treści, a kopie zapasowe Hostido mogą obejmować bazę limitów (pkt 5). Polityka mówi ogólnie o danych technicznych „przez okres niezbędny” – do oceny prawnej, czy wystarcza.

## 2. Poczta i SMTP
- [ ] Wybór dostawcy SMTP (szyfrowany, uwierzytelniony; produkcja nie przyjmie `secure: none` ani localhost).
- [ ] Skrzynka nadawcy i odbiorcy; hasło wyłącznie w `config/konfiguracja.php` poza Git i poza `public_html`.
- [ ] SPF, DKIM i DMARC dla domeny nadawczej; sprawdzenie dostarczalności do Gmaila.
- [ ] Jednorazowy test prawdziwej wiadomości po wdrożeniu (wymaga zgody).

## 3. DNS i domeny
- [ ] Rekordy dla `kasiadent.pl` i `www.kasiadent.pl`; host kanoniczny `www`.
- [ ] Certyfikat HTTPS na obu hostach; decyzja o HSTS dopiero po sprawdzeniu.
- [ ] Przekierowania domen dodatkowych (np. `drkasiadent.pl`) po stronie hostingu (`docs/SEO.md` pkt 3).

## 4. Konfiguracja Hostido
- [ ] PHP ≥ 8.3 z `pdo_sqlite`, `mbstring`, `openssl` dla WWW i dla crona.
- [ ] Cron co minutę (`bin/czyszczenie.php`) jako ten sam użytkownik co WWW; potwierdzenie warunkuje `cron_max_cisza_s` 180 i `cron_start_tolerancja_s` 300 (D-280).
- [ ] Baza, dziennik, `src/`, `bin/`, `config/`, `vendor/` poza `public_html` (katalog 0700, pliki 0600); `KD_KORZEN` ustawiony (np. `SetEnv`).
- [ ] `composer install --no-dev` i wgranie `vendor/`; jednorazowo `php bin/czyszczenie.php --inicjuj` (bez tego formularz zwraca 503).
- [ ] `mod_rewrite` i `AllowOverride` dla `.htaccess`; `.htaccess` i pliki `.ht*` niedostępne z WWW; `ErrorDocument 404`.
- [ ] Wymuszony HTTPS (sprawdzany na `/pre/`); kompresja gzip/brotli i cache dla zasobów; nagłówki bezpieczeństwa (`docs/AUDYT_P5.md`, pkt 2–3). Przygotowane w `.htaccess` przez `wydanie/optymalizuj.py`; na Hostido sprawdzić CSP, kompresję, cache i odpowiedzi 304.
- [ ] Retencja i dostęp do logów hostingu (logi dostępu).
- [ ] Odstępstwo LiteSpeed dla `/404.html` (D-299): przez kilkanaście sekund po obsłużeniu 404 adres może zwracać 200 zamiast 301 → `/404`. Przed publiczną publikacją sprawdzić na docelowej domenie:
  - kody odpowiedzi `/404.html`, `/404` i nieistniejących adresów;
  - indeksowanie: `noindex, follow`, brak `/404.html` w `sitemap.xml` i w raportach Search Console po uruchomieniu.
  Jeżeli odstępstwo obejmie inne adresy albo wpłynie na działanie strony, przedstawić rozwiązanie do akceptacji. D-228 bez zmian.
- [ ] Dokument błędu wersji EN (D-300) – **błąd na LiteSpeed potwierdzony na `/pre/` (2026-12-08), wariant poprawki do akceptacji:**
  - Obecna reguła `<If "%{REQUEST_URI} =~ m#^/en/#">ErrorDocument 404 /en/404.html</If>` działa na lokalnym Apache, ale LiteSpeed (Hostido) ją pomija: nieistniejące adresy pod `/pre/en/` dają 404 z **polską** stroną błędu.
  - Próba w osobnym katalogu `/pre/kd-proba-404en/` z jednorazowym hasłem (`/pre/` i `/test/` bez zmian; po próbie katalog przeniesiony do `~/wydania`). Nie działają: `<If … =~ m#…#>`, `<If … =~ /…/>` ani `<If … -strmatch …>`. `RewriteOptions Inherit` w `en/.htaccess` psuje adresy przekierowań 301.
  - **Wariant W3 (rekomendowany):** bez bloku `<If>`, osobny plik `en/.htaccess` wyłącznie z `ErrorDocument 404 /en/404.html`, bez dyrektyw `mod_rewrite`. Na LiteSpeed: 404 z treścią EN dla `/en/nie-ma`, `/en/nie-ma.html`, `/en/sub/nie-ma`, `/en/nie/ma/glebiej` i `/en/404`. Reguły 301 (`.html`, ukośnik, `/en`, `/en/index.html`) i adresy bez `.html` działają bez zmian. Bez hasła 401, `en/.htaccess` → 403, nagłówki (noindex, CSP, nosniff, cache) dziedziczone. Na lokalnym Apache wynik taki sam (54/54).
  - Odstępstwo D-299 dla `/en/404.html` w wariancie W3: 200 ze stroną błędu EN zaobserwowano tuż po `/en/404`, ale nie po zwykłym nieistniejącym adresie EN. D-299 obejmuje dziś tylko `/404.html` – do decyzji właściciela.
  - Implementacja: `wydanie/przedprodukcja.py` (odrzuca `<If>`, prefiks w `en/.htaccess`), `wydanie/pre/kontrola-pre.py`, testy. Generatory poza Git – propozycja zmiany do akceptacji. Kandydat `produkcja-opt-20261208-en-d` / `pre-20261208-en-d` (nie wdrożony).
  - Po akceptacji: zmiana generatorów, przebudowa zgodna sumami z en-d, wdrożenie na `/pre/` i ponowna kontrola poziomu C (część 404 EN).

## 5. Kopie zapasowe
- [ ] Wysłanie zapytania (zatwierdzone 2026-12-07; brakuje danych konta) i odpowiedź Hostido na zapytanie (`docs/HOSTIDO_ZAPYTANIE_KOPIE.md`): wyłączenie katalogu bazy z JetBackup, kopie historyczne, okres i miejsce przechowywania.
- [ ] Decyzja właściciela: wyłączenie katalogu (jeśli możliwe), akceptacja przechowywania w kopiach (14–56 dni według publicznych informacji Hostido) albo rotacja klucza HMAC (`backend/README.md`).

## 6. Wygląd, treść i wydajność – decyzje
- [x] Tekst alternatywny obrazu OG zatwierdzony (D-292).
- [x] WOFF2 z podzbiorem i `srcset` hero – scalone (#45, D-293, D-294).
- [x] Landmark paska CTA i usuwanie komentarzy wewnętrznych – scalone (#45).
- [x] Lokalny etap optymalizacji wydajności zakończony (D-295).
- [ ] Kompletna wersja angielska (D-296) – warunek publikacji. Przygotowana lokalnie (D-300): 19 adresów EN, teksty robocze do akceptacji w `docs/EN_PAKIET_AKCEPTACJI.md`. Przełącznik widoczny i prowadzi do odpowiednika strony (D-300 D3).
- [ ] Akceptacja zbiorczego pakietu tekstów EN (D-300 D1) i weryfikacja medyczna treści EN (jak dla PL).
- [ ] Końcowe testy witryny PL + EN (na `/pre/`).

## 7. Ryzyka otwarte
- [ ] Globalny limit 100 wysyłek / 24 h (D-263) może zostać wyczerpany przez rozproszonych nadawców; zabezpieczenie wymaga decyzji (rezerwa, alert, dodatkowa weryfikacja).
- [ ] Monitoring: cron i przegląd miesięczny (D-262), Search Console i Bing Webmaster po uruchomieniu.
- [ ] Plan wycofania wdrożenia i kopia poprzedniego stanu hostingu.

## 8. Proces
- [x] Akceptacja PR z dokumentacją (rejestr D-288–D-291, `docs/AUDYT_P5.md`, ten plik) – scalony (#44).
- [x] Akceptacja PR z optymalizacjami – scalony (#45).
- [x] Akceptacja PR z decyzjami D-292–D-295 – scalony (#46); etap P5 zamknięty.
- [x] Plan środowiska przedprodukcyjnego zatwierdzony (D-297).
- [x] Środowisko `/pre/`: etapy Z1–Z5 wykonane (`docs/PODSUMOWANIE_PRE_HOSTIDO.md`, D-299); kontrola crona po dobie wykonana 2026-12-08 – wszystkie kryteria OK. Z6 – osobna zgoda.
- [ ] Wydanie do publikacji zbudowane generatorem i przetworzone przez `wydanie/optymalizuj.py` (publikować tylko wynik optymalizacji; kandydat PL: `produkcja-opt-20261207-e`; kandydat PL + EN: `produkcja-opt-20261208-en-c`, wariant /pre/ `pre-20261208-en-c` – wdrożony na `/pre/` 2026-12-08; po akceptacji wariantu W3 dokumentu błędu EN: `produkcja-opt-20261208-en-d` / `pre-20261208-en-d`, różnica tylko `.htaccess` i `en/.htaccess`).
- [ ] Osobna zgoda właściciela na wdrożenie, konfigurację poczty i DNS.
- [ ] Osobna zgoda na jednoczesną publiczną publikację PL + EN (D-296).
