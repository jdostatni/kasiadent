# Mapa Google na Kontakcie PL i EN – analiza i prototyp (2026-12-12)

**Status: prototyp lokalny. Niewdrożony, bez zmian w generatorach, wydaniu i na Hostido.** Publiczne uruchomienie wymaga rozstrzygnięcia prawnego (D-177 pkt 2, D-217, D-220) i osobnej zgody właściciela.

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

## 6. Po decyzji

Wdrożenie to osobne zadanie: mapa w szablonie i generatorze produkcyjnym (zamiast usuwania sekcji), CSP w `wydanie/optymalizuj.py`, aktualizacja kontroli wydania i polityki prywatności, potem `/pre/` za osobną zgodą.
