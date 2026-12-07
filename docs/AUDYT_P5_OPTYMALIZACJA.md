# Optymalizacja przedpublikacyjna – porównanie przed i po (2026-12-07)

Przed: kandydat `produkcja-20261206-214005`. Po: `produkcja-opt-20261207-a` (ten sam kandydat po `wydanie/optymalizuj.py`). Pomiary lokalne (Apache na `127.0.0.1`, kompresja i nagłówki według `.htaccess` danego wariantu, przekierowanie na HTTPS usunięte tylko w kopii testowej). Wyniki z sieci i hostingu produkcyjnego mogą być inne.

## Lighthouse (wydajność / dostępność / dobre praktyki / SEO; jeden przebieg na wariant)

| Strona | Urządzenie | Przed | Po | LCP przed → po | CLS przed → po | Transfer przed → po |
|---|---|---|---|---|---|---|
| Strona główna | mobile | 75/100/100/100 | 93/100/100/100 | 13,0 → 3,3 s | 0 → 0 | 2330 → 452 KB |
| Strona główna | desktop | 80/100/100/100 | 100/100/100/100 | 2,3 → 0,7 s | 0,182 → 0,033 | 2330 → 452 KB |
| Usługa (protetyka) | mobile | 75/100/100/100 | 93/100/100/100 | 11,4 → 3,3 s | 0,002 → 0,002 | 1954 → 406 KB |
| Usługa (protetyka) | desktop | 91/100/100/100 | 100/100/100/100 | 2,0 → 0,6 s | 0,005 → 0,005 | 1954 → 406 KB |
| Kontakt | mobile | 100/100/100/100 | 100/100/100/100 | 1,5 → 0,9 s | 0,001 → 0,001 | 1954 → 385 KB |
| Kontakt | desktop | 100/100/100/100 | 100/100/100/100 | 0,4 → 0,3 s | 0,006 → 0,006 | 1954 → 385 KB |
| Cennik | mobile | 100/100/100/100 | 100/100/100/100 | 1,5 → 0,9 s | 0 → 0,008 | 1938 → 379 KB |
| Cennik | desktop | 100/100/100/100 | 100/100/100/100 | 0,4 → 0,3 s | 0,009 → 0,009 | 1938 → 379 KB |

LCP 3,3 s na emulowanym telefonie (strona główna, usługa) pozostaje powyżej progu 2,5 s.

## Rozmiary plików

| Plik | Przed | Po |
|---|---|---|
| Source Serif 4 | TTF 1 209 508 B | WOFF2 256 140 B |
| Source Sans 3 | TTF 646 340 B | WOFF2 95 300 B |
| HERO | 434 056 B (4096 px) | 15 134 / 27 620 / 42 782 / 80 092 / 117 446 B (640–2560 px) + oryginał |

## Pozostałe kontrole (po optymalizacji)

| Kontrola | Wynik |
|---|---|
| Zrzuty całych stron, 19 stron × 390 i 1440 px | 36/38 identycznych co do piksela; na stronie głównej różni się tylko przeskalowanie HERO (ten sam kadr; piksele z różnicą > 16/255: 0,004% przy 1440, 0,055% przy 390) |
| Menu mobilne, galeria (powiększenie), pasek CTA | działają; pasek w tym samym miejscu i rozmiarze |
| axe-core, 390 i 1440 px | 0 naruszeń (przed: 18 uwag `region`) |
| Przewijanie poziome 320/390/768/1024/1440 px | brak |
| Linki, przekierowania, 404 | 108 adresów wewnętrznych bez błędów; `/.htaccess` → 403 (oczekiwane) |
| Walidacja HTML (vnu) | bez błędów; 22 te same ostrzeżenia przed i po |
| Formularz (środowisko testowe, atrapa SMTP, CSP z `.htaccess` dodane do strony Kontakt) | 14/14; wstrzyknięty skrypt zablokowany |
| Naruszenia CSP i błędy konsoli | brak |
| Nagłówki, kompresja, cache | 117 plików: zgodne z założeniem, bez HSTS; strona 404 ma nagłówki, ale nie jest kompresowana (domyślne zachowanie Apache dla stron błędów) |
| Ponowne sprawdzenie pliku z pamięci podręcznej | 116/116 odpowiedzi 304 po poprawce (przed poprawką 41 skompresowanych plików wracało w całości) |
| Formularz przez Apache (nagłówki od serwera, PHP przez proxy), blokada ramek | zaliczone |
| Blokady D-154/D-259 | 31/31 bez błędów |
| Treści, telefon, e-mail, godziny, adres | zgodne (jedyne zgłoszenie to znany fałszywy alarm – notatka redakcyjna w `uslugi_pl.md`) |
| Testy `wydanie/` | 9/9 |

Testów jednostkowych backendu nie powtarzano – kod `backend/` się nie zmienił.

## Poprawka po kontroli końcowej

Apache dopisuje `-gzip` do ETag skompresowanej odpowiedzi i nie rozpoznaje go przy kolejnym zapytaniu. Dodana reguła `RequestHeader edit "If-None-Match"` w `.htaccess` to naprawia. Na Hostido trzeba to potwierdzić (serwer może być inny niż lokalny Apache).

## Nie sprawdzono

Zachowania nagłówków, kompresji i cache na Hostido; HTTPS i HSTS; Safari, Firefox i urządzeń fizycznych; prawdziwej poczty; wydajności w sieci produkcyjnej.

## Ograniczenia

- Czcionki są podzbiorami (łaciński z rozszerzeniami i symbole). Znaki z innych alfabetów wyświetlą się czcionką systemową.
- Nazwy wewnętrzne plików czcionek zmienione na „KD Sans 3” / „KD Serif 4” (wymóg SIL OFL dla zmodyfikowanej czcionki z zastrzeżoną nazwą).
- Telefony o gęstości 3× nadal pobierają duży wariant HERO, bo pionowy kadr pokazuje tylko część szerokości zdjęcia.
- Komentarze usuwane są z plików publicznych (`public_html`); prywatna część backendu poza katalogiem WWW nie jest przetwarzana.
