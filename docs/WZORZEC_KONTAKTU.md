# Wzorzec zakładki Kontakt PL

**D-353 (2026-12-28): zapisy D-350 są wstrzymane.** Strona i repozytorium używają mapy, trasy, odnośników i `hasMap` sprzed D-350 (D-304, D-305). Przywrócenie, po potwierdzeniu synchronizacji wizytówki i za zgodą właściciela: `git revert` commitów „revert: wstrzymanie pakietu 2 (D-353)” w `kasiadent` i `kasiadent-zrodla`, potem kontrolowana aktualizacja blokady Kontaktu (kopia wersji D-350: `kontakt-pl-z-mapa-d350.html`).

Dokument uzupełnia decyzje D-173–D-182 w `docs/DECISIONS.md` (przy rozbieżności obowiązuje rejestr). Treść strony: `content/kontakt_pl.md`. Status (28.11.2026): **prototyp zaakceptowany i zintegrowany** (etapy K1–K5); strona **nie jest gotowa do publikacji** – obowiązkowe zadania w pkt 9. **Stan formularza od 2026-12-06 (P3.2): teksty i zachowanie wg D-213, D-260–D-267 – pkt 4, 9 i 10; dotychczasowe zapisy dotyczące obowiązkowego pola polityki, Turnstile i Formspree są historyczne.**

## 1. Treść i dane (D-173)
- Źródło: `content/kontakt_pl.md` z czterema korektami (D-173). Wiersz zastępczy logo w Markdown nie jest wyświetlany; logo – w nagłówku i stopce.
- Dane: dr KASIA DENT, ul. Osadnicza 3/B33, 84-240 Reda; telefon 505 518 718 – link `tel:+48505518718` na urządzeniach mobilnych, zwykły tekst na komputerze (D-036, D-097, D-145); e-mail `drkasiadent@gmail.com` – link `mailto:`, bez zaciemniania skryptem (D-084).
- Godziny przyjęć: poniedziałek 9:00–18:00, czwartek 13:00–19:00 (decyzja 53, D-038) – bez informacji o innych dniach, bez „nieczynne” i bez wskaźnika „otwarte teraz”.
- Dojazd, parkingi, leczenie prywatne i płatności – zatwierdzony tekst bez zmian; płatności tekstem, bez logotypów operatorów.
- Bez fotografii gabinetu i wejścia, bez zdjęć stockowych i obrazów AI wnętrza, bez pustych miejsc na przyszłe fotografie (pkt 9 – TO DO LATER).
- Metadane: zatwierdzone `metaTitle` i `metaDescription` z `content/kontakt_pl.md` bez zmian; adres `/kontakt` (D-142).

## 2. Układ – wariant A (D-174)
Kolejność: nagłówek i nawigacja (aktywna zakładka Kontakt) → granatowy baner H1 „Kontakt” bez fotografii (wzorzec strony „Usługi”) → okruszki „Start › Kontakt” (D-145) → sekcja kontaktowa: dane i godziny | formularz „Napisz do nas” → „Jak do nas dojechać?” (opis; kolumny „Komunikacją miejską” i „Samochodem”; przycisk „Wyznacz trasę” wyrównany do lewej; jasne tło) → mapa Google na pełną szerokość → stopka; dolny pasek kontaktowy na telefonie.
- ≥ 1024 px: kolumny 5 : 7, odstęp 64 px; lewa kolumna bez mechanizmu sticky (naturalna pusta przestrzeń dopuszczalna).
- 640–1023 px: dane i godziny obok siebie, formularz poniżej na pełną szerokość kontenera treści.
- < 640 px: jedna kolumna – dane, godziny, formularz, dojazd, trasa, mapa, stopka; przycisk wysyłania na pełną szerokość.
- Przyciski „Umów wizytę” i „Umów się na wizytę” na stronie Kontakt prowadzą do bloku danych kontaktowych (`#dane-kontaktowe`) bez przeładowania strony.
- Wspólne komponenty (nagłówek, menu, stopka, dolny pasek, typografia, paleta, przyciski, okruszki, kontener) – bez zmian.

## 3. Parametry K3 (D-175)
| Element | Komputer (≥ 1024 px) | Tablet (640–1023 px) | Telefon (< 640 px) |
|---|---|---|---|
| Nazwa „dr KASIA DENT” (Source Serif 4, 600, granat) | 28 px | 26 px | 24 px |
| Numer telefonu (600, granat; największy element danych) | 32 px | 28 px | 26 px |
| „Godziny przyjęć:” – nagłówek H2 w stylu H3 podstron usług (Source Serif 4, 600, granat) | 20,8 px | 20,8 px | 19 px |
| Mapa (pełna szerokość; bez ramek, cieni i zaokrągleń) | 500 px | 420 px | 360 px |

Formularz: pola jednowierszowe 50 px; pole wiadomości 140 px z powiększaniem w pionie; odstęp między polami 16 px; etykiety nad polami, bez placeholderów; gwiazdka przy polach obowiązkowych i zdanie wyjaśniające; obwódka fokusu 3 px; pole z błędem – ramka 2 px w kolorze #B42318 i komunikat tekstowy poprzedzony znakiem „!” ukrytym przed czytnikami ekranu; komunikat błędu wysyłki – tło #FDECEA i linia #B42318; pozostałe komunikaty statusu – tło #DCE7F7 i linia granatowa; licznik wyróżniony od 1800 znaków; przycisk w trakcie wysyłania zablokowany i czytelny. Kolory #B42318 i #FDECEA – wyłącznie w formularzu.

## 4. Formularz kontaktowy (D-176)
Teksty zaakceptowane (K2, z dwiema korektami K3):

| Element | Tekst |
|---|---|
| Nagłówek | Napisz do nas |
| Informacja o polach obowiązkowych | Wszystkie pola oznaczone gwiazdką (*) są wymagane. |
| Etykiety | Imię * · Adres e-mail * · Numer telefonu * · Wiadomość * |
| Placeholdery | brak |
| Ostrzeżenie – dane medyczne (nad polem wiadomości; D-213 pkt 5, D-260; zastępuje tekst z K2: „Prosimy nie podawać w wiadomości danych medycznych, np. informacji o stanie zdrowia czy wyników badań.”) | Formularz służy wyłącznie do kontaktu organizacyjnego z gabinetem. Prosimy nie podawać informacji dotyczących stanu zdrowia ani danych zawartych w dokumentacji medycznej. |
| Licznik znaków | 0 / 2000 znaków |
| Pole dotyczące polityki prywatności | *usunięte (D-212, D-260); historycznie: „Zapoznałem się z polityką prywatności.”* |
| Klauzula informacyjna (nad przyciskiem; D-213 pkt 6, D-260; „Polityce prywatności” – odnośnik do `/polityka-prywatnosci`) | Dane osobowe przetwarzane są w celu obsługi zapytania. Szczegółowe informacje dotyczące przetwarzania danych osobowych znajdują się w Polityce prywatności. |
| Przycisk | Wyślij wiadomość (wyświetlany wielkimi literami: WYŚLIJ WIADOMOŚĆ) |
| Błąd – imię | Wpisz imię. |
| Błąd – e-mail | Wpisz adres e-mail. · Wpisz poprawny adres e-mail, np. nazwa@domena.pl. |
| Błąd – telefon | Wpisz numer telefonu. · Wpisz poprawny numer telefonu, np. 123 456 789 lub +48 123 456 789. |
| Błąd – wiadomość | Wpisz treść wiadomości. · Wiadomość może mieć maksymalnie 2000 znaków. |
| Błąd – pole polityki prywatności | *usunięty wraz z polem (D-213 pkt 7, D-260)* |
| Wysyłanie (przycisk / komunikat) | Wysyłanie… · Wysyłanie wiadomości… |
| Sukces (na tej samej stronie) | Dziękujemy! Wiadomość została wysłana. |
| Błąd wysyłki (dane pozostają w formularzu) | Nie udało się wysłać wiadomości. Spróbuj ponownie albo skontaktuj się z nami telefonicznie: 505 518 718 lub e-mailowo: drkasiadent@gmail.com. |

Teksty dla czytników ekranu: „(otwiera się w nowej karcie)” przy odnośniku Google Maps i przycisku „Wyznacz trasę”; ukryty nagłówek sekcji mapy „Mapa dojazdu”; tytuł docelowego elementu mapy: „Mapa dojazdu do gabinetu dr KASIA DENT”. Przykłady w komunikatach są fikcyjne.

Działanie: pola obowiązkowe – imię, e-mail, telefon i wiadomość (D-050; pole polityki prywatności usunięte – D-212, D-260); limit 2000 znaków (D-118) i wyróżnienie licznika od 1800 znaków; telefon – numer krajowy 9–15 cyfr, międzynarodowy z „+” lub „00” 7–15 cyfr, dopuszczalne spacje, myślniki, nawiasy, kropki i ukośnik (D-116); e-mail bez przesadnych restrykcji (D-117); przy błędach fokus na pierwszym błędnym polu, `aria-invalid` i `aria-describedby` z komunikatem; komunikaty wysyłania, sukcesu i błędu w obszarze `role="status"` (`aria-live="polite"`), formularz z `aria-busy` w trakcie wysyłania; przycisk zablokowany w trakcie wysyłania (D-082); wpisane dane zachowane po błędzie (D-098); bez załączników (D-053). Obowiązują pozostałe decyzje formularza (m.in. D-018 w zakresie niezmienionym przez D-213, D-039, D-052, D-054, D-057, D-071, D-077, D-080, D-081, D-095, D-096, D-099); zastąpione: D-003 (D-214), D-051 (D-212), D-055 (D-215), D-176 (D-213); technologia, poczta i zabezpieczenia: D-214, D-215, D-261, D-263, D-267. Akceptacja wyglądu i tekstów nie zamyka weryfikacji prawnej ani wyboru mechanizmu wysyłki; `docs/UI_LABELS_PL_EN.md` – aktualizacja przy przygotowaniu wersji EN.

## 5. Mapa Google (D-177)
Uzupełnienie (D-304, D-305): wariant A zatwierdzony; punkt 54.595130, 18.361061; „Wyznacz trasę” – trasa do tego punktu; osadzona mapa z kodem plus i natywną wizytówką (pinezka ok. 1,2 m od punktu). Implementacja: `wydanie/mapa.py`, `docs/MAPA_GOOGLE.md` pkt 6.

**Obowiązuje od D-350 (2026-12-28):** ramka, „Wyznacz trasę”, odnośniki i `hasMap` prowadzą do oficjalnej wizytówki Google (`docs/MAPA_GOOGLE.md` pkt 11); punkt i kod plus z D-304/D-305 są historyczne.

Docelowo rzeczywista interaktywna mapa Google (wariant A, inspiracja OWS Stomatologia): pełna szerokość strony, bezpośrednio nad stopką, wysokość 500/420/360 px, `loading="lazy"`, bez dodatkowego kliknięcia – pod warunkiem pozytywnej weryfikacji prawnej (D-105 obowiązuje). Element docelowy zastępuje reprezentację demonstracyjną w tym samym kontenerze. „Wyznacz trasę” – Google Maps w nowej karcie, gabinet jako cel (D-037, D-119). Przed publikacją: pinezka, dane Profilu Firmy, adres osadzenia, działanie „Wyznacz trasę”, zgodność sposobu ładowania z wymaganiami prawnymi i prywatności. Lazy loading nie rozstrzyga kwestii RODO; ewentualna zgoda przed załadowaniem mapy – rozwiązanie do odrębnej akceptacji.

## 6. Architektura B+ i pliki (D-178)
Kontakt budowany osobnym skryptem z funkcjami generatora Usług (bez zmiany jego kodu); wynik – statyczny HTML, bez build-stepu strony internetowej. Architektura Usług bez zmian. B+ dotyczy Kontaktu – wybór dla kolejnych zakładek osobno; bez decyzji o migracji do Astro.

| Element | Lokalizacja |
|---|---|
| Repozytorium Git | `content/kontakt_pl.md`, `docs/DECISIONS.md`, `docs/SEO.md`, ten dokument |
| Lokalne narzędzia (poza repozytorium) | `kasiadent-podstrony-raport/narzedzia/`: `buduj-kontakt.py`, `szablony/kontakt-main.html`, `zrodla-lokalne/content/kontakt_pl.md` (do scalenia PR z czterema korektami), `uslugi.json` (blokada), `przenies-k5.py` |
| Lokalny prototyp (poza repozytorium) | `kasiadent-zrodla-witryny/podstrony/kontakt.html`, `assets/css/kontakt.css`, `assets/js/kontakt-formularz.js`, `assets/js/kontakt-demo.js` (wersje robocze – `podstrony-test/`) |

Skrypt budujący: kontrola treści względem Markdown (w obu kierunkach), tekstów formularza, metadanych, struktury i zasobów; zapis wyłącznie do katalogu roboczego; blokada przed nadpisaniem.

## 7. Formularz demonstracyjny – bezpieczeństwo (D-179)
- Logika formularza (`kontakt-formularz.js`) oddzielona od wysyłki; wysyłka wyłącznie przez osobny moduł. **Bez modułu wysyłki – zawsze komunikat błędu, nigdy sukces.**
- Moduł demonstracyjny (`kontakt-demo.js`) nie wysyła i nie zapisuje danych; działa wyłącznie przy spełnieniu łącznie warunków środowiska prototypowego (adres lokalny, pasek prototypu, oznaczenie skryptu `data-demo="wysylka"`).
- Bez JavaScriptu przycisk jest nieaktywny, formularz (`method="post"`, bez `action`) nie przesyła danych ani nie umieszcza ich w adresie.
- **Kontrola przedpublikacyjna (automatyczna, obowiązkowa) musi wykryć co najmniej:** plik `kontakt-demo.js` i odwołania do niego, oznaczenia `data-demo`, mechanizm demonstracyjnego sukcesu (tekst „Tryb demonstracyjny”), parametr `demo=blad`, paski prototypu (`proto-bar`, „PODSTRONY-TEST”), reprezentację mapy (`mapa-demo`) i jej komunikaty, zapowiedzi etapów (`data-proto-etap`), komentarze „DEMONSTRACJA”, `noindex` prototypów. Sam brak paska prototypu nie jest wystarczającym zabezpieczeniem.

## 8. Integracja i aktualizacje (D-180)
Kontakt zintegrowany w `podstrony/kontakt.html` (K5): 57 aktywnych odnośników (strona główna 9, „Usługi” 6, siedem usług 42), blokada `kontakt.html` w `uslugi.json`, 8 stron Usług z nowymi sumami blokad. Dalsze zmiany zaakceptowanego Kontaktu – wyłącznie kontrolowanym procesem (D-154, D-168): skrypt budujący → kontrola zakresu zmian → nowa suma blokady → kopiowanie z manifestem i możliwością wycofania (mechanizm P2.5/K5).

## 9. Ostrzeżenia i zadania przed publikacją PL (D-182)
1. Rzeczywista interaktywna mapa Google. 2. Pinezka i dane Profilu Firmy. 3. Odnośnik „Wyznacz trasę”. 4. Weryfikacja prawna sposobu ładowania mapy. 5. Rzeczywisty mechanizm wysyłki formularza (PHP, PHPMailer, SMTP – D-214, D-261, D-265, D-267). 6. RODO – dostawca i zasady przetwarzania danych (w tym Hostido i Gmail – D-261 pkt 7). 7. Polityka prywatności. 8. ~~Ostateczne rozstrzygnięcie obowiązkowego pola dotyczącego polityki prywatności~~ – rozstrzygnięte roboczo (usunięte, D-260); potwierdzenie podstawy prawnej – warunek uruchomienia dla pacjentów. 9. Zachowanie formularza bez JavaScriptu (D-264). 10. ~~Cloudflare Turnstile z weryfikacją po stronie serwera~~ – zastąpione przez D-215 i D-263 (honeypot, czas, limity; weryfikacja po stronie serwera). 11. Test rzeczywistego doręczania wiadomości (D-077). 12. Automatyczna kontrola braku elementów demonstracyjnych (pkt 7). 13. JSON-LD (dla całego serwisu). 14. Ostrzeżenie WebKit – weryfikacja na rzeczywistym iPhonie z Safari. 15. Ocena zgłoszenia axe-core „region”. 16. Komentarz HTML z „--bg-alt” – przy najbliższej kontrolowanej aktualizacji szablonu. 17. Ręczna ocena kontrastu elementów docelowych. 18. Pozostałe obowiązujące kontrole przedpublikacyjne (m.in. D-156, D-161, D-167, D-168 – poziom C, D-169 pkt 6–7).

**Ostrzeżenie WebKit (K5, Playwright WebKit 27.2, Windows, 390 × 844 px):** dolny pasek kontaktowy jest przyklejony do dołu ekranu (wysokość 70 px: 10 + 50 + 10 px); `scroll-padding-bottom` 82 px (70 px + 12 px zapasu, D-144). Po ustawieniu fokusu (`focus()` i klawisz Tab) WebKit nie uwzględnia tego odstępu: pole „Wiadomość” (140 px) zachodzi pod pasek na 91 px (widoczne ok. 49 px z kursorem), pola „Imię” i „Adres e-mail” – 1 px, „Numer telefonu” – 0 px; pole polityki prywatności i przycisk – z zapasem 12 px przy klawiszu Tab; `scrollIntoView` uwzględnia odstęp (zapas 12 px). Chromium i Firefox – 6/6 elementów z zapasem. Element nie jest całkowicie zasłonięty (minimalne wymaganie WCAG 2.4.11 spełnione), ale wymaganie projektu jest bardziej rygorystyczne: dolny pasek nie zasłania treści ani formularza (D-114) i zostawia miejsce przy przewijaniu do fokusu (D-144). Nie zakłada się, że problem wynika wyłącznie ze środowiska testowego. Obowiązkowa weryfikacja na rzeczywistym iPhonie z Safari przed publikacją; przy potwierdzeniu – rozwiązanie do akceptacji właściciela. Odłożenie nie jest zgodą na trwałe odstępstwo.

**axe-core – „region” (dobra praktyka, wpływ umiarkowany):** treść poza obszarami orientacyjnymi – pasek prototypu (usuwany przed publikacją) i dolny pasek kontaktowy (wspólny komponent); identycznie na zaakceptowanej stronie Protetyki. Ocena semantyki wspólnego komponentu – we wspólnym przeglądzie przedpublikacyjnym.

**Walidator HTML:** 0 błędów; 1 ostrzeżenie – dwa myślniki w komentarzu „(pas --bg-alt)” (zgodność z XML 1.0); poprawka przy najbliższej kontrolowanej aktualizacji szablonu.

**Kontrast:** axe-core – 0 automatycznie wykrytych naruszeń w badanym zakresie; kontrast podpisu demonstracyjnej mapy – nierozstrzygnięty (tło z gradientem; element prototypowy usuwany przed publikacją wraz z komunikatami demonstracji). Obowiązkowa ręczna ocena kontrastu elementów docelowych przed publikacją. Wynik axe-core nie jest pełnym potwierdzeniem zgodności z WCAG 2.2 AA.

**TO DO LATER (nie blokują publikacji PL):** Galeria gabinetu – rzeczywiste fotografie gabinetu i wejścia, przygotowanie i optymalizacja, galeria, ewentualne zdjęcie wejścia w Kontakcie, osobna akceptacja wyglądu i rozmieszczenia; bez zdjęć stockowych i AI sugerujących wygląd gabinetu. Rezerwacja online IQDental – w przyszłości, po osobnych decyzjach; bez pustego miejsca w Kontakcie.

## 10. Pakiet P3 – stan formularza (2026-12-06, uzupełnienie D-268–D-280)
Decyzje: D-260–D-267 w `docs/DECISIONS.md`. Zatwierdzone: usunięcie obowiązkowego pola polityki, nowe ostrzeżenie nad polem wiadomości i klauzula nad przyciskiem (D-260); poczta na `kontakt@kasiadent.pl` z przekierowaniem na dotychczasowy Gmail (D-261, częściowo zastępuje D-214); retencja (D-262); parametry antyspamowe (D-263); brak JavaScriptu i oznaczenie testu (D-264); PHP/Composer i sekrety (D-265); blokady (D-266); wymagania wysyłki (D-267). **Niewdrożone:** backend, wysyłka, skrzynka, przekierowanie, blokady Kontaktu. Aktywna strona i jej zasoby bez zmian; lokalny prototyp tekstów – do akceptacji właściciela. **Zatwierdzone teksty (D-268, D-269):**
- *Bez JavaScriptu:* „Formularz jest obecnie niedostępny. Skontaktuj się z nami telefonicznie: 505 518 718 lub e-mailowo: drkasiadent@gmail.com.” (telefon i e-mail jako odnośniki).
- *Informacja testowa (tylko prototyp i `/test/`, nigdy produkcja):* „Formularz testowy. Prosimy nie wpisywać prawdziwych danych osobowych.” (niebieskie tło, granatowa kreska po lewej).
- *Temat e-mail:* test – `[TEST] Formularz kontaktowy – dr KASIA DENT`, produkcja – `Formularz kontaktowy – dr KASIA DENT` (bez danych osobowych; oznaczenie TEST z konfiguracji serwera).
- *Treść e-mail:* plain text; „Nowa wiadomość z formularza kontaktowego.” / Imię / E-mail / Telefon / Data (DD.MM.RRRR, HH:MM, Europe/Warsaw, generowana przez serwer) / Wiadomość / „Wiadomość wysłana z formularza na stronie kasiadent.pl.”; w teście pierwszy wiersz treści: „[TEST] Wiadomość z formularza testowego. To nie jest zgłoszenie pacjenta.” (D-277). From: uwierzytelniony nadawca SMTP Hostido; Reply-To: zwalidowany składniowo adres użytkownika (bez potwierdzenia własności).

Semantyka liczników antyspamowych: D-270; dodatkowa ochrona endpointu – zasada D-271, 17 parametrów zatwierdzonych jako ustawienia projektowe w D-280 (to nie jest zgoda na uruchomienie produkcyjne); lokalne PHP i Composer – D-272 (niezainstalowane). Wygląd prototypu **niezatwierdzony** (D-275). Lokalne PHP 8.3 i Composer zainstalowane (D-273); PHPMailer, backend i ochrona endpointu – niewdrożone, progi do akceptacji (D-274).
