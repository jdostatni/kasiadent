# Mapa Google na Kontakcie PL i EN – analiza i prototyp (2026-12-12)

**Status: wariant A zatwierdzony (D-304) i zintegrowany z generatorem produkcyjnym; niewdrożony.** Publiczne uruchomienie wymaga rozstrzygnięcia prawnego (D-177 pkt 2, D-217, D-220) i osobnej zgody właściciela. Punkty 2–5 opisują analizę i prototyp sprzed decyzji; stan po decyzji – pkt 6.

## 1. Dlaczego na `/pre/` nie ma mapy

Mapa nie zginęła – interaktywna nigdy nie powstała.

| Etap | Co się stało |
|---|---|
| D-105, D-119, D-177 | zatwierdzono interaktywną mapę pod warunkiem pozytywnej weryfikacji prawnej; do tego czasu reprezentacja demonstracyjna |
| D-178, D-179 (szablon Kontaktu) | w źródle jest szkic `mapa-demo`, bez połączenia z Google |
| D-253 (R4) | szkic zaakceptowany w środowisku testowym |
| D-286 pkt 2 (generator produkcyjny) | szkic jest **usuwany** w kandydacie produkcyjnym, „osadzenie mapy – po weryfikacji prawnej” (`buduj-witryne-produkcja.py`, warunek dla `kontakt.html` i `en/contact.html`) |
| `/pre/` | wdrażane jest to wydanie, więc Kontakt nie ma ani mapy, ani szkicu |

Weryfikacja prawna nie została dotąd wykonana (`docs/WARUNKI_PUBLIKACJI.md`, pkt 1).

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
- **Adres ramki** pochodzi z funkcji „Udostępnij → Umieszczanie mapy” Map Google dla tego punktu. Przy zapytaniu o same współrzędne mapa nie ma wizytówki (pkt 7).
- **Zgodność źródeł:** zatwierdzony odnośnik `maps.app.goo.gl/B5bpqWvXZUWoikfg8` (treści, stopka, JSON-LD `hasMap`) prowadzi do tego samego punktu i nie został zmieniony. JSON-LD nie zawiera współrzędnych (D-283).

### 6.1. Testy wydania (2026-12-12, lokalnie: Apache, Edge)

- PL i EN, 320/390/768/1024/1150/1440/1920 px: mapa na pełną szerokość, 360/420/500 px, odstęp do stopki 0, brak przewijania poziomego, brak błędów konsoli.
- Przycisk trasy: zatwierdzony adres z punktem, nowa karta, `noopener`. `frame-src` otwarte tylko na Kontakcie; na innych stronach `'none'`.
- axe (bez wnętrza ramki): 0 naruszeń. Google zablokowane: brak błędów JS, strona i przycisk trasy działają.
- Telefon 390 px, procesor spowolniony 4×, 3 przebiegi: LCP 808–1000 ms z mapą i 856–980 ms z zablokowaną; CLS ≤ 0,004; mapa dokłada ok. 464 kB w 16 żądaniach już przy wejściu. Sieć lokalna, bez dławienia.
- Gest dotykowy (emulacja): przesunięcie palcem po mapie przewija stronę. Jeden wcześniejszy pomiar inną metodą dał 0 px – do sprawdzenia na prawdziwym telefonie.
- Względem wydania na `/pre/` zmieniają się tylko `kontakt.html`, `en/contact.html` i `.htaccess`; kontrola wydania w trybie „wykluczenie” zaliczona.
- Nie sprawdzono: prawdziwego telefonu, Safari, Firefoksa, LiteSpeed.

## 7. Natywna wizytówka Google (2026-12-13) – do decyzji właściciela

**Przyczyna zniknięcia:** prototyp pytał mapę o adres, który Google rozpoznaje jako miejsce i dla niego pobiera wizytówkę (`GetPlace`). Po zmianie na same współrzędne (D-304 pkt 3) powstaje zwykła pinezka bez miejsca, więc wizytówki nie ma. Sprawdzone zapisy współrzędnych (dziesiętny, stopniowy, `loc:`, z etykietą, klasyczny `output=embed`, oficjalny kod „Umieszczanie mapy”) jej nie dają. Zapytanie łączące współrzędne z adresem przenosi pinezkę na adres albo daje błędny punkt.

| Wariant | Wizytówka (szeroki ekran) | Pinezka względem 54.595130, 18.361061 | „Trasa” z wizytówki |
|---|---|---|---|
| 0 – współrzędne (w wydaniu) | brak | dokładnie | – |
| 1 – kod plus `H9W6+3C3 Reda` | tytuł „H9W6+3C3”, oba przyciski | ok. 1,2 m | 54.5951375, 18.3610469 |
| 2 – adres (jak w prototypie) | adres, oba przyciski | ok. 27 m | 54.5953537, 18.3608894 |
| 3 – Profil Firmy Google z pinezką w punkcie | nazwa i adres gabinetu (niesprawdzone, profilu nie znaleziono) | wg ustawienia w profilu | do sprawdzenia po utworzeniu |

- Na szerokości 390 px Google w wariantach 1 i 2 pokazuje tylko „Otwórz w Mapach”, bez adresu i ikony trasy; w próbach pełna wizytówka pojawiała się od 500 px. Przycisk trasy strony nad mapą działa niezależnie.
- Układ mapy (szerokość, 360/500 px, odstęp 0) bez zmian we wszystkich wariantach; CSP bez zmian.
- Wizytówka i jej przyciski należą do Google: wygląd i próg szerokości mogą się zmienić bez udziału witryny. Imitacji własnej nie przygotowano.
- Prototypy lokalne (poza repozytorium): `kasiadent-witryna/mapa-wizytowka-20261213/`, porty 8113 (0), 8114 (1), 8115 (2). Wydanie i `wydanie/mapa.py` bez zmian do decyzji.
