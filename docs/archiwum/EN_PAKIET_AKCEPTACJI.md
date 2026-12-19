# Wersja angielska – pakiet do oceny właściciela (D-300)

**Stan:** 2026-12-08, po kontrolach warunkowej akceptacji E-1 (pkt 8). **Teksty EN są robocze** (D-300 D1). Do akceptacji właściciela nie trafiają do publikacji. Dokument zbiera w jednym miejscu teksty, podgląd, wyniki testów, ryzyka i decyzje. Nie zmienia zatwierdzonych decyzji ani zasad zgód z `CLAUDE.md`.

## 1. Jak ocenić pakiet

1. **Teksty PL i EN obok siebie:** `kasiadent-witryna/en-20261208/pakiet/teksty-pl-en.html` (poza repozytorium). Strona ma 19 par plików `content/*_pl.md` i `content/*_en.md`, każdą ze statusem.
2. **Etykiety interfejsu:** `docs/UI_LABELS_PL_EN.md`, sekcja „Do akceptacji – etykiety robocze wersji EN”. Obejmuje okruszki, galerię, cennik, formularz i komunikaty JS, 404 oraz tekst alternatywny OG.
3. **Podgląd stron:**
   - prototypy EN: `kasiadent-prototypy/podstrony/en/` (otwierane jak strony PL, np. `en/index.html`);
   - zrzuty pełnych stron EN przy 390 i 1440 px: `kasiadent-witryna/en-20261208/zrzuty-a/` (38 plików);
   - kandydat wydania PL + EN: `kasiadent-witryna/produkcja-opt-20261208-en-c/public_html` (wariant `/pre/`: `pre-20261208-en-c`). Lokalnie można go uruchomić na Apache (`en-20261208/skrypty/stanowisko-en.py`).
4. **Poprawki** proszę przesłać w jednej wiadomości (rekomendacja D1 z `docs/archiwum/PLAN_WERSJA_EN.md`). Wprowadzę je w gałęzi `content/en-teksty` i ponownie zbuduję strony.

## 2. Teksty

Język: angielski brytyjski (en-GB). Tłumaczenie zachowuje sens, zakres usług i poprawność medyczną PL, bez nowych twierdzeń, cen i obietnic. Ceny są w PLN, jak w PL.

| Strona (plik `content/…`) | Adres EN | Status EN |
|---|---|---|
| `strona-glowna` | `/en/` | bez zmian – zatwierdzony (D-141); treść sprawdzona z aktualnym PL |
| 7 usług (`stomatologia-zachowawcza`, `leczenie-kanalowe-pod-mikroskopem`, `protetyka`, `stomatologia-estetyczna`, `profilaktyka`, `stomatologia-dziecieca`, `diagnostyka-rtg`) | `/en/services/…` | bez zmian – zatwierdzone (D-141); PL od tego czasu bez zmian treści |
| `kontakt` | `/en/contact` | bez zmian – zatwierdzony; etykiety formularza i godzin – sekcja „Do akceptacji” w `UI_LABELS_PL_EN.md` |
| `cennik` | `/en/pricing` | **zaktualizowany:** metadane; nazwa kategorii „Microscope-assisted root canal treatment” (jak w menu); pozycje fluoryzacji i usunięta pozycja wybielania – zgodnie z aktualnym PL; zdanie o leczeniu prywatnym i płatnościach |
| `o-mnie` | `/en/about` | **zaktualizowany:** układ sekcji jak w PL, linki do usług, teksty alternatywne zdjęć, galeria; historyczna nazwa uczelni „Medical Academy of Gdańsk (now the Medical University of Gdańsk)” (polecenie właściciela) |
| `pierwsza-wizyta` | `/en/first-visit` | **zaktualizowany:** metadane, linki w treści jak w PL, doprecyzowanie NFZ |
| 3 artykuły blogu | `/en/blog/…` | **zaktualizowane:** metadane, autor i pola techniczne jak w PL; status „working version (D-300)” |
| `uslugi` | `/en/services` | **nowy** |
| `blog` | `/en/blog` | **nowy** |
| `polityka-prywatnosci` | `/en/privacy-policy` | **nowy** – z dopiskiem „In case of any discrepancy, the Polish version prevails.” (D2); bez nowych zobowiązań; `noindex, follow` jak PL |
| `strona-404` | `/en/404` | **nowy** |

**Rozwiązania językowe do świadomej akceptacji:**
- Godziny w formacie brytyjskim 12-godzinnym: „Monday: 9:00 am–6:00 pm”, „Thursday: 1:00 pm–7:00 pm”.
- Telefon w formacie międzynarodowym `+48 505 518 718` (D-146, D-147). Adres z dopiskiem „Poland”.
- „NFZ” z objaśnieniem: „we do not offer services funded by Poland's National Health Fund, NFZ”.
- Link do Map: „Find us on Google Maps”, przycisk „Get directions”.
- Formularz: przykład e-maila `name@example.com`. Przykład telefonu tylko w formacie `+48 123 456 789`, bo krajowy format PL nie jest naturalny dla obcokrajowców. Walidacja bez zmian: oba formaty są nadal akceptowane.
- Nagłówek Endodoncji ma 3 frazy wyróżnienia zamiast 4 w PL (naturalny szyk angielski). Struktura strony i wygląd są te same.

**Wiadomość do gabinetu z formularza EN** pozostaje po polsku. Zawiera dodatkowy wiersz „Wersja językowa formularza: angielska (EN).”; temat jest stały, jak w PL (plan EN, E2).

## 3. Zakres techniczny (do przeglądu w PR)

**W repozytorium:**
- `content/` – teksty EN (gałąź `content/en-teksty`);
- `docs/UI_LABELS_PL_EN.md` – sekcja robocza;
- `wydanie/` – obsługa `/en/`:
  - etykieta landmarku paska CTA po angielsku;
  - `srcset` hero także na `/en/`;
  - reguły `.htaccess` EN z prefiksem w wariancie `/pre/`;
  - kontrole EN w `kontrola-pre.py`;
- `backend/` – opcjonalne pole `jezyk=en` i oznaczenie w treści wiadomości; testy jednostkowe, test endpointu i nowy test e2e `backend/tests/e2e/integracja-js-en.cjs`;
- `docs/archiwum/WARUNKI_PUBLIKACJI.md`.

**Poza repozytorium (generatory, `kasiadent-podstrony-raport/narzedzia/`, kopie zapasowe w `kopie-przed-en-20261208/`):**
- `buduj-en.py` (nowy) – strony EN z prototypów PL: ta sama struktura, przetłumaczone teksty i etykiety, linki do odpowiedników EN; strona 404 EN; plik `assets/js/kontakt-formularz-en.js` (generowany z PL, zmienione tylko teksty);
- `kontrola-en.py` (nowy) – zgodność struktury EN z PL i brak polskich tekstów;
- `uslugi.json` – frazy nagłówków EN i treść strony „Services”;
- `buduj-witryne.py` i `buduj-witryne-produkcja.py` – flaga `--en`. Bez niej wynik PL jest bajtowo identyczny z poprzednim kandydatem.

**Warstwa SEO EN (D3):**
- wzajemne `hreflang` `pl` i `en` z odnośnikiem do siebie, bez `x-default`;
- własny canonical każdej wersji; `og:locale` `en_GB` i `og:locale:alternate`;
- `WebSite` z `inLanguage` `["pl-PL","en-GB"]`, bez osobnych typów `WebPage` (rekomendacja D3 z planu);
- okruszki JSON-LD EN zaczynają się od „Home”;
- `sitemap.xml` ma 34 adresy (17 PL i 17 EN, bez 404 i polityk);
- `robots.txt` bez zmian (D-284).

**Przełącznik języka** jest widoczny na wszystkich stronach i prowadzi do odpowiednika strony (D3, D-282 pkt 3). Nie zapamiętuje wyboru i nie przekierowuje automatycznie (D-070).

## 4. PL bez zmian – potwierdzenie

- Prototypy PL: 167 plików, sumy SHA-256 zgodne przed i po pracach (`kasiadent-witryna/en-20261208/sumy-pl-prototypy-przed.txt`).
- Generator produkcyjny bez `--en`: manifest identyczny z kandydatem `produkcja-20261206-214005`.
- Wydanie PL + EN względem kandydata PL `produkcja-opt-20261207-e`:
  - 19 stron PL różni się wyłącznie zatwierdzonymi elementami D3: linkami `hreflang`, widocznym przełącznikiem, `og:locale:alternate` i `inLanguage` w `WebSite` (strona główna);
  - poza HTML zmieniły się `.htaccess` (reguły EN), `sitemap.xml` (adresy EN) i moduł `kontakt-wysylka.js` (jeden wiersz, wysyła `jezyk=en` tylko z `<html lang="en">`; żądanie PL bez zmian, potwierdzone testem e2e);
  - raport: `en-20261208/kontrola-pl/roznice-pl-html-b.txt`.

## 5. Wyniki testów (lokalnie, D-168 poziom B; poziom C – na `/pre/` po scaleniu)

| Test | Wynik |
|---|---|
| Parzystość struktury EN ↔ PL (18 stron + 404), brak polskich tekstów, `lang="en"`, unikalne `id`, linki i zasoby (`buduj-en.py`, `kontrola-en.py`) | OK |
| Walidator HTML (vnu 26.11.20), 19 stron EN | 0 błędów |
| axe (WCAG 2.2 AA + best practice), 38 stron PL i EN, 390 i 1440 px | 0 naruszeń |
| Przewijanie poziome, 6 szerokości (320–1440 px), 38 stron | 0 |
| Wysokość nagłówka EN = PL przy każdej szerokości | OK (64 px do 1024, 84 px przy 1150 i 1440) |
| Przełącznik języka na każdej parze (cel 200, przeciwny język) | 0 problemów |
| Konsola | tylko oczekiwany status 404 na stronach błędu |
| Zawijanie przycisków i menu (heurystyka) | brak przypadków tylko w EN: te same elementy zawijają się w PL („Book a consultation” ↔ „Umów konsultację”, okruszki przy 320 px) |
| HTTP na lokalnym Apache (54 kontrole: 200, 301, 404 PL i EN, `/en` → `/en/`) | 54/54 |
| Formularz EN w przeglądarce (walidacja, `aria-invalid`, fokus, licznik, sukces, błąd, bez JS) | 11/11 |
| Backend PHP (jednostkowe, endpoint, bezpieczeństwo) | 106/106 |
| E2E EN z backendem i atrapą SMTP (oznaczenie EN, PL bez zmian, blokada wysyłki) | 11/11 |
| E2E PL (regresja po zmianie modułu wysyłki) | 26/26 |
| Testy skryptów wydania (`wydanie/`) | 29 OK, 1 pominięty (dowiązania symboliczne w Windows) |

**Wykorzystane wcześniejsze wyniki:** testy wizualne i dostępności stron PL (pliki PL bez zmian), testy infrastruktury `/pre/` Z3–Z5.

**Pominięte celowo:** Firefox i WebKit (wygląd bez zmian, te same arkusze), Lighthouse, ponowne pełne testy przeglądarkowe po usunięciu węzła `WebPage` (zmiana dotyczyła tylko JSON-LD; HTTP i formularz powtórzone na nowym wydaniu).

**Do wykonania po scaleniu, na `/pre/`:** `kontrola-pre.py` z blokiem EN, kontrola bez hasła, przeglądarka desktop i mobile, formularz EN (503 „wysylka”, 429), dokument błędu EN na LiteSpeed. Kontrola z hasłem wymaga hasła właściciela (ukryte pole, D-265).

## 6. Ryzyka

- **Dokument błędu `/en/` na LiteSpeed:** reguła `<If>` działa na lokalnym Apache, ale nie była sprawdzana na Hostido. Ryzyko jest w `WARUNKI_PUBLIKACJI.md`, pkt 4. Odstępstwo D-299 może dotyczyć także `/en/404.html`.
- **Treści medyczne i prawne EN:** wymagają weryfikacji medycznej (jak PL) i prawnej polityki prywatności (D2). *(2026-12-14: ocena modelu polityki przekazana – D-315; zostaje akceptacja tekstu i weryfikacja medyczna.)*
- **`paymentAccepted` w JSON-LD** gabinetu ma wartość po polsku („gotówka, karta, BLIK”), ponieważ ten sam węzeł `Dentist` obsługuje obie wersje.
- **Zdjęcie hero Diagnostyki RTG** – obecne zostaje także w EN (D-310).

## 7. Decyzje właściciela

| Nr | Kwestia | Rekomendacja |
|---|---|---|
| E-1 | Akceptacja pakietu tekstów EN i etykiet (D1) | **Warunkowa akceptacja 2026-12-08**; kontrole warunków wykonane (pkt 8). Do końcowej akceptacji |
| E-2 | Model JSON-LD | **Rozstrzygnięte 2026-12-08:** właściciel zaakceptował model z planu D-300 (bez osobnych węzłów `WebPage`) |
| E-3 | Scalenie PR-ów EN, a następnie wdrożenie PL + EN na `/pre/` (D-296, D-297) | Po akceptacji E-1: scalić, wdrożyć na `/pre/`, sprawdzić LiteSpeed i testy poziomu C |

## 8. Kontrole warunkowej akceptacji E-1 (2026-12-08)

| Nr | Polecenie | Wynik |
|---|---|---|
| 1 | Nazwa uczelni w „O mnie” EN | Wprowadzono „Medical Academy of Gdańsk (now the Medical University of Gdańsk)” (`content/o-mnie_en.md`). W wydaniu zmieniła się wyłącznie `en/about.html` (porównanie manifestów) |
| 2 | Zdjęcia 29, 35 i 58 | Są na stronach O mnie PL i EN, zgodnie z D-252 (kompletna galeria) i D-255 (potwierdzenie zgód i praw dla wdrożenia testowego). Nie obowiązuje żadne wyłączenie tych zdjęć. Wydanie zawiera 24 pliki pochodne sześciu zatwierdzonych zdjęć (48-b1, 29, 58, 35, 66, 67), bajtowo identyczne z kandydatem PL `produkcja-opt-20261207-e`. EN używa tych samych plików co PL i nie dodaje żadnego zdjęcia. Zdjęcia pacjentów (15114, 15121, 15123, 15125) i nieprzycięty portret 48 nie trafiły do wydania. Do publikacji obowiązuje warunek zgód i praw (`WARUNKI_PUBLIKACJI.md`, pkt 1; D-255 dotyczy wdrożenia testowego) |
| 3 | Polityka prywatności EN ↔ PL ↔ poczta Hostido → Gmail | EN wiernie oddaje PL, bez nowych zobowiązań. Różnice EN wynikają tylko z formy: dopisek o pierwszeństwie PL, „Poland” w adresie, telefon +48, nazwy urzędów i formy prawnej z polskim oryginałem. **Obie wersje** są niezgodne z modelem poczty D-261 w sekcjach 4, 6 i 7 oraz wymagają sprawdzenia w zakresie danych technicznych formularza. Treści prawnych nie zmieniałem; niezgodności zapisano jako warunek publikacji (`WARUNKI_PUBLIKACJI.md`, pkt 1) |
| 4 | Robocze pola `status` artykułów EN | Nie występują w HTML, metadanych, JSON-LD ani w innych plikach wydania i prototypów EN (wyszukanie „working version”, „medical review”, „translation approved”, „D-300”). Pola techniczne (`kolejnosc`, `zdjecie`, puste `datePublished`) też nie są publikowane |
| 5 | Spójność PL ↔ EN | 85/85 (`en-20261208/skrypty/spojnosc-pl-en.py`). Sprawdzone: telefony (`tel:`) i e-maile (`mailto:`) na 19 parach stron; widoczne numery (PL `505 518 718`, EN `+48 505 518 718`, ta sama liczba); NFZ na tych samych 3 parach (Cennik, Kontakt, Pierwsza wizyta); godziny Kontaktu (PL 9:00–18:00 i 13:00–19:00 = EN 9:00 am–6:00 pm i 1:00 pm–7:00 pm) i godziny w JSON-LD; brak innych godzin w witrynie; cennik – 41 pozycji, kwoty i wyceny indywidualne w tej samej kolejności, waluta PLN; formularz – te same pola i atrybuty (`type`, `required`, `maxlength`, `autocomplete`); logika i wyrażenia regularne walidacji JS identyczne poza tekstami; walidacja w backendzie niezależna od języka |
| 6 | Testy po poprawkach | Powtórzone tylko dla `en/about.html`: kontrola struktury EN ↔ PL i brak polskiego tekstu (`buduj-en.py`) – OK; vnu – 0 błędów; axe przy 390 i 1440 px – 0 naruszeń; przewijanie poziome przy 6 szerokościach – 0; konsola – 0 błędów. Dodatkowo spójność PL ↔ EN na nowym wydaniu – 85/85. Sumy 167 plików PL prototypów – zgodne. Pozostałe wyniki z pkt 5 bez zmian (pliki identyczne) |
