# Plan: pakiet 2 (mapa) i pakiet 3 (zakończenie D-303)

**Stan na 28.12.2026: propozycja do akceptacji. W stronie, repozytoriach i na serwerze nic nie zmieniono.** Podstawa: `main` `e97b9d6` i źródła `2a9bf46`. Cel: jedno wydanie produkcyjne z pakietami 1–3.

## 1. Decyzje

| Nr | Decyzja | Rekomendacja |
|---|---|---|
| **R1** – zaakceptowane 28.12 | Wejście i cel mapy | Zielony punkt to wejście do B33. Oficjalna wizytówka jest celem osadzonej mapy, odnośników „Google Maps”, przycisku trasy i `hasMap` PL i EN. Pinezka poprawiona i potwierdzona publicznie (punkt 2.5) |
| **R2** – zaakceptowane 28.12 | Karta wizytówki na mapie | Zaakceptować, że Google pokaże nazwę, adres i w przyszłości ocenę z opiniami. Treścią karty steruje Google |
| **R3** | Zakończenie D-303 | Polecenie „Zakończenie trybu »Wykluczenie nazwiska«”. Tryb wycofany na stałe, bez utrzymywania możliwości ponownego włączenia (punkt 3.2) |
| **R4** | Fotografie O mnie | Potwierdzić, że zgody wszystkich widocznych osób (lekarz, druga osoba z zespołu, pacjenci na zdjęciach 29 i 35) obejmują publiczną stronę. D-255 mówi tylko o `/test/` |
| **R5** | Dane praktyki w Kontakcie | Zaakceptować układ z makiety i podać: numer PWZ, izbę lekarską, numer księgi RPWDL z organem prowadzącym |
| **R6** | Dane strukturalne lekarza | Zaakceptować zakres z punktu 3.4 |
| **R7** | Polityka prywatności | Zaakceptować jeden nowy akapit w sekcji 10 (punkt 3.5) |

Scalanie i publikacja pozostają osobnymi zgodami. Kwestie techniczne rozstrzygam sam i opisuję w raporcie.

## 2. Pakiet 2 – mapa Google

### 2.1. Porównanie punktów
![Schemat punktów](references/plan-mapa-punkty.png)

| Punkt | Współrzędne | Położenie |
|---|---|---|
| 1. Strona (D-304) | 54.595130, 18.361061 | na zewnątrz, przy południowo-wschodnim narożniku budynku |
| Pinezka obecnej ramki (D-305) | 54.5951375, 18.3610469 | 1,2 m od punktu 1 |
| 2. Oficjalna wizytówka | 54.595223, 18.3608821 | wewnątrz obrysu budynku Osadnicza 3 |
| Najbliższe wejście w OpenStreetMap | 54.595209, 18.3609882 | ściana wschodnia; 10,0 m od punktu 1 i 7,0 m od wizytówki |

**Punkt strony i wizytówka są oddalone o 15,5 m.** OpenStreetMap nie podaje, do którego lokalu prowadzi wejście; właściciel potwierdził, że to wejście do B33 (R1). Dokładność obrysu i wejść zależy od autorów mapy.

### 2.2. Ustalenie: przycisk trasy podaje cudzy adres
Sprawdzone 28.12.2026 w Google Maps, pieszo i samochodem ze stacji Reda:

| Cel | Co widzi pacjent |
|---|---|
| obecny (współrzędne) | **„Osadnicza 5/L21, 84-240 Reda”** |
| proponowany (wizytówka) | **„dr KASIA DENT, Osadnicza 3/B33, 84-240 Reda”** |

Czas dojścia jest ten sam (8 min). Końcówki tras pieszych różnią się nieznacznie (550 i 600 m).

### 2.3. Rozwiązanie
| Element | Teraz | Propozycja |
|---|---|---|
| Osadzona mapa PL i EN | kod plus `H9W6+3C3 Reda` | wizytówka wskazana stałym identyfikatorem Google, nie wyszukiwaną nazwą |
| „Wyznacz trasę” / „Get directions” | współrzędne D-304 | `maps/dir/?api=1` z nazwą i adresem oraz `destination_place_id=ChIJ18oj5Jq7_UYRNTClejzzyik` ([dokumentacja Google](https://developers.google.com/maps/documentation/urls/get-started)) |
| Odnośnik „Google Maps” (Kontakt, Pierwsza wizyta; PL i EN) | wyszukiwanie współrzędnych | oficjalna wizytówka |
| `hasMap` | wyszukiwanie współrzędnych | oficjalna wizytówka |
| `sameAs` | wizytówka | bez zmian |

Bez zmian: 500 / 420 / 360 px, pełna szerokość, skala, automatyczne ładowanie, `loading="lazy"`, CSP i brak klucza API. Współrzędne D-304 zostają w dokumentacji jako punkt odniesienia.

| Obecna mapa | Propozycja (rzeczywista mapa Google) |
|---|---|
| ![Obecna](references/plan-mapa-obecna.png) | ![Wizytówka](references/plan-mapa-wizytowka.png) |

[Telefon 390 px](references/plan-mapa-wizytowka-telefon.png): karta skraca się do „Otwórz w Mapach”, ale nazwa jest przy pinezce.

### 2.4. Korekta pinezki przed wdrożeniem (R1)
**Wejście: `54.595209, 18.360988`** (54°35'42.8"N 18°21'39.6"E, kod plus `H9W6+39Q Reda`). Źródło: węzeł wejścia w OpenStreetMap, potwierdzony przez właściciela jako wejście do B33. Obecna pinezka wizytówki: 54.595223, 18.360882, czyli ok. 7 m dalej na zachód.

![Punkt wejścia w Mapach Google](references/plan-mapa-wejscie.png)

1. Właściciel: Profil Firmy → **Edytuj profil → Lokalizacja** → przy „Lokalizacja firmy” **Edytuj → Dostosuj** → przesunąć mapę, aż pinezka stanie jak na obrazie → **Gotowe → Zapisz** ([pomoc Google](https://support.google.com/business/answer/2853879?hl=pl)). Adresu nie zmieniać. Ustawiać w widoku mapy: na zdjęciu satelitarnym dach wysokiego budynku jest przesunięty względem ściany.
2. Zmiany są zwykle widoczne po ok. 10 minutach, czasem do 30 dni.
3. Weryfikacja (Claude, tylko odczyt): położenie pinezki, identyfikator miejsca, nazwa i adres, trasa pieszo i samochodem, podgląd mapy na komputerze i telefonie.
4. Dopiero potem wdrożenie, z aktualnymi współrzędnymi w adresie osadzonej mapy. Do tego czasu strona bez zmian.

### 2.5. Weryfikacja po korekcie (28.12.2026)
Właściciel przesunął pinezkę. Sprawdzone bez logowania i bez zmian w wizytówce:
- Pinezka: **54.5951767, 18.3609789** – ok. 3,6 m na południe od punktu wejścia (przed korektą ok. 7 m na zachód). Wystarczająco dokładnie.
- Nazwa, adres Osadnicza 3/B33, telefon, kasiadent.pl i identyfikator miejsca bez zmian; krótki odnośnik prowadzi do tej wizytówki.
- Trasa pieszo (8 min) i samochodem (4 min) ze stacji Reda: cel „dr KASIA DENT, Osadnicza 3/B33”, kończy się na nowej pinezce.
- Osadzona mapa PL i EN, 1440 i 390 px (Chromium): nazwa przy pinezce; karta z adresem na komputerze. Firefox i WebKit – przy testach wdrożenia.

W adresie osadzonej mapy użyć `2d18.3609789!3d54.5951767`.

Ponowne sprawdzenie 28.12.2026 o 12:58: krótki odnośnik (PL i EN), wyszukiwanie po nazwie i trasa zwracają tę samą wizytówkę w punkcie 54.5951767, 18.3609789, 3,6 m od zielonego punktu. **Google stosuje zmianę publicznie, więc nie jest ona warunkiem odbioru.**

## 3. Pakiet 3 – zakończenie D-303

### 3.1. Co zmienił tryb
| Miejsce | Skutek D-303 | Działanie |
|---|---|---|
| `/o-mnie`, `/en/about` | strona „w przygotowaniu”, `noindex`, bez canonical, hreflang, Open Graph i JSON-LD | pełne strony |
| `sitemap.xml` | 32 adresy | 34 |
| 24 kopie fotografii, `o-mnie.css`, `galeria.js` | poza wydaniem | wracają (ok. 1,7 MB) |
| PR #58: `wykluczenie_nazwiska.py`, `tryb-wydania.txt`, `tryb.sh`, blokady `/pre/`, `/test/` i produkcji | odrzucają pełne strony | punkt 3.2 |
| PR #57: robocza polityka i zapytanie do Hostido | zastąpione przez D-308 i D-319 | nic do cofania |
| Późniejsze: monitoring, `buduj-kandydata.sh`, testy | zakładają tryb | punkt 3.3 |

**Nie przywracam historycznego wydania.** Każda budowa tworzy najpierw pełną wersję z aktualnych źródeł, a tryb dopiero potem podmienia dwie strony. Pełna wersja z dzisiejszej budowy ma więc już ikony, SEO P4.3, cennik i nową politykę.

Sprawdziłem ją lokalnie:
- 141 plików, 38 stron, 34 adresy w sitemapie; `kontrola_wydania` w trybie pełnym: 0 błędów.
- Względem wydania z trybem różnią się tylko `o-mnie.html`, `en/about.html`, `sitemap.xml` i 26 przywróconych plików.
- O mnie PL i EN przy 320, 390 i 1440 px (Chromium): axe 0 naruszeń, bez przewijania i błędów, lightbox działa.
- Tytuły, opisy, canonical, wzajemny hreflang, Open Graph, ALT i galeria są obecne. Treści pochodzą z zaakceptowanych `content/o-mnie_pl.md` i `_en.md`. Obraz Open Graph pozostaje wspólny dla witryny.

### 3.2. Blokady i tryb (R3)
Po dodaniu nazwiska do Kontaktu dawny tryb przestanie się budować, bo odrzuca nazwisko poza polityką. Utrzymywanie go wymagałoby drugiej wersji Kontaktu i danych strukturalnych. Dlatego proponuję wycofanie:
- nowy wpis „Zakończenie trybu „Wykluczenie nazwiska”” i wiersz `pelny D-NNN` w `tryb-wydania.txt`;
- `buduj-kandydata.sh` publikuje pełne wydanie; nieznany stan nadal zatrzymuje budowę;
- blokada zmienia rolę: odrzuca wydanie **bez** pełnych stron O mnie, z `noindex` lub bez fotografii;
- kod i testy budowania stron tymczasowych przechodzą do archiwum, bez usuwania historii.

### 3.3. Monitoring, publikacja, wycofanie
- **Monitoring** (osobne prywatne repozytorium): `/o-mnie` i `/en/about` przechodzą z listy „poza sitemapą” do „sitemap”. Zmianę trzeba scalić bezpośrednio po publikacji; wcześniej lub później zgłosi fałszywą różnicę.
- **Wycofanie:** serwer w trybie pełnym przyjmie obecną wersję z trybem. Przywróci ona strony tymczasowe i sitemapę z 32 adresami, więc trzeba też cofnąć zmianę monitoringu. Przećwiczę to na atrapie serwera.
- **Nieodwracalność:** wycofanie nie usuwa nazwiska i zdjęć z wyszukiwarek ani archiwów.
- **Search Console:** po publikacji ponowne przesłanie sitemapy i prośba o indeksowanie obu stron, nie przed kontrolą 03.01.2027.

### 3.4. Dane lekarza i praktyki (R5, R6)
![Makieta Kontaktu](references/plan-kontakt-dane-praktyki.png)

Makieta używa obecnych stylów. Karta kontaktowa wydłuża się o 158 px na komputerze i ok. 430–490 px na telefonie. Wersja EN jest analogiczna („Katarzyna Dostatnia, dentist”, „Practice details”).

Zakres wynika z art. 5 ust. 2 i 5 [ustawy o świadczeniu usług drogą elektroniczną](https://api.sejm.gov.pl/eli/acts/DU/2024/1513/text.html): imię, nazwisko i adres, a dla zawodu regulowanego samorząd zawodowy, tytuł i państwo jego przyznania, numer w rejestrze publicznym z nazwą rejestru i organu oraz informacja o zasadach etyki. Czy przepis obejmuje tę stronę w całości, powinien potwierdzić prawnik; D-314 dotyczyła dotychczasowego sposobu prezentacji. NIP i REGON są już w polityce.

Dane strukturalne:
- nowy węzeł `Person` (`#lekarz`): imię i nazwisko, „lekarz dentysta” / „Dentist”, adres strony O mnie, portret, języki polski i angielski, miejsce pracy;
- `Dentist`: powiązanie z lekarzem (`founder`) i `taxID`;
- bez współrzędnych, ocen, opinii, cen i numeru PWZ.

Bez zmian: autor bloga to nadal nazwa gabinetu (D-028), metadane pozostałych stron także.

### 3.5. Polityka prywatności (R7)
Administrator, NIP i REGON są już podane, a D-303 nie zmienił polityki. Zakończenie trybu nie wymaga w niej zmian. Punkt 11 pozostaje dokładnie taki, jak zaakceptowano. Opis osadzonej mapy pozostaje prawdziwy.

Brakuje tylko wizytówki Google, w której pacjenci mogą pisać opinie. Propozycja na koniec sekcji 10:

> **PL:** Gabinet prowadzi także wizytówkę w Mapach Google. Jeżeli użytkownik doda tam opinię, administrator może przetwarzać nazwę jego profilu i treść opinii w celu zapoznania się z nią i udzielenia odpowiedzi – na podstawie prawnie uzasadnionego interesu (art. 6 ust. 1 lit. f RODO). Opinie są publiczne, dlatego prosimy nie podawać w nich informacji o stanie zdrowia. Google przetwarza te dane także jako odrębny administrator, zgodnie ze swoją polityką prywatności.

> **EN:** The practice also maintains a business profile on Google Maps. If a user posts a review there, the controller may process their profile name and the content of the review in order to read and respond to it, on the basis of its legitimate interests (Article 6(1)(f) GDPR). Reviews are public, so please do not include information about your health. Google also processes this data as a separate controller, in accordance with its privacy policy.

## 4. Decyzje do zastąpienia
Nowe wpisy, numery od D-350; stare zachowują treść.

| Decyzja | Zmiana |
|---|---|
| D-303 | zastąpiona w całości |
| D-305 | zastąpiona w całości |
| D-304 pkt 3 | zastąpiony w części: cel trasy i pinezka; wygląd, wymiary i ładowanie obowiązują |
| D-283 pkt 2, 3 i 5 | zastąpione w części: `hasMap`, `taxID`, powiązanie z lekarzem, `Person` |
| D-347 pkt 2 | zastąpiony w części: „`hasMap` bez zmian” |
| D-314 pkt 2 | nieaktualny (tryb trwa; dane bez zmian) |
| D-201, D-236, D-252, D-255 | warunek zgód zamyka R4 |
| D-319, D-335, D-343 pkt 5 | tylko wzmianki o trybie; pozostają historyczne |

## 5. Wykonanie po akceptacji
| Etap | Zakres |
|---|---|
| 1. Mapa | `wydanie/mapa.py`, `kontrola_wydania.py`, testy; odnośniki w `content/` i stronach Kontakt oraz Pierwsza wizyta PL/EN |
| 2. Lekarz i praktyka | `content/kontakt_*`, źródła Kontaktu PL/EN, generator (`Person`, `Dentist`), polityka PL/EN |
| 3. Zakończenie trybu | `tryb-wydania.txt`, `wykluczenie_nazwiska.py`, `buduj-kandydata.sh`, skrypty i testy `/pre/`, `/test/`, produkcji |
| 4. Dokumentacja | DECISIONS, MAPA_GOOGLE, WYKLUCZENIE_NAZWISKA (historyczny), UTRZYMANIE, SEO, IMPLEMENTATION_GUIDE, WZORZEC_KONTAKTU, WZORZEC_O_MNIE, README |
| 5. Testy i kandydat | regresja 38 stron (Chromium, Firefox, WebKit; 320/390/1440), axe, klawiatura, mapa na żywo, JSON-LD, testy jednostkowe, wdrożenie i wycofanie na atrapie |

- **Gałąź i PR-y:** `feat/mapa-i-zakonczenie-d303` w `kasiadent` i `kasiadent-zrodla` oraz jeden PR w `kasiadent-monitoring`. Strony zablokowane (D-154) aktualizuję z kopią archiwalną i nową sumą.
- **Zgoda na plan obejmuje:** zmiany powyższych plików, budowę kandydatów, testy, `git add`, `commit`, `push` tych gałęzi i otwarcie PR-ów. Nie obejmuje scalania, publikacji, `/pre/`, zmian w profilu Google ani usuwania gałęzi.
- **Odbiór:** podgląd Kontaktu i O mnie PL/EN, raport testów i suma kandydata. Obecna suma `2233c510…002f` przestanie być aktualna.

## 6. Ryzyka
- Format adresu osadzonej mapy nie jest opisany w dokumentacji Google, tak jak przy obecnej mapie. Kontrola wydania pilnuje adresu, a wygląd mapy sprawdzamy po publikacji.
- Zmiana lub zawieszenie Profilu Firmy wpłynie na mapę i odnośniki.
- Dane PWZ, RPWDL i izby pochodzą wyłącznie od właściciela; bez nich nie opublikuję tekstu zastępczego.
