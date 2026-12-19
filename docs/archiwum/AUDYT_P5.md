# Audyt przedpublikacyjny P5 – kandydat produkcyjny z formularzem P3

Data: 2026-12-06. Zakres: lokalny kandydat `kasiadent-witryna/produkcja-20261206-214005/` (19 stron, 114 plików, bez elementów testowych), zbudowany generatorem D-286 z opcjami `--modul-formularza` i `--obraz-og`. **Kandydat jest niewdrożony.** Surowe wyniki: `kasiadent-witryna/audyt-p5-20261206/`.

Ważne ograniczenia: pomiary wykonano lokalnie (Apache 2.4 z `.htaccess` kandydata, Microsoft Edge, bez kompresji transferu i bez HTTPS). Nie zastępują testu na docelowym hostingu.

## Wyniki

| Obszar | Wynik |
|---|---|
| Walidacja | Nu Html Checker: 19 stron HTML i 10 arkuszy CSS – 0 błędów. JavaScript: tylko kontrola składni (`node --check`, 5 plików) – brak lintera. |
| Dostępność (axe-core, WCAG 2.2 A/AA + dobre praktyki) | 0 naruszeń WCAG na 19 stronach przy 390 i 1440 px. Jedna uwaga „dobrej praktyki” (`region`): dolny pasek „Umów wizytę” na mobile poza landmarkiem – 18 stron (nie dotyczy Kontaktu, gdzie paska nie ma). |
| Responsywność | 19 stron × 5 szerokości (320, 390, 768, 1024, 1440 px): brak poziomego przewijania; brak błędów konsoli (poza oczekiwanym 404 strony błędu). |
| Lighthouse (lokalnie, throttling mobilny) | Dostępność, dobre praktyki i SEO: 100 na 8 pomiarach (index, kontakt, usługa, cennik × mobile/desktop). Wydajność: cennik 100/100, kontakt 99 mobile / 100 desktop, **usługa 75 mobile / 91 desktop, strona główna 72 mobile / 88 desktop**. |
| Linki, przekierowania, 404 | 103 unikalne adresy wewnętrzne z całej witryny: wszystkie 200 i bez przekierowań. 182 kontrole poprawne: HTTP→HTTPS i host kanoniczny jednym skokiem 301, `.html`, końcowy ukośnik i `index.html` → 301 na adres kanoniczny, `/404` i nieistniejące adresy → prawdziwy 404 z `noindex`. |
| SEO / AEO / GEO | canonical zgodny z sitemap (17 adresów, bez 404 i polityki), Open Graph kompletny (w tym `og:image` 1200×630, SHA-256 zgodny z D-289), JSON-LD poprawny (Dentist ze `logo` na stronie głównej i Kontakcie, BreadcrumbList; bez ocen i opinii), `robots.txt` w wariancie B (5 grup), meta robots tylko na 404 i polityce, jeden `h1`, bez zduplikowanych `id`, obrazy z alt i wymiarami. |
| Treści i dane | 451 akapitów z zatwierdzonych `content/*_pl.md` odnalezionych w stronach (0 różnic poza notatkami redakcyjnymi). W całej witrynie wyłącznie: tel. 505 518 718, drkasiadent@gmail.com, ul. Osadnicza 3/B33, godziny pn 9:00–18:00 i czw 13:00–19:00 (tylko Kontakt). |
| Blokady | 31 pozycji w `uslugi.json`: pliki istnieją, sumy zgodne, kopie poprzednich wersji obecne; kontrola D-259 przechodzi. |
| Formularz i backend | Testy backendu 103/103; test integracji JS + backend 26/26; smoke test kandydata (desktop i mobile, backend w trybie TEST, atrapa SMTP): 10/10; `composer audit --locked`: brak znanych podatności; brak sekretów w kandydacie i repozytorium. |

## Rzeczywiste problemy i rekomendacje (do decyzji)

1. **Wydajność mobilna (LCP).** Kandydat dostarcza czcionki jako pełne pliki TTF (Source Serif 4: 1,2 MB, Source Sans 3: 0,65 MB; razem 1,86 MB) bez WOFF2, a na stronie głównej jedną fotografię hero 4096 px (434 KB) bez `srcset`. Lokalnie bez kompresji daje to LCP 11–13 s w symulacji wolnego łącza. Sama kompresja serwera obniży czcionki do ok. 0,79 MB (zmierzone gzip −9). Rekomendacja: WOFF2 z podzbiorem łacińskim (bez zmiany kroju) i warianty `srcset` hero. Zmiana plików CSS i zasobów wymaga zgody właściciela. Nie wprowadzono.
2. **Nagłówki bezpieczeństwa.** `.htaccess` nie ustawia `Content-Security-Policy`, `X-Content-Type-Options`, `Referrer-Policy`, `frame-ancestors` ani HSTS. Rekomendacja: ustawić po weryfikacji możliwości Hostido; HSTS dopiero po sprawdzeniu HTTPS na wszystkich adresach.
3. **Kompresja i cache.** Trzeba włączyć gzip/brotli i długie `Cache-Control` dla `assets/`, czcionek i obrazów (po stronie Hostido lub `.htaccess`).
4. **Pasek CTA bez landmarku (mobile, 18 stron).** Uwaga dobrej praktyki axe, nie naruszenie WCAG. Zmiana HTML zatwierdzonych stron wymaga zgody.
5. **Komentarze wewnętrzne w zatwierdzonych plikach** (np. „NIEWDROŻONY” w nagłówku `kontakt-wysylka.js`, „DO ZATWIERDZENIA” w `d/style.css`) trafiają do wydania. To tylko komentarze. Rekomendacja: usuwać komentarze w generatorze produkcyjnym albo zaktualizować nagłówek modułu.
6. **`.htaccess` i pliki `.ht*`** – lokalny Apache z minimalną konfiguracją serwował `.htaccess`. Standardowe konfiguracje hostingu tego zakazują, ale trzeba to sprawdzić po wdrożeniu.
7. **Mapa Google** usunięta z Kontaktu (D-105/D-177 – po weryfikacji prawnej); zostaje link do Map Google.

## Czego nie sprawdzono

HTTPS, HSTS i certyfikatu; zachowania na Hostido (PHP, cron, uprawnienia, `.htaccess`, kompresja); Safari i urządzeń fizycznych; wysyłki prawdziwej poczty (celowo, D-290); wydajności z siecią produkcyjną; przeglądu prawnego (RODO, licencje fotografii).
