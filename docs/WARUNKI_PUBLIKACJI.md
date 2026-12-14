# Warunki uruchomienia produkcyjnego (stan: 2026-12-14)

Zbiorcza lista rzeczy, które muszą być rozstrzygnięte lub wykonane przed publikacją. Nie zmienia zasad zgód z `CLAUDE.md`. Wdrożenie, poczta i DNS wymagają osobnej zgody właściciela. Publikacja nastąpi jednocześnie w wersji PL i EN (D-296).

## 1. RODO i prawo
- [ ] Weryfikacja prawna polityk PL i EN, w tym retencji (logi 30 dni, dane limitów 24 h) i danych dotyczących zdrowia – pytanie 3 w `docs/PYTANIA_DO_PRAWNIKA.md`.
- [x] Umowa powierzenia z Hostido (hosting i poczta): nr 407/2026 z 14.12.2026 (D-307). Rozbieżność w § 2 ust. 3 – do oceny prawnej (pytanie 3).
- [ ] Gmail jako skrzynka odbiorcza: ocena prawna (pytanie 1 w `docs/PYTANIA_DO_PRAWNIKA.md`); formularz zabrania podawania danych o zdrowiu (D-213).
- [ ] Polityka prywatności zgodna z faktycznym przetwarzaniem (formularz, logi, limity, hosting, poczta). Strona ma `noindex`.
- [ ] Mapa Google na Kontakcie (D-304, D-305, wariant A – od 2026-12-13 na chronionym `/pre/`, nieopublikowana): ocena prawna zgody i ról (pytania: `docs/POLITYKA_PRYWATNOSCI_PROPOZYCJA.md` pkt 9) oraz uzupełnienie polityk PL i EN **przed publikacją**. Jeżeli zgoda jest wymagana – mechanizm zgody (D-216, D-217) albo wariant B. Przed publikacją także test mapy na prawdziwym telefonie (dotąd tylko emulacja).
- [ ] Cennik (D-306): weryfikacja prawna przed publikacją (D-188, `docs/WZORZEC_CENNIKA.md` pkt 6). Cennik od 2026-12-13 na chronionym `/pre/`, nieopublikowany.
- [ ] **Otwarte – do potwierdzenia przez właściciela przed publiczną publikacją:** czy opłata za znieczulenie miejscowe (50 zł) jest doliczana do cen usunięcia zęba mlecznego w znieczuleniu powierzchniowym (220 zł) i nasiękowym (260 zł). Nie przyjmujemy żadnego z wariantów; nowe objaśnienia na stronie wymagają akceptacji (`docs/CENNIK_2026-12.md`).
- [ ] Licencje i zgody do fotografii (D-255), w tym fotografia w obrazie Open Graph (D-289).
- [ ] Polityka prywatności EN (D-300 D2): weryfikacja prawna tłumaczenia przed publikacją, razem z wersją PL. Wersja EN zawiera dopisek o pierwszeństwie wersji polskiej.
- [ ] Polityki PL i EN – wersje robocze Z1–Z9 do weryfikacji prawnej (D-302, PR #57); potem osobne zatwierdzenie ostatecznych tekstów.
- [ ] Tożsamość administratora i inne obowiązkowe oznaczenia na stronie a tryb „Wykluczenie nazwiska” (D-303): ocena prawna. Do tego czasu dane pozostają bez zmian.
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
- [ ] Odstępstwo LiteSpeed dla `/404.html` (D-299) i `/en/404.html` (rozszerzenie D-301, tylko ten adres): przez kilkanaście sekund po obsłużeniu 404 adres może zwracać 200 ze stroną błędu zamiast 301 → `/404` / `/en/404`. Przed publiczną publikacją sprawdzić na docelowej domenie:
  - kody odpowiedzi `/404.html`, `/404`, `/en/404.html`, `/en/404` i nieistniejących adresów PL i EN;
  - indeksowanie: `noindex, follow`, brak `/404.html` i `/en/404.html` w `sitemap.xml` i w raportach Search Console po uruchomieniu.
  Jeżeli odstępstwo obejmie inne adresy albo wpłynie na działanie strony, przedstawić rozwiązanie do akceptacji. D-228 bez zmian.
- [x] Dokument błędu wersji EN (D-300, D-301) – wariant W3 wdrożony i sprawdzony na `/pre/` (LiteSpeed, 2026-12-08):
  - LiteSpeed pomija `ErrorDocument` w bloku `<If>`, dlatego dokument błędu EN jest w osobnym `en/.htaccess` (wyłącznie `ErrorDocument 404 /en/404.html`), bez dyrektyw `mod_rewrite`. PR #55 scalony, generatory zmienione (kopie i sumy sprzed zmian: `narzedzia/kopie-przed-404en-20261208/`).
  - Wynik na `/pre/`:
    - 404 z bajtowo dokładną stroną błędu EN dla nieistniejących adresów `/en/…`, także zagnieżdżonych, z `.html` i `/en/404`;
    - 404 PL dla pozostałych, także `/enx/…`;
    - przekierowania 301 bez zmian, nagłówki dziedziczone;
    - bez hasła 401; oba pliki `.htaccess` → 403;
    - `kontrola-pre` 32/0, kontrola W3 56/0, bez hasła 1092 zapytania OK.
- [ ] Dokument błędu EN na docelowej domenie: powtórzyć kontrolę 404 PL i EN po wdrożeniu produkcyjnym (razem z D-299/D-301).

## 5. Kopie zapasowe
- [x] Zapytania do Hostido nie wysyłamy i nie czekamy na odpowiedź (D-308). Zapis historyczny: `docs/HOSTIDO_ZAPYTANIE_KOPIE.md`.
- [x] Standardowe kopie pakietu NVME 2 (do 14 dni wstecz), bez wyłączania katalogów i dodatkowej rotacji klucza (D-308); opis w polityce do oceny prawnej.
- [x] ModSecurity włączone, bez zmian konfiguracji logów (D-309).

## 6. Wygląd, treść i wydajność – decyzje
- [x] Tekst alternatywny obrazu OG zatwierdzony (D-292).
- [x] WOFF2 z podzbiorem i `srcset` hero – scalone (#45, D-293, D-294).
- [x] Landmark paska CTA i usuwanie komentarzy wewnętrznych – scalone (#45).
- [x] Lokalny etap optymalizacji wydajności zakończony (D-295).
- [ ] Kompletna wersja angielska (D-296) – warunek publikacji. Przygotowana lokalnie (D-300): 19 adresów EN, teksty robocze do akceptacji w `docs/EN_PAKIET_AKCEPTACJI.md`. Przełącznik widoczny i prowadzi do odpowiednika strony (D-300 D3).
- [ ] Akceptacja zbiorczego pakietu tekstów EN (D-300 D1) i weryfikacja medyczna treści EN (jak dla PL).
- [ ] Końcowe testy witryny PL + EN (na `/pre/`), w tym na prawdziwym telefonie (cennik i mapa: dotąd tylko emulacja), w Safari i Firefoksie.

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
- [ ] Wydanie do publikacji zbudowane generatorem, przetworzone przez `wydanie/optymalizuj.py`, a w trybie „Wykluczenie nazwiska” dodatkowo przez `wydanie/wykluczenie_nazwiska.py buduj` (pełny wynik optymalizacji nie jest wtedy publikowany; kandydat PL: `produkcja-opt-20261207-e`; pełny kandydat PL + EN: `produkcja-opt-20261208-en-e`, wariant /pre/ `pre-20261208-en-e` – wdrożony na `/pre/` 2026-12-08; bajtowo równy en-d, a od en-c różni się tylko `.htaccess` i `en/.htaccess` – 120 plików PL identycznych).
- [ ] Tryb „Wykluczenie nazwiska” (D-303, `docs/WYKLUCZENIE_NAZWISKA.md`) – do odwołania publikuje się tylko wydanie z `wykluczenie_nazwiska.py buduj`, a nie bezpośredni wynik optymalizacji. Na `/pre/` od 2026-12-13, 20:10: `cennik-main-a0f008b` (tryb „wykluczenie”, z mapą i cennikiem D-306; `docs/PLAN_WDROZENIA_PRE_CENNIK.md`). Na produkcji nic nie wdrożono. Kontrola: `wydanie/kontrola_wydania.py`.
- [ ] Wdrożenie produkcyjne: narzędzia w `wydanie/prod/` gotowe i sprawdzone na atrapie; połączenie domyślnie zablokowane (zgody w `autoryzacja.txt` i wpisy w rejestrze). Ręczne wgrywanie plików omija blokadę trybu.
- [ ] Osobna zgoda właściciela na wdrożenie, konfigurację poczty i DNS.
- [ ] Osobna zgoda na jednoczesną publiczną publikację PL + EN (D-296).

## 9. Zadania z wcześniejszych decyzji i nowe dokumenty (dopisane 2026-12-14, Pakiet A)
- [x] Zdjęcie „Diagnostyka RTG”: obecne zostaje, wymiana nie blokuje publikacji (D-310). Prawa do jego publicznego wykorzystania – razem z pozostałymi fotografiami.
- [ ] CEIDG: adres gabinetu w Redzie (warunek z D-222; wydruk z 2026-12-04 go nie zawierał).
- [ ] Lokalizacja serwerów (warunek z D-222 pkt 3): publiczna informacja Hostido wskazuje serwerownię w Gdańsku – do uznania przez właściciela.
- [ ] Prawdziwe urządzenia: kontrast hero Endodoncji w Safari (D-156), dolny pasek a pola formularza na iPhonie (D-182), klawiatura w Safari (D-195), cennik w czytniku ekranu (D-193).
- [ ] Weryfikacja medyczna artykułów bloga i daty publikacji (D-192, D-195) – w rejestrze brak potwierdzenia zamknięcia; pola `datePublished` są puste.
- [ ] Dane strukturalne `BlogPosting` z rzeczywistymi datami (D-074, D-195) – generator ich jeszcze nie tworzy; po ustaleniu dat nowe wydanie.
- [ ] Rozstrzygnięcie FAQ (decyzja 23, D-086, D-195).
- Otwarte decyzje właściciela: `docs/DECYZJE_PRZED_PUBLIKACJA.md`. Przebieg uruchomienia, DNS i telefony: `docs/URUCHOMIENIE_PRODUKCJI.md`; procedura techniczna: `docs/WDROZENIE_PRODUKCYJNE.md`; kolejność i odpowiedzialność: `docs/HARMONOGRAM_PUBLIKACJI.md`; prawnik: `docs/PYTANIA_DO_PRAWNIKA.md`; Hostido: `docs/HOSTIDO_ODPOWIEDZI.md`; utrzymanie: `docs/MONITORING_PLAN.md`.

