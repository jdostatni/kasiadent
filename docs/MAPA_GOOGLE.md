# Mapa Google na Kontakcie PL i EN – analiza i prototyp (2026-12-12)

**D-356 (2026-12-29): pakiet 2 (D-350) wznowiony** w repozytorium z nowym odnośnikiem wizytówki; do czasu publikacji produkcja ma mapę sprzed D-350 (D-304, D-305).

**Status: wariant A (D-304) z kodem plus i natywną wizytówką (D-305) scalony do `main` (PR #62, #63); wdrożony na chronione `/pre/` 2026-12-13 (`pre-mapa-20261213-a`, pkt 10); obecne wydanie `/pre/` (`cennik-main-a0f008b`) zachowuje mapę. `/test/` i produkcja bez mapy; publicznej publikacji nie było.** Publiczne uruchomienie wymaga rozstrzygnięcia prawnego (D-177 pkt 2, D-217, D-220) i osobnej zgody właściciela. Punkty 2–5 opisują analizę i prototyp sprzed decyzji; stan po decyzjach – pkt 6–9.

**Aktualny stan repozytorium (D-350, D-356):** ramka, odnośniki „Google Maps”, „Wyznacz trasę” i `hasMap` prowadzą do oficjalnej wizytówki Google – pkt 11 i 12. Punkty 1–10 są historyczne w zakresie punktu, kodu plus i adresów.

## 1. Dlaczego na `/pre/` nie było mapy (stan sprzed 2026-12-13)

Mapa nie zginęła – interaktywna nigdy nie powstała.

| Etap | Co się stało |
|---|---|
| D-105, D-119, D-177 | zatwierdzono interaktywną mapę pod warunkiem pozytywnej weryfikacji prawnej; do tego czasu reprezentacja demonstracyjna |
| D-178, D-179 (szablon Kontaktu) | w źródle jest szkic `mapa-demo`, bez połączenia z Google |
| D-253 (R4) | szkic zaakceptowany w środowisku testowym |
| D-286 pkt 2 (generator produkcyjny) | szkic jest **usuwany** w kandydacie produkcyjnym, „osadzenie mapy – po weryfikacji prawnej” (`buduj-witryne-produkcja.py`, warunek dla `kontakt.html` i `en/contact.html`) |
| `/pre/` | wdrażane jest to wydanie, więc Kontakt nie ma ani mapy, ani szkicu |

Weryfikacja prawna nie została dotąd wykonana (`docs/archiwum/WARUNKI_PUBLIKACJI.md`, pkt 1).

**2026-12-14:** właściciel przekazał pozytywną odpowiedź prawną dla automatycznego ładowania mapy (D-313). Powyższe to stan z 2026-12-13.

## 2. Lokalizacja i odnośniki

- Osadzenie: standardowy `iframe` `https://www.google.com/maps/embed?…`, bez klucza API i bibliotek. Parametrem jest **adres** z `content/kontakt_pl.md`; bez wpisanych współrzędnych i identyfikatorów.
- Google rozpoznaje „Osadnicza 3/b33, 84-240 Reda” i stawia pinezkę w punkcie 54.5953536, 18.3608894, ok. 25 m od punktu z zatwierdzonego odnośnika.
- **Pinezka jest opisana adresem, nie nazwą gabinetu.** Wyszukiwanie w Mapach Google (2026-12-12) nie znalazło wizytówki „dr KASIA DENT”. Pod adresem Osadnicza 3 widnieje wizytówka „Idea Dent (Clinic)” oznaczona „Zamknięte na stałe” – do sprawdzenia przez właściciela. Nazwa przy pinezce wymaga Profilu Firmy.
- Zatwierdzony odnośnik `maps.app.goo.gl/B5bpqWvXZUWoikfg8` otwiera **wyszukiwanie punktu po współrzędnych**, nie wyznaczanie trasy z gabinetem jako celem (D-119). Nie zmieniono go. Propozycja: `https://www.google.com/maps/dir/?api=1&destination=ul.+Osadnicza+3%2FB33%2C+84-240+Reda` dla „Wyznacz trasę” / „Get directions”.

## 3. Prototyp

`wydanie/prototyp_mapy.py <public_html> <nowy katalog> [--wariant bezposredni|zgoda]` – kopiuje wydanie i dodaje mapę; źródła i wydanie wejściowe bez zmian. Parametry z D-177: pełna szerokość, 500/420/360 px, bez ramek i odstępu nad stopką, `loading="lazy"`.

| Wariant | Działanie |
|---|---|
| **A `bezposredni`** | mapa widoczna od razu (D-177) |
| **B `zgoda`** | szary blok tej samej wysokości z informacją, przyciskiem „Pokaż mapę” i odnośnikiem; Google dopiero po kliknięciu; wybór nie jest zapamiętywany (D-220 pkt 3) |
| **C** | stan obecny: bez mapy, odnośnik i przycisk trasy |

Teksty do akceptacji (poza „Mapa dojazdu” i polskim tytułem ramki ze wzorca): tytuł ramki EN „Map showing the dr KASIA DENT dental practice”; w wariancie B: „Po wyświetleniu mapy Twoja przeglądarka połączy się z serwerami Google.” / „Showing the map connects your browser to Google servers.”, „Pokaż mapę” / „Show map”, „Otwórz w Google Maps” / „Open in Google Maps”.

Różnica względem komentarza w szablonie: `referrerpolicy="strict-origin-when-cross-origin"` (jak reszta witryny) zamiast `no-referrer-when-downgrade` – Google dostaje mniej danych.

## 4. Prywatność (pomiar w Edge, świeży profil)

- Połączenia: `www.google.com`, `maps.googleapis.com`, `maps.gstatic.com`, `places.googleapis.com`, `fonts.googleapis.com`, `fonts.gstatic.com`. Google otrzymuje adres IP, dane przeglądarki i adres witryny.
- **`loading="lazy"` nie wstrzymuje połączeń:** na stronie Kontakt mapa zaczyna się ładować bez przewijania (16–18 żądań). Na telefonie ok. 460 kB przesłane bez przewijania.
- W badanym profilu nie zapisano cookies ani `localStorage`, `sessionStorage`, IndexedDB. **To nie dowodzi, że Google nigdy ich nie zapisze:** nie badano profilu z zalogowanym kontem Google ani z wcześniejszymi cookies Google, innych przeglądarek i zmian po stronie Google.
- CSP: obecna polityka ma `frame-src 'none'`. Potrzebne `frame-src https://www.google.com`; prototyp ustawia je tylko dla stron Kontakt.
- Polityka prywatności (pkt 6, 7 i 9) nie opisuje mapy Google. Uruchomienie mapy w którymkolwiek wariancie wymaga jej aktualizacji po ocenie prawnej.

| | A | B | C |
|---|---|---|---|
| Połączenie z Google przed działaniem użytkownika | tak | nie | nie |
| Zgodność z D-177 („bez kliknięcia”) | tak | nie – dopuszczalne tylko, gdy potrzebna zgoda (D-220) | częściowa |
| D-217 (pierwsza publikacja bez banera) | tylko jeśli prawnik uzna, że zgoda nie jest potrzebna; inaczej baner lub B | tak | tak |
| Dla użytkownika | mapa od razu | jedno kliknięcie; po odświeżeniu znowu | przejście do Google Maps |

## 5. Testy prototypu (lokalnie)

- PL i EN, 390/768/1024/1440/1920 px, warianty A i B: szerokość równa oknu, wysokość 360/420/500/500/500 px, ramka i zaokrąglenie 0, odstęp do stopki 0, brak przewijania poziomego, brak błędów konsoli i naruszeń CSP.
- A: przesuwanie myszą, powiększanie dwuklikiem i Ctrl+kółkiem działają; samo kółko przewija stronę. Klawiatura wchodzi do mapy i wychodzi do stopki.
- B: zero żądań do Google przed kliknięciem; po kliknięciu fokus trafia na mapę; bez JavaScriptu widać tylko informację i odnośnik.
- Google zablokowane: strona, formularz, menu i przycisk trasy działają (wariant A zostawia pusty obszar).
- axe (bez wnętrza ramki Google): 0 naruszeń. Testy skryptu: `wydanie/test_prototyp_mapy.py`.
- Nie sprawdzono: telefonu dotykowego, Safari i Firefoksa, LiteSpeed.

## 6. Wdrożenie wariantu A w wydaniu (D-304)

- **Jedno źródło:** `wydanie/mapa.py` – punkt 54.595130,18.361061, adres ramki, adres trasy i wyjątek CSP.
- **Generator produkcyjny** (`buduj-witryne-produkcja.py`, poza repozytorium; kopia sprzed zmiany: `narzedzia/kopie-przed-mapa-20261212/`) zastępuje szkic mapy ramką i ustawia przycisk trasy na Kontakcie PL i EN. Źródła zatwierdzonych stron i blokady bez zmian; `/test/` nadal ma szkic i dawny odnośnik.
- **`wydanie/optymalizuj.py`** dopisuje `frame-src https://www.google.com` tylko dla `kontakt.html` i `contact.html`; `wydanie/kontrola_wydania.py` sprawdza ramkę, trasę i CSP.
- **Adres ramki** (D-305) pyta o kod plus `H9W6+3C3 Reda`; punkt i trasa strony to nadal dokładne współrzędne.
- **Zgodność źródeł:** zatwierdzony odnośnik `maps.app.goo.gl/B5bpqWvXZUWoikfg8` (treści, stopka, JSON-LD `hasMap`) prowadzi do tego samego punktu i nie został zmieniony. JSON-LD nie zawiera współrzędnych (D-283).

### 6.1. Testy wydania (2026-12-12, lokalnie: Apache, Edge)

- PL i EN, 320/390/768/1024/1150/1440/1920 px: mapa na pełną szerokość, 360/420/500 px, odstęp do stopki 0, brak przewijania poziomego, brak błędów konsoli.
- Przycisk trasy: zatwierdzony adres z punktem, nowa karta, `noopener`. `frame-src` otwarte tylko na Kontakcie; na innych stronach `'none'`.
- axe (bez wnętrza ramki): 0 naruszeń. Google zablokowane: brak błędów JS, strona i przycisk trasy działają.
- Telefon 390 px, procesor spowolniony 4×, 3 przebiegi: LCP 808–1000 ms z mapą i 856–980 ms z zablokowaną; CLS ≤ 0,004; mapa dokłada ok. 464 kB w 16 żądaniach już przy wejściu. Sieć lokalna, bez dławienia.
- Gest dotykowy (emulacja): przesunięcie palcem po mapie przewija stronę. Jeden wcześniejszy pomiar inną metodą dał 0 px – do sprawdzenia na prawdziwym telefonie.
- Względem wydania na `/pre/` zmieniają się tylko `kontakt.html`, `en/contact.html` i `.htaccess`; kontrola wydania w trybie „wykluczenie” zaliczona.
- Nie sprawdzono: prawdziwego telefonu, Safari, Firefoksa, LiteSpeed.

## 7. Natywna wizytówka Google (D-305, 2026-12-13)

**Przyczyna wcześniejszego braku:** prototyp pytał mapę o adres, który Google rozpoznaje jako miejsce i dla niego pobiera wizytówkę. Dla samych współrzędnych (dowolny zapis, także oficjalny kod „Umieszczanie mapy”) powstaje zwykła pinezka bez wizytówki.

**Wybrany wariant 1:** kod plus. Pinezka stoi w środku komórki kodu (54.5951375, 18.3610469), ok. 1,2 m od punktu gabinetu. Docelowo możliwy Profil Firmy Google z pinezką w punkcie (osobna decyzja; profilu dotąd nie znaleziono).

**Co pokazuje Google (zachowanie po stronie Google, może się zmienić):**

| Urządzenie (sprawdzone w Edge z emulacją) | Wizytówka |
|---|---|
| komputer, ramka od ok. 500 px | tytuł `H9W6+3C3`, „Otwórz w Mapach” i ikona trasy |
| Android, 412 px | tytuł `H9W6+3C3`, „Otwórz w Mapach”, bez ikony trasy |
| Android 320 px, identyfikator iPhone 390 px | tylko „Otwórz w Mapach” |

Trasa z ikony wizytówki prowadzi do 54.5951375, 18.3610469; przycisk strony „Wyznacz trasę” – do 54.595130, 18.361061 na każdym urządzeniu.

## 8. Raport porównawczy i testy wydania `wykluczenie-20261213-mapa`

| | Obecne `/pre/` (bez mapy) | Poprzedni kandydat (D-304) | To wydanie (D-305) |
|---|---|---|---|
| Mapa na Kontakcie | brak | pinezka dokładna, bez wizytówki | wizytówka, pinezka ok. 1,2 m |
| Przycisk trasy | krótki odnośnik Google | punkt dokładny | punkt dokładny |
| `frame-src` na Kontakcie | `'none'` | `https://www.google.com` | `https://www.google.com` |
| Pliki różne od tego wydania | `kontakt.html`, `en/contact.html`, `.htaccess` | `kontakt.html`, `en/contact.html` | – |

Liczba plików 115, sitemap 32, tryb „wykluczenie” – bez zmian.

- Testy jednostkowe: 59, 1 pominięty. Próba wdrożenia `/pre/` na atrapie: 43/43. Kontrola wydania i blokada: zaliczone.
- PL i EN, 320–1920 px: mapa na pełną szerokość, 360/420/500 px, odstęp do stopki 0, bez przewijania poziomego i błędów konsoli.
- axe (bez wnętrza ramki): 0 naruszeń. Klawiatura wchodzi do mapy i wychodzi do stopki. Google zablokowane: strona i przycisk trasy działają.
- CSP: `frame-src` otwarte tylko dla Kontaktu. Routing: 32 adresy z sitemap 200, `.html` → 301, 404 PL i EN, przełącznik języka Kontakt PL↔EN.
- Wydajność (procesor 4×, sieć lokalna): LCP 408–500 ms z mapą i 352–480 ms z zablokowaną, CLS ≤ 0,004, ok. 464 kB i 16 żądań do Google przy wejściu.
- Emulacja telefonu z gęstością ekranu ustawioną tylko na poziomie strony rysuje ramkę w pomniejszeniu (artefakt narzędzia); testy telefoniczne wykonano z gęstością ustawioną dla całej przeglądarki.
- Nie sprawdzono: prawdziwego telefonu, Safari, Firefoksa, LiteSpeed (LiteSpeed sprawdzony później – pkt 10); stron Google po ekranie zgody na cookies (sprawdzony adres docelowy).

## 9. Kontrola po scaleniu (2026-12-13, `main` 84e8410)

- Wydanie odbudowane z `main` (`wykluczenie-20261213-main`, `pre-mapa-20261213-main`) jest bajtowo identyczne z `wykluczenie-20261213-mapa` i `pre-mapa-20261213-a`; różni się tylko ścieżka wejściowa w `raport.json`. Generator poza repozytorium czyta `wydanie/mapa.py` z tego katalogu roboczego.
- 115 plików zgodnych z manifestem, sitemap 32, brak fotografii O mnie (24 wycofane); testy jednostkowe 59, 1 pominięty; kontrola wydania i blokada zaliczone.
- Na komputerze (PL i EN) wizytówka się pojawia. Świeży profil, po wejściu na Kontakt: 0 cookies, puste localStorage, sessionStorage i IndexedDB (witryna i ramka); połączenia z `www.google.com`, `maps.googleapis.com`, `maps.gstatic.com`, `places.googleapis.com` (szeroki ekran), `fonts.googleapis.com`, `fonts.gstatic.com`. Nie jest to dowód dla osób zalogowanych w Google.

## 10. Wdrożenie na `/pre/` (2026-12-13, `main` `ed05b81`)

Za zgodą właściciela wdrożono `pre-mapa-20261213-a` (godz. 18:03, `manifest.sha256`: `cdabace0b72ce061557b9d25fe9cd9a57ad2ded0c1ca1538dbb4ac1af2792dfc`). Szczegóły i wyniki: `docs/archiwum/PLAN_WDROZENIA_PRE_MAPA.md`. To środowisko chronione hasłem, nie publiczna publikacja.

- LiteSpeed: wyjątek CSP działa dla adresów bez `.html` – Kontakt PL i EN ma `frame-src https://www.google.com`, pozostałe 36 stron `frame-src 'none'`; na każdej stronie jedna polityka.
- Mapa i wizytówka z kodem plus ładują się; przycisk trasy strony prowadzi do 54.595130, 18.361061.
- Nadal nie sprawdzono: prawdziwego telefonu, Safari, Firefoksa, stron Google po ekranie zgody.

## 11. Oficjalna wizytówka jako cel (D-350, 2026-12-28)

Jedno źródło: `wydanie/mapa.py` (`WIZYTOWKA`, `PUNKT`, `TRASA`, `RAMKA`).

| Element | Wartość |
|---|---|
| Odnośniki „Google Maps” (`content/kontakt_*`, `pierwsza-wizyta_*`, 4 strony źródłowe) i `hasMap` | `https://maps.app.goo.gl/8yiQ3aqN8kJ4ZjHu9` (od D-356) |
| Przycisk trasy | `maps/dir/?api=1` z nazwą, adresem i `destination_place_id=ChIJ18oj5Jq7_UYRNTClejzzyik` |
| Ramka | `maps/embed?pb=…` z identyfikatorem miejsca `0x46fdbb9ae423cad7:0x29caf33c7aa53035`; skala jak dotąd |
| Pinezka | 54.595177, 18.360979 (ok. 3,6 m od wejścia do B33) |

- **Zmiana pinezki w Profilu Firmy:** trasa i odnośniki pójdą za nią same; w ramce współrzędne ustalają widok, więc po większym przesunięciu trzeba je zaktualizować.
- **Kontrola wydania** odrzuca dawny odnośnik i punkt na stronach oraz `hasMap` inny niż wizytówka.
- **Nie zmieniono:** `/test/` (szkic i dawny odnośnik w `podstrony-test/`), prototyp mapy, wymiary, `loading="lazy"`, CSP, brak klucza API, brak współrzędnych w JSON-LD.
- **Format adresu ramki** nie jest opisany w dokumentacji Google (tak jak poprzedni) – po publikacji sprawdzić wygląd mapy.

## 12. Przybliżenie, język i sterowanie (D-356, 2026-12-29)

- **Przybliżenie:** Google dobiera je z parametru `!1d` i wysokości ramki. `!1d1650` daje 17 przy 420 i 500 px (od 640 px szerokości) i 16 przy 360 px. Zachowanie nieudokumentowane; zapas na telefonie ok. 8%. Po zmianie liczby lub wysokości ramki sprawdzić oba progi. Telefon poziomo (od 640 px) dostaje 17.
- **Język:** `!5m2!1s{pl|en}!2spl`; bez tego interfejs ramki ma język przeglądarki.
- **Sterowanie:** ramka bez klucza pokazuje jeden natywny przycisk „Sterowanie kamerą”; „Powiększ” i „Pomniejsz” pojawiają się po jego naciśnięciu. Tak samo działa mapa sprzed D-350. Strona nie ma dostępu do wnętrza ramki (inna domena), więc nie może ich rozwinąć ani dodać własnych bez przeładowania mapy albo zmiany na Maps JavaScript API (klucz, rozliczenia, JavaScript). Stale widoczne „+” i „−” – do decyzji właściciela.
- **Trasa (kontrola 29.12):** Google kończy trasę pieszą i samochodową na drodze po zachodniej stronie budynku; wejście jest od wschodu. Wynika to z danych Google.
- **Testy w przeglądarce:** przy emulacji gęstości ekranu w Chrome wyłączyć izolację witryn, inaczej ramka podaje fałszywe wymiary i przybliżenie.
