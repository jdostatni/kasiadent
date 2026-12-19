# Plan kompletnej wersji angielskiej (EN)

**Stan:** zatwierdzony 2026-12-08 (D-300) ze zmianami organizacyjnymi: tłumaczenia bez akceptacji pośrednich, jeden końcowy pakiet do oceny (D-300 pkt 2 i 6). Plan nie zmienia zatwierdzonych decyzji. Publikacja PL + EN nastąpi razem, po osobnej zgodzie (D-296).

## 1. Cel i zasady
- Kompletna wersja EN wszystkich stron PL pod `/en/`, według zatwierdzonej mapy `content/docs/URL_MAP_PL_EN.md`. Obejmuje 19 adresów: 17 stron, politykę prywatności i dokument błędu 404.
- **Bez zmian PL.** Wynik PL generatorów ma być bajtowo identyczny przed i po zmianach; potwierdzają to sumy kontrolne wszystkich plików PL.
- **Bez zmian wyglądu.** EN używa tych samych szablonów, arkuszy, zdjęć i komponentów co PL. Jedyny dopuszczony wyjątek to zatwierdzone odstępy nagłówka EN przy 1100–1159 px (D-146). Nowych stylów nie dodajemy; jeśli dłuższy tekst EN się nie mieści, zgłoszę to w raporcie zamiast zmieniać wygląd.
- **Język:** angielski brytyjski (en-GB). Zatwierdzone teksty EN już go używają (np. „colour”, „centre”). Atrybut `lang="en"`, `og:locale` `en_GB`.
- **Źródła tekstów:**
  - zatwierdzone pliki `content/*_en.md` (D-141);
  - etykiety interfejsu `docs/UI_LABELS_PL_EN.md`;
  - telefon w formacie `+48 505 518 718` (D-146, D-147).
- Tłumaczenie jest wierne PL: bez nowych twierdzeń medycznych, cen, danych i obietnic (`CLAUDE.md` pkt 1). Ceny w PLN, jak w PL.
- Przełącznik PL/EN wraca w wydaniu razem z EN (D-282 pkt 3). Prowadzi do odpowiednika strony, bez zapamiętywania wyboru i bez automatycznego przekierowania (D-070).
- Środowisko testowe EN to `/pre/en/` (D-297). `/test/` pozostaje bez zmian.

## 2. Stan wyjściowy tekstów EN

| Strona | PL → EN | Stan tekstu EN |
|---|---|---|
| Strona główna | `/` → `/en/` | zatwierdzony (D-141); prototyp `podstrony/en/index.html` istnieje |
| 7 usług | `/uslugi/…` → `/en/services/…` | zatwierdzone 15.11; treść PL od tego czasu bez zmian. Prototyp Endodoncji EN istnieje; pozostałe do wygenerowania |
| Cennik, Kontakt, Pierwsza wizyta, O mnie | → `/en/pricing`, `/en/contact`, `/en/first-visit`, `/en/about` | zatwierdzone, ale **PL zmieniane później** (integracje K5, C3, BP, O2, galeria, metadane). EN wymaga uzgodnienia z aktualnym PL |
| 3 artykuły | `/blog/…` → `/en/blog/…` | zatwierdzone; PL zmienione 29.11 (metadane, autor). Do porównania |
| Usługi – indeks, Blog – indeks | `/uslugi`, `/blog` → `/en/services`, `/en/blog` | **brak EN** (`uslugi_pl.md`, `blog_pl.md` powstały później) |
| Polityka prywatności | → `/en/privacy-policy` | **brak EN** |
| 404 | `/404` → `/en/404` | **brak EN** (D-229) |
| Elementy interfejsu bez pary EN | – | **brak EN**: okruszki, galeria (przyciski, podpisy, teksty alternatywne), formularz P3 (etykiety, podpowiedzi, błędy, komunikaty 503/429, klauzula), strona 404, link do ustawień prywatności, tekst alternatywny obrazu OG |

## 3. Etapy

Każdy etap to osobna gałąź i osobny PR, bez merge. Pliki wygenerowane poza repozytorium trafiają do nowych katalogów.

**E0 – inwentaryzacja**
- Porównam każdą stronę PL ze stanem z 15.11 (git) i z plikiem EN. Powstanie lista różnic: sekcje dodane, zmienione i usunięte, metadane, teksty alternatywne, etykiety.
- Zbiorę wszystkie teksty interfejsu bez pary EN z prototypów, skryptów JS i generatorów.
- Wynik: tabela w pakiecie E1. Bez zmian w plikach źródłowych.

**E1 – pakiet tekstów EN do jednej akceptacji** (gałąź `content/en-teksty`)
- Aktualizacja plików `content/*_en.md` tam, gdzie PL zmieniło się po 15.11. Zatwierdzone zdania EN zostają; dodaję tylko odpowiedniki nowych lub zmienionych fragmentów PL, oznaczone w diffie.
- Nowe pliki: `uslugi_en.md`, `blog_en.md`, `polityka-prywatnosci_en.md`, `strona-404_en.md`.
- Uzupełnienie `docs/UI_LABELS_PL_EN.md` o nowe etykiety w sekcji „do akceptacji” (zatwierdzone pary pozostają bez zmian).
- Metadane EN wszystkich stron (`metaTitle`, `metaDescription`) z limitami długości jak w PL. Teksty alternatywne zdjęć EN. Tekst alternatywny obrazu OG po angielsku.
- Jeden dokument przeglądowy `docs/archiwum/EN_PAKIET_AKCEPTACJI.md`: dla każdej pozycji PL ↔ EN obok siebie, ze statusem (zatwierdzone / nowe / zmienione).
- **Właściciel zatwierdza cały pakiet raz** (pkt 6, D1). Do tego czasu teksty EN mają status roboczy i nie trafiają do wydania.

**E2 – generatory dwujęzyczne** (gałąź `feat/en-generatory`)
- Parametr języka we wszystkich generatorach podstron:
  - teksty z `*_en.md` i etykiet;
  - prefiks `/en/`;
  - linki według mapy URL;
  - `lang`.
- Generatory to `generuj.py` (usługi i strona główna) oraz `buduj-cennik.py`, `buduj-blog-pw.py`, `buduj-o-mnie.py`, `buduj-kontakt-p3.py`, `buduj-polityka.py` i strona 404. Wyniki trafiają do prototypów `kasiadent-prototypy/podstrony/en/…`.
- Blokady (D-154, D-259): nowe wpisy dla plików EN w `uslugi.json` dopiero po akceptacji E1. Kontrola blokad obejmuje PL i EN.
- Formularz EN:
  - ten sam punkt końcowy i te same zabezpieczenia;
  - komunikaty JS po angielsku;
  - zgłoszenie oznaczone językiem;
  - wiadomość do gabinetu po polsku z oznaczeniem „EN”.
  Testy backendu i e2e w obu językach.
- Testy:
  - suma kontrolna wyniku PL bez zmian;
  - parzystość struktury PL/EN: ten sam DOM i te same klasy, różni się tylko tekst;
  - linki EN wyłącznie do `/en/…` (poza przełącznikiem);
  - brak polskich znaków w EN poza nazwami własnymi.

**E3 – kontrola wizualna EN** (bez PR, jeśli nie trzeba poprawek)
- Zrzuty EN i PL przy 320, 390, 768, 1024, 1150 i 1440 px dla wszystkich stron.
- Kontrola przepełnień tekstu, przewijania poziomego, kontrastu, fokusu i działania bez JS. Narzędzia: zainstalowany Playwright i Edge.
- Zbiorczy zestaw zrzutów do wglądu właściciela. Wygląd się nie zmienia, więc nie jest to osobna akceptacja.

**E4 – warstwa SEO EN** (gałąź `feat/en-seo`)
- Generator produkcyjny:
  - canonical EN na siebie;
  - hreflang `pl` i `en` dla każdej pary, z odnośnikiem do siebie (D3, pkt 6);
  - Open Graph EN;
  - JSON-LD: `WebSite`, `Dentist` i `BreadcrumbList` z `inLanguage`, nazwy EN okruszków;
  - `sitemap.xml` z adresami EN (bez 404 i polityki prywatności, jak w PL);
  - przełącznik widoczny.
- `.htaccess`: dokument błędu `/en/404` dla adresów pod `/en/` (najpierw próba na LiteSpeed, jak w pkt 9 audytu), reguły 301 dla `.html` i ukośnika także w `/en/`.
- `robots.txt` bez zmian (D-284).

**E5 – wydanie PL + EN na `/pre/`** (gałąź `feat/en-pre`, wdrożenie po merge E1–E4)
- Budowa: `buduj-witryne-produkcja.py`, następnie `optymalizuj.py` i `przedprodukcja.py`; wdrożenie przez `wdroz-pre.sh strona`.
- Kontrole rozszerzone o EN:
  - `kontrola-pre.py`: wszystkie pliki EN, 404 EN, hreflang i canonical;
  - `kontrola-bez-hasla.py`;
  - przeglądarka: desktop i mobile, formularz EN (503 „wysylka”, 429), strona 404 EN, przełącznik na każdej parze stron;
  - odcisk `/test/`.
- Kontrola z hasłem wymaga hasła właściciela (ukryte pole, jak w Z3–Z5); pozostałe kontrole bez hasła.

**E6 – raport końcowy EN**
- Wyniki, pozostałe warunki publikacji i wpis do `docs/archiwum/WARUNKI_PUBLIKACJI.md`. Wpisy w rejestrze decyzji dopiero na polecenie właściciela.

## 4. Testy (D-168)
- E2 i E4 to poziom B: nowe strony i komponenty.
- E5 to poziom C: pełna kontrola przed publikacją, raz dla wydania PL + EN.
- Wykorzystam wcześniejsze wyniki PL: kontrola sum PL zastępuje ponowne testy wizualne PL.
- Nie powtarzam testów Z3–Z5 infrastruktury; sprawdzam tylko to, co dochodzi z EN.

## 5. Ryzyka
- Dłuższe teksty EN w stałych elementach (nagłówek, kafelki, przyciski, okruszki przy 320 px) mogą nie mieścić się w układzie. Wykryje je E3; zgłoszę je z wariantami, bez samodzielnej zmiany wyglądu.
- Zmiany PL po 15.11 bez odpowiednika EN. E0 ma wykryć wszystkie; kontrola parzystości struktury w E2 jest drugą zaporą.
- Tłumaczenie treści medycznych i prawnych: wymagana weryfikacja medyczna (warunek publikacji także dla PL) i decyzja D2.
- Dokument błędu w `/en/` na LiteSpeed: osobna próba przed wdrożeniem. Odstępstwo z D-299 dotyczy też `/en/404.html` i będzie sprawdzane razem z nim.
- Formularz EN: wiadomości do gabinetu po polsku, potwierdzenia dla pacjenta tylko na stronie (nie wysyłamy e-maili do pacjenta – jak w PL).

## 6. Decyzje właściciela (tylko niezbędne)

| Nr | Decyzja | Rekomendacja |
|---|---|---|
| D1 | Akceptacja pakietu tekstów EN (E1): zaktualizowane i nowe teksty, metadane, etykiety, teksty alternatywne | Jedna zbiorcza akceptacja dokumentu `EN_PAKIET_AKCEPTACJI.md`; poprawki zgłoszone w jednej wiadomości |
| D2 | Status prawny polityki prywatności EN | Tłumaczenie z dopiskiem „In case of any discrepancy, the Polish version prevails.”; przed publikacją ta sama weryfikacja prawna co PL |
| D3 | Model hreflang i JSON-LD: dotąd propozycja SEO-D6-B bez akceptacji | Kody `pl` i `en` w `<head>`, wzajemne i z odnośnikiem do siebie, bez `x-default`; każda wersja ma własny canonical; JSON-LD z `inLanguage`, bez osobnych typów `WebPage` |
| D4 | Rejestr: D-169 (EN dopiero po publikacji PL) jest sprzeczna z D-296 (publikacja PL + EN razem) | Nadać D-169 status „Zastąpiona przez D-296” w zakresie kolejności (poprawka statusu, bez zmiany treści) |

Wszystkie pozostałe kwestie rozstrzygam sam i opisuję w raportach etapów. Należą do nich nazwy, struktura generatorów, testy, sposób oznaczenia języka w zgłoszeniu i układ katalogów.

## 7. Operacje objęte zgodą po akceptacji planu
- Gałęzie `content/en-teksty`, `feat/en-generatory`, `feat/en-seo`, `feat/en-pre`. Zmiany w `content/`, `docs/` (bez `DECISIONS.md` i `REVIEW.md`), `wydanie/`, generatorach w `kasiadent-podstrony-raport/narzedzia/` i prototypach EN w `kasiadent-prototypy/podstrony/en/`.
- Lokalne testy i przeglądarka. `git add`, `commit`, `push` gałęzi zadania, PR (także stos PR).
- Wdrożenie scalonego kodu EN na `/pre/` oraz próby w katalogach próbnych `/pre/kd-proba-*`, jak w Z3–Z5.
- Bez zgody nie wykonam: merge, publikacji publicznej, zmian DNS i poczty, zmian PL, wyglądu ani `/test/`, nowych narzędzi i zależności.
