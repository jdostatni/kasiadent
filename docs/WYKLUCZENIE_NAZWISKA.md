# Tryb wydania „Wykluczenie nazwiska” (2026-12-12)

**ZAKOŃCZONY NA STAŁE (D-351 i D-352, 2026-12-28).** Produkcja (stan 2026-12-28): wydanie z 27.12 z zastępczymi stronami O mnie, poza sitemap (32 adresy). Pełne strony (34 adresy) są w kandydacie pakietów 1 i 3 (D-353), jeszcze nieopublikowanym. Dokument jest historyczny: poniższych poleceń i blokad nie stosować. Skrypty trybu przeniesiono do `wydanie/archiwum-d303/`.

Obowiązuje strażnik kompletności: wydanie bez pełnych stron O mnie PL i EN (biogram, fotografie, galeria, canonical, bez `noindex`, pozycje w sitemapie) nie zbuduje się (`wydanie/komplet_o_mnie.py` w `buduj-kandydata.sh` i `przedprodukcja.py`) ani nie zostanie opublikowane (`wydanie/pre/komplet.sh` przed wysyłką i na serwerze). Wycofanie do wcześniej zapisanej kopii jest dozwolone i wyświetla ostrzeżenie.

**Status: zatwierdzony (D-303), scalony do `main` (PR #58), wdrożony na `/pre/` 2026-12-12; od 2026-12-13, 20:10 jest tam `cennik-main-a0f008b`, nadal w tym trybie; `/test/` i produkcja bez zmian.** Wyniki wdrożenia: `docs/archiwum/PLAN_WDROZENIA_PRE_WYKLUCZENIE.md`, pkt 7. Publikację pełnych stron O mnie blokują skrypty wdrożeniowe (pkt 4.2).

## 1. Zasady

- `/o-mnie` i `/en/about` pokazują informację o przygotowywaniu strony zamiast biogramu i galerii.
- Tryb **nie ma daty wygaśnięcia**. Włączenie na serwerze i powrót do pełnych stron wymagają wyraźnego polecenia właściciela.
- Pełne teksty i fotografie pozostają w źródłach i w pełnym wydaniu. Niczego nie usunięto ani nie zmieniono.
- Polityki prywatności PL i EN pozostają bez zmian. Podają tożsamość administratora i nie wolno jej usunąć bez rozwiązania zaakceptowanego przez prawnika.
- Marka „dr KASIA DENT”, logo, domena i adres e-mail gabinetu nie są objęte trybem.
- Tryb dotyczy witryny. Nie obejmuje repozytorium ani historii Git, które pozostają publiczne (D-303).

## 2. Wynik audytu

Sprawdzono pełne wydanie PL + EN `produkcja-opt-20261208-en-e`: 141 plików, w tym 38 stron HTML. Szukano imienia i nazwiska we wszystkich odmianach: w treści plików, ich nazwach i metadanych obrazów.

| Miejsce | Wynik | Działanie trybu |
|---|---|---|
| `/o-mnie`, `/en/about`: `title`, opis, Open Graph, podpis, ALT portretu | **występuje** | strona tymczasowa |
| Polityki prywatności PL i EN, sekcja 1 | **występuje** (ujawnienie prawne) | bez zmian |
| Nazwy 24 plików fotografii O mnie | samo zdrobnienie imienia, bez nazwiska | pliki poza wydaniem |
| `sitemap.xml` | bez nazwiska; zawiera adresy obu stron | dwa adresy usunięte (34 → 32) |
| Strona główna, usługi, cennik, pierwsza wizyta, kontakt, blog (PL i EN) | nie występuje | bez zmian |
| JSON-LD (`Dentist`, `WebSite`, okruszki), stopka, menu, strony 404 | nie występuje; blog nie podaje autora | bez zmian |
| Pozostałe teksty ALT, obraz Open Graph, EXIF i XMP | nie występuje | bez zmian |
| CSS, JS, PHP, SVG, `robots.txt`, licencje czcionek, `.htaccess` | nie występuje | bez zmian |

Poza stronami O mnie nie ma też pośrednich informacji, takich jak uczelnia lub rok dyplomu. Odnośnik do Map Google prowadzi do samych współrzędnych.

**Ograniczenie:** dopóki polityki podają tożsamość administratora, nazwisko można znaleźć na publicznej stronie. Obie strony mają `noindex`, więc nie powinny pojawiać się w wynikach wyszukiwania.

## 3. Ujawnienia prawne a treści prezentacyjne

| Rodzaj | Przykłady | Zasada w trybie |
|---|---|---|
| **Prezentacja** | biogram, portret, galeria, metadane O mnie | ukryte do odwołania |
| **Ujawnienie wymagane prawem** | tożsamość i dane kontaktowe administratora w polityce (art. 13 ust. 1 lit. a RODO) | pozostaje |
| **Do oceny prawnika** | oznaczenie usługodawcy i przedsiębiorcy na stronie, dane praktyki zawodowej, klauzula przy formularzu | bez zmian do czasu odpowiedzi |

Pytania do prawnika:

1. Czy tożsamość administratora wystarczy podać wyłącznie w polityce prywatności?
2. Czy inne przepisy wymagają podania imienia i nazwiska osoby prowadzącej praktykę na stronie, np. przepisy o usługach świadczonych drogą elektroniczną, o przedsiębiorcach lub o działalności leczniczej?
3. Czy istnieje dopuszczalna forma, która ogranicza widoczność nazwiska, a spełnia te obowiązki?

Pytanie o tożsamość administratora jest też na liście dla prawnika w PR #57.

**2026-12-14:** właściciel przekazał pozytywną odpowiedź prawną o obecnym sposobie prezentowania danych identyfikacyjnych (D-314). Nic nie zmieniamy; tryb trwa.

## 4. Jak działa tryb

### 4.1. Budowa wydania

Narzędzie `wydanie/wykluczenie_nazwiska.py` działa między optymalizacją a wariantem `/pre/`. Generatory witryny nie zostały zmienione.

```
generator → wydanie/optymalizuj.py → wydanie/wykluczenie_nazwiska.py buduj → (dla /pre/) wydanie/przedprodukcja.py
```

- `buduj <pełne wydanie> <nowy katalog>` sprawdza manifest pełnego wydania i tworzy osobne wydanie. Nie zmienia wejścia i nie nadpisuje istniejących katalogów.
- Wynik zawiera `public_html/` do publikacji oraz `poza-wydaniem/` z pełnymi stronami, fotografiami i plikami używanymi tylko przez nie. Tryb jest zapisany w `raport.json`.
- `sprawdz <katalog> --tryb wykluczenie` odrzuca wydanie, jeżeli:
  - imię lub nazwisko występuje gdziekolwiek poza politykami;
  - w wydaniu są fotografie O mnie;
  - strony tymczasowe nie mają `noindex` albo są w mapie witryny;
  - z polityki zniknęła tożsamość administratora;
  - nie działa odnośnik względny.
- `sprawdz <katalog> --tryb pelny` potwierdza powrót do pełnych, indeksowanych stron.

Względem pełnego wydania zmieniają się trzy pliki: `o-mnie.html`, `en/about.html` i `sitemap.xml`. Poza wydanie trafiają 24 fotografie oraz `o-mnie.css` i `galeria.js`. Pozostałe 112 plików jest bajtowo identycznych.

### 4.2. Automatyczna blokada

Obowiązujący tryb zapisuje plik `wydanie/tryb-wydania.txt`. Skrypty czytają go same i nie mają opcji pominięcia kontroli.

| Miejsce | Co blokuje |
|---|---|
| `wydanie/przedprodukcja.py` | zbudowanie wariantu `/pre/` z pełnego wydania |
| `wydanie/pre/wdroz-pre.sh strona` | wysyłkę – kontrola przed połączeniem z serwerem |
| `wydanie/pre/pre-serwer.sh` (na serwerze) | rozpakowanie, podmianę i **przywrócenie starszej, pełnej wersji**, także przy ręcznym wywołaniu |
| `wydanie/prod/` (projekt, tylko atrapa) | to samo dla przyszłej produkcji (pkt 4.3) |
| `narzedzia/wdroz-test.sh` (lokalnie, poza Git) | wdrożenie i wycofanie na `/test/` |
| `wydanie/wykluczenie_nazwiska.py blokada <katalog>` | kontrola dowolnego wydania, także produkcyjnego; kod 2 = nie publikować |

Blokada sprawdza to samo co `sprawdz --tryb wykluczenie`, z wyjątkiem odnośników, które kontroluje tylko wersja w Pythonie.

- **Wątpliwość oznacza wykluczenie.** Brak pliku trybu, błąd zapisu lub nieznana wartość nie zdejmują blokady.
- **Zdjęcie blokady** wymaga wiersza `pelny D-NNN` oraz wpisu D-NNN w `docs/DECISIONS.md` o tytule „Zakończenie trybu „Wykluczenie nazwiska””. Sama zmiana pliku nie wystarczy.
- **Ręczne wywołanie skryptu serwerowego** nie przyjmuje pełnych stron. Informację o zakończeniu trybu dołącza tylko skrypt wdrożeniowy, po sprawdzeniu rejestru decyzji; argument polecenia jej nie zastępuje.
- **Awaria hasła po podmianie:** jeśli poprzednia wersja `/pre/` zawiera pełne strony, skrypt nie przywraca jej, tylko wyłącza `/pre/`. Dotyczy to także pierwszego wdrożenia trybu, bo na `/pre/` jest teraz pełna wersja.

**Czego blokada nie obejmuje:**

- ręcznego wgrania plików przez FTP lub panel Hostido ani celowej zmiany skryptów – blokada zapobiega przypadkowemu wdrożeniu, nie chroni przed osobą z pełnym dostępem do serwera lub repozytorium;
- skryptów uruchomionych ze starszej gałęzi (sprzed PR #58);
- prawdziwej produkcji, bo jej wdrożenie nie jest jeszcze zaimplementowane (pkt 4.3).

`/test/`: lokalny skrypt odrzuca pełne strony. Obecny generator `/test/` nie tworzy wydania w trybie wykluczenia, więc nowych wersji `/test/` nie da się wdrożyć, dopóki tryb obowiązuje.

### 4.3. Projekt wdrożenia produkcyjnego (niezatwierdzony)

`wydanie/prod/wdroz-prod.sh` i `prod-serwer.sh`. Skrypt odmawia pracy bez atrapy serwera i nie zawiera połączenia z Hostido.

1. Lokalnie: poprawny manifest, sumy i identyczna **pełna lista** plików; suma SHA-256 manifestu równa sumie zatwierdzonego wydania (drugi argument `strona`); blokada trybu; adres kontroli musi odpowiadać po HTTPS.
2. Wysyłka obok katalogu WWW, na serwerze ponowna kontrola katalogu domeny (musi istnieć, bez dowiązań), sum, listy plików, wymagań produkcji (przekierowanie na `www`, brak hasła i `noindex` testowego, brak HSTS) i trybu.
3. Zapis sum zastępowanej wersji i podmiana katalogu przez zmianę nazwy; przy błędzie lub sygnale w trakcie zamiany poprzednia wersja wraca. `.well-known` (certyfikat) przechodzi do nowej wersji; poprzednia trafia do `~/wydania`.
4. Kontrola po podmianie: strona główna i obie strony O mnie. Błąd przywraca poprzednią wersję, jeśli jest zgodna z trybem.
5. Jeśli poprzedniej nie wolno przywrócić, nowe wydanie zostaje, a skrypt kończy się alarmem (kod 4). Wyłączenie witryny wymagałoby decyzji właściciela.
6. Wycofanie sprawdza, czy kopia nie zmieniła się od zapisania. Po przerwaniu, po którym brak `public_html`, wdrożenie odmawia i wskazuje wycofanie.

Polecenia tylko do odczytu: `wdroz-prod.sh porownaj <wydanie>` (pliki na serwerze wobec manifestu) i `kontrola-prod.py <wydanie> [--php]` (certyfikat, przekierowania, nagłówki, CSP, cache, 404, pliki niedostępne).

Do ustalenia przed użyciem: ścieżka domeny po jej dodaniu w panelu, połączenie SSH, wdrożenie aplikacji formularza i jej konfiguracji.

Próba: `KD_PYTHON=… bash wydanie/prod/test-wdroz-prod.sh <wydanie-w-trybie> <pełne-wydanie> <nowy-katalog>`.

## 5. Strony tymczasowe (zatwierdzone, D-303)

Układ i style strony 404 (`blad-404.css`), bez nowych stylów. Menu, przełącznik języka, stopka i dolny pasek „Umów wizytę” są takie same jak na pozostałych stronach.

![Strony tymczasowe PL i EN – desktop i telefon](references/wykluczenie-nazwiska-strony-tymczasowe.png)

| Element | PL | EN |
|---|---|---|
| Napis w miejscu „404” | O mnie | About me |
| H1 | Strona w przygotowaniu | Page in preparation |
| Tekst | Pracujemy nad treścią tej podstrony. Zapraszamy do zapoznania się z naszymi usługami. | We are working on the content of this page. Please feel free to explore our services. |
| Przycisk (jak na stronie 404) | Wróć na stronę główną | Return to the home page |
| `title` | Strona w przygotowaniu \| dr KASIA DENT | Page in preparation \| dr KASIA DENT |
| Opis | Ta podstrona gabinetu dr KASIA DENT w Redzie jest w przygotowaniu. | This page of the dr KASIA DENT dental practice in Reda is being prepared. |
| Robots | `noindex, follow` | `noindex, follow` |

Strony odpowiadają kodem 200 i nie mają `canonical`, `hreflang`, Open Graph ani JSON-LD. Przekierowanie, 404 i 503 odrzucono: pozycja „O mnie” pozostaje w menu i powinna prowadzić do działającej strony.

## 6. Skutki dla SEO

- Witryna nie jest jeszcze publiczna, więc nie traci obecnych pozycji.
- Strony O mnie nie będą indeksowane, a wyszukiwanie gabinetu po nazwisku nie doprowadzi do nich.
- Brak informacji o lekarzu osłabia wiarygodność treści medycznych w oczach użytkowników i może ją osłabić w ocenie wyszukiwarek. Tego skutku nie da się usunąć innymi ustawieniami.
- Pozostałe strony, ich metadane, dane strukturalne i `hreflang` nie zmieniają się. Mapa witryny ma 32 adresy zamiast 34.
- Po powrocie Google musi ponownie odwiedzić strony. Może to potrwać od kilku dni do kilku tygodni.
- **Ujawnienia nie da się w pełni cofnąć.** Po publikacji pełnych stron nazwisko może pozostać w wyszukiwarkach i archiwach internetowych. Jeśli tryb ma obowiązywać, powinien być włączony od pierwszej publikacji.

## 7. Testy i odwrócenie zmian

### 7.1. Wykonane lokalnie (wydanie `wykluczenie-20261212-b`)

| Test | Wynik |
|---|---|
| Testy skryptów wydania, w tym trybu i blokady na prawdziwym wydaniu | zaliczone |
| Próba wdrożenia `/pre/` na atrapie serwera | 36/36, w tym 11 testów blokady |
| Próba wdrożenia i wycofania `/test/` na atrapie serwera | pełna wersja odrzucona, wersja w trybie przyjęta |
| Próby obejścia: pominięcie kontroli lokalnej, brak trybu w poleceniu, `pelny` bez decyzji, wycofanie do pełnej wersji | zablokowane |
| Bajtowe odtworzenie pełnego wydania; zdjęcie blokady po wpisie decyzji | działa |
| HTTP na lokalnym Apache: 200, 301, 404 PL i EN | 54/54 |
| Fotografia i arkusz O mnie pod dawnymi adresami | 404 |
| Walidator HTML, obie strony | 0 błędów |
| axe (WCAG 2.2 AA i dobre praktyki), 390 i 1440 px | 0 naruszeń |
| Przewijanie poziome, 6 szerokości (320–1440 px); konsola | 0 problemów |
| Przełącznik języka i przycisk | działają |
| Zgodność z `przedprodukcja.py` (katalog lokalny) | OK |
| Pełne wydanie po pracach | zgodne z manifestem, tryb „pelny” OK |

Nie powtarzano testów 36 pozostałych stron, bo ich pliki są identyczne. Na Hostido niczego nie sprawdzano.

### 7.2. Przed wdrożeniem (dla `/pre/` wykonane 2026-12-12)

Dokładne polecenia, kontrole i odzyskiwanie po awarii dla `/pre/`: `docs/archiwum/PLAN_WDROZENIA_PRE_WYKLUCZENIE.md`.

1. Praca na aktualnym `main` (tam działa blokada).
2. Na `/pre/`: obie strony na telefonie i desktopie, `noindex`, dawne adresy fotografii → 404, brak hasła → 401.
3. `python wydanie/kontrola_wydania.py <public_html>` (komplet stron, canonical, hreflang, przełącznik języka, dane strukturalne, sitemap). Starsze skrypty kontroli SEO na `/pre/` oczekują 34 adresów.
4. Przed publikacją: wyszukanie nazwiska w odpowiedziach serwera dla wszystkich adresów, z wyjątkiem polityk.

### 7.3. Każde kolejne wydanie w czasie obowiązywania trybu

Najpierw powstaje pełne wydanie, potem wydanie w trybie wykluczenia. Pominięcie drugiego kroku zatrzymuje budowę i wdrożenie (pkt 4.2).

### 7.4. Powrót do pełnych stron

1. Wyraźne polecenie właściciela i wpis w rejestrze decyzji: „Zakończenie trybu „Wykluczenie nazwiska””.
2. Wiersz `pelny D-NNN` w `wydanie/tryb-wydania.txt` i dostosowanie testu `test_obowiazuje_wykluczenie` – osobny PR.
3. Użycie pełnego wydania. Jeżeli witryna zmieniła się w międzyczasie – zbudowanie nowego z tych samych źródeł.
4. `wykluczenie_nazwiska.py blokada` na pełnym wydaniu, następnie kontrola na `/pre/`.
5. Wdrożenie po osobnej zgodzie. Poprzedni katalog na serwerze pozostaje kopią do wycofania.
6. W Search Console: ponowne przesłanie mapy witryny i prośba o zindeksowanie `/o-mnie` i `/en/about`.

Na serwerze nie trzeba zmieniać bazy, `.htaccess` ani DNS.

### 7.5. Pełny przegląd po scaleniu (wydanie `wykluczenie-20261212-c`, 2026-12-12)

Zbudowane od generatora: pełne wydanie jest bajtowo identyczne z `en-e`, a wydanie w trybie z poprzednim kandydatem. Wszystkie 38 stron: 228 przebiegów w 6 szerokościach, axe 76 bez naruszeń, menu mobilne, 128 odnośników i 92 kotwice, brak błędów JavaScript i zasobów zewnętrznych; walidator HTML 0 błędów (42 komunikaty informacyjne); HTTP 54/54; atrapa `/pre/` 40/40; atrapa produkcji 14/14.

## 8. Decyzje właściciela

| Nr | Decyzja (D-303, 2026-12-12) |
|---|---|
| WN-1 | Teksty i założenia stron tymczasowych PL i EN zaakceptowane (pkt 5). |
| WN-2 | Repozytorium pozostaje publiczne. Tryb dotyczy witryny, nie repozytorium ani historii Git. |
| – | Automatyczna blokada pełnych stron O mnie na czas trybu (pkt 4.2). |
| – | Wszystkie prawnie wymagane dane administratora pozostają do rozstrzygnięcia prawnego (pkt 3). |

Tryb wdrożono na `/pre/` 2026-12-12 za osobną zgodą (`docs/archiwum/PLAN_WDROZENIA_PRE_WYKLUCZENIE.md`, pkt 7). Kolejne wdrożenia, `/test/` i publikacja wymagają osobnych zgód.

## 9. Poza zakresem witryny

Tryb nie obejmuje miejsc, które właściciel może sprawdzić samodzielnie:

- nazwa nadawcy w Gmailu, którą pacjent zobaczy w odpowiedzi na wiadomość z formularza;
- Profil Firmy w Google, media społecznościowe i portale z opiniami;
- rejestry publiczne, których wpisów strona nie zmienia.
