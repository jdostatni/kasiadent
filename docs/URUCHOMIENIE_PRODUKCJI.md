# Uruchomienie produkcyjne – przebieg, domena i poczta, telefony, decyzje właściciela

**Stan:** 2026-12-14. **Nic z tego nie zostało wykonane na Hostido, w DNS ani w poczcie.** Dokument nie zastępuje decyzji ani zgód z `CLAUDE.md`. Szczegóły techniczne: `docs/WDROZENIE_PRODUKCYJNE.md`.

## 1. Etapy i zgody

| Etap | Co | Zmienia publiczną stronę? | Warunek |
|---|---|---|---|
| **A** – lokalnie | akceptacje treści, zdjęcie RTG, daty bloga, ostateczne polityki, nowe wydanie i jego suma | nie | decyzje z pkt 6 |
| **B** – serwer, bez publikacji | domeny w panelu, PHP 8.3, rozpoznanie, kod formularza poza `public_html` | nie | zgoda na `odczyt` i `serwer` |
| **C** – domena | DNS, certyfikaty, skrzynki, przekierowanie, DKIM | adres zaczyna pokazywać stronę domyślną hostingu (nie naszą) | zmiany DNS i poczty (właściciel) |
| **D** – wiadomości | konfiguracja SMTP, baza, cron | nie – formularz działa dopiero po etapie E | zgoda na `wiadomosci`; zamknięte warunki prawne |
| **E** – publikacja | podmiana `public_html` | **tak** | zgoda na `publikacja` (D-296) |

Nie ma trybu ukrytego na domenie docelowej: etap E jest publikacją. Kolejność w sesji: B i C wcześniej, potem D → E.

**Odblokowanie połączenia:** dla każdego zakresu wpis w `docs/DECISIONS.md` o tytule `### D-NNN – Hostido produkcja: <zakres>` i wiersz `<zakres> D-NNN` w `wydanie/prod/autoryzacja.txt`. Bez obu skrypt odmawia przed jakimkolwiek połączeniem. Po uruchomieniu wiersze można usunąć.

## 2. Jedna sesja uruchomieniowa

**Przed sesją muszą być gotowe:** etap A; domena na koncie i DNS rozpropagowany; `https://www.kasiadent.pl/` odpowiada bez ostrzeżenia; skrzynka nadawcy i przekierowanie `kontakt@` utworzone; zapisane zgody dla czterech zakresów; klucz SSH załadowany w agencie.

Polecenia w PowerShell z katalogu repozytorium; `$b = 'C:\Program Files\Git\bin\bash.exe'`.

| Nr | Kto uruchamia | Polecenie (`& $b wydanie/prod/…`) | Kryterium przejścia dalej |
|---|---|---|---|
| 1 | Claude | `wdroz-prod.sh rozpoznanie` | domena jest; dowiązania zrozumiałe; PHP 8.3 z rozszerzeniami; zapisany `stan_public_html` |
| 2 | Claude | `wdroz-prod.sh aplikacja` | „aplikacja podmieniona” |
| 3 | **właściciel** | `wdroz-prod.sh konfiguracja <host-SMTP> 465 ssl <użytkownik> <nadawca>` | „konfiguracja produkcyjna utworzona” (hasło wpisane dwa razy, niewidoczne) |
| 4 | Claude | `wdroz-prod.sh inicjuj`, `cron-wlacz`, po 2 min `status` | baza zainicjowana; 1 wpis crona; brak błędów; 0 plików prywatnych w `public_html` |
| 5 | Claude | `wdroz-prod.sh rozpoznanie` | świeży `stan_public_html` |
| 6 | **właściciel** | `wdroz-prod.sh strona <wydanie> <suma> <stan_public_html>` i słowo `PUBLIKUJ` | „wdrożone” |
| 7 | Claude | `wdroz-prod.sh porownaj <wydanie>`; `python wydanie/prod/kontrola-prod.py <wydanie> --php` | „ZGODNE” i 0 błędów |
| 8 | właściciel | jedna wiadomość z formularza PL i jedna EN | dociera do Gmaila; `dkim=pass`, `dmarc=pass`; „Odpowiedz” wskazuje nadawcę |
| 9 | właściciel | telefony (pkt 4) | lista odhaczona |
| 10 | Claude | po 24 h `status`; Search Console i Bing (właściciel: konta) | cron bez błędów, wiek wpisów ≤ 24 h + 90 s |

**Wycofanie:** strona – `wycofaj <prod-poprzednie-…>` (przy pierwszej publikacji nie ma do czego wracać: poprawka nowym wydaniem albo wyłączenie w panelu); formularz – `konfiguracja-wycofaj` (odpowiada 503, strona pokazuje telefon i e-mail); cron – `cron-wylacz`; aplikacja – `aplikacja-przywroc <aplikacja-poprzednia-…>`.

## 3. Domena, DNS i poczta

### 3.1 Dwie drogi

| Kryterium | **A – DNS w Hostido** (zmiana serwerów nazw w AfterMarket) | B – DNS zostaje w AfterMarket |
|---|---|---|
| Prostota | jedna zmiana (NS), rekordy zakłada panel | ręczne przepisanie A, MX, SPF, DKIM dla dwóch domen |
| Niezawodność | zmiana adresu lub klucza na serwerze działa sama | po migracji serwera trzeba poprawić rekordy ręcznie |
| Bezpieczeństwo | dostęp do panelu Hostido = dostęp do DNS | DNS oddzielony od konta hostingu (zaleta) |
| Zarządzanie | jedno miejsce | dwa miejsca |
| Poczta | DKIM i SPF z panelu; DMARC trzeba dopisać | klucz DKIM kopiowany ręcznie, łatwo o błąd |
| Utrzymanie | mniejsze | większe |

**Rekomendacja: A.** Przy jednym hostingu i poczcie u tego samego dostawcy mniej jest ręcznych rekordów, a to one najczęściej psują pocztę. Warunek: silne hasło i logowanie dwuskładnikowe do Panelu Klienta (o ile dostępne). Sprawdzić w AfterMarket, czy domena nie ma włączonego DNSSEC – jeśli tak, wyłączyć przed zmianą serwerów nazw.

### 3.2 Instrukcja drogi A (nie wykonywać przed decyzją)

Stan przed zmianą (odczyt publiczny 2026-12-13, obie domeny): NS `ns1/ns2.aftermarket.pl`; A `185.253.212.22` (domena i `www`); MX `10 blackhole.aftermarket.pl`; TXT `v=spf1 mx -all`; `_dmarc` `v=DMARC1; p=reject; adkim=s; aspf=s`. Wycofanie = przywrócenie serwerów nazw AfterMarket.

1. Panel Hostido: dodać `kasiadent.pl`; `drkasiadent.pl` jako alias (wskaźnik domeny) tej samej witryny; PHP 8.3.
2. Panel Hostido: odczytać **nazwy serwerów DNS** → *wartość z panelu*.
3. AfterMarket: dla obu domen zrobić zrzut obecnych rekordów, wyłączyć parkowanie, wpisać serwery nazw z kroku 2.
4. Poczekać na propagację (zwykle kilka godzin, do 48).
5. Panel Hostido: certyfikat Let's Encrypt dla `kasiadent.pl`, `www.kasiadent.pl`, `drkasiadent.pl`, `www.drkasiadent.pl`.
6. Panel Hostido → DNS: sprawdzić A, MX, SPF; włączyć **DKIM** dla `kasiadent.pl`; dodać `_dmarc` TXT `v=DMARC1; p=reject; adkim=s; aspf=s` (panel zwykle go nie zakłada).
7. Poczta (D-261): skrzynka techniczna nadawcy (propozycja `formularz@kasiadent.pl`, hasło zna tylko właściciel); `kontakt@kasiadent.pl` z przekierowaniem na adres Gmail gabinetu (bez kopii na serwerze dopiero, gdy doręczanie działa – D-261 pkt 4); w Gmailu filtr „nigdy nie oznaczaj jako spam” dla nadawcy technicznego.
8. Odczytać serwer i port SMTP → *wartość z panelu* (465 `ssl` albo 587 `tls`).
9. Przed formularzem: jedna wiadomość próbna ze skrzynki nadawcy na `kontakt@` – w Gmailu `dkim=pass` z `d=kasiadent.pl`.

`drkasiadent.pl`: tylko strona i przekierowanie na `www.kasiadent.pl`; poczty na tej domenie nie konfigurujemy, obecne rekordy SPF i DMARC (odrzucające) warto zachować.

## 4. Test na prawdziwych telefonach (właściciel)

Emulacja nie zastępuje tego testu. Przed publikacją na chronionym `/pre/` (hasło ma właściciel), po publikacji krótko na `https://www.kasiadent.pl/`. iPhone (Safari) **i** telefon z Androidem (Chrome), obie wersje językowe.

| Sprawdź | Jak | Dobrze, gdy |
|---|---|---|
| Czcionki | strona główna, usługi | nagłówki wyraźnie grubsze niż tekst, nic nie jest „wyblakłe” |
| Menu i język | otwórz menu, rozwiń Usługi, przełącz PL ↔ EN | wszystko się otwiera i zamyka, język się zmienia |
| Cennik | przyciski kategorii, przewijanie tabel | skaczą do właściwej kategorii, nic nie wystaje w bok |
| Mapa | Kontakt: przesuń mapę, „Wyznacz trasę”; wejdź na stronę jeszcze 2 razy i obróć telefon | mapa zawsze się pojawia na całą szerokość; pinezka we właściwym miejscu |
| Formularz i klawiatura | stuknij każde pole, wpisz dane **fikcyjne**, nie wysyłaj przed uruchomieniem poczty | klawiatura nie zasłania pola ani przycisku; dolny pasek nie przykrywa pól (D-182); e-mail i telefon mają właściwą klawiaturę |
| Zdjęcia | hero „Endodoncja mikroskopowa” i pozostałe | biały tytuł czytelny na zdjęciu (D-156) |

Zapisz model telefonu, wersję systemu i zrzut każdego problemu.

**Mapa w testach automatycznych:** w WebKit i Edge zdarzyło się jednorazowo, że ramka Google nie zdążyła się wczytać w oknie testu (w powtórzeniach poprawnie). Nie odtworzono błędu strony; wystarczy powyższe trzykrotne wejście na prawdziwym telefonie.

## 5. Paczki na zewnątrz (niczego nie wysłano)

1. **Hostido:** gotowa wiadomość z 9 pytaniami – `docs/HOSTIDO_ZAPYTANIE_KOPIE.md` (dopisać podpis, wysłać przez Panel Klienta). Do czego służą odpowiedzi: `docs/HOSTIDO_ODPOWIEDZI.md`.
2. **Prawnik:** `docs/PYTANIA_DO_PRAWNIKA.md` – obszary A–F z listą załączników.
3. **Można rozstrzygnąć już teraz:** pozycje 1–5 w pkt 6.
4. **Zależą od prawnika lub Hostido:** ostateczne polityki PL i EN, sposób zgody na mapę, dopuszczalność Gmaila, retencja w kopiach i logach, ewentualne wyłączenie katalogu z kopii.

## 6. Otwarte decyzje właściciela

| Nr | Decyzja | Rekomendacja | Skutek |
|---|---|---|---|
| 1 | Końcowa akceptacja tekstów EN (pakiet E-1, warunkowo zaakceptowany 2026-12-08; `docs/EN_PAKIET_AKCEPTACJI.md`) | zaakceptować | bez niej nie ma publikacji (D-296) |
| 2 | Czy 50 zł za znieczulenie dolicza się do 220 i 260 zł (usunięcie zęba mlecznego) | jedno zdanie odpowiedzi; jeśli „nie dolicza się” lub „dolicza się”, zaproponujemy objaśnienie do akceptacji | zmiana tekstu cennika = nowe wydanie |
| 3 | Zdjęcie „Diagnostyka RTG” (pkt 7) | wariant 1 | warunek publikacji (D-161, D-167) |
| 4 | DNS: droga A czy B | A | warunek etapu C |
| 5 | Blog: potwierdzenie weryfikacji medycznej (PL i EN) i data publikacji; FAQ (D-195) | potwierdzić; datą artykułów – dzień publikacji; FAQ odłożyć po publikacji | daty i dane `BlogPosting` (D-074, D-192) trzeba dodać do wydania – zmieni się suma manifestu |
| 6 | Prawa do fotografii: licencja autora i zgody (D-255, D-289; w rejestrze jest tylko oświadczenie właściciela) | zebrać dokumenty przed publikacją, poza repozytorium | ryzyko prawne przy braku |
| 7 | Rozstrzygnięcia po odpowiedzi prawnika i Hostido (polityki, mapa, Gmail, retencja) | po odpowiedziach | możliwe nowe wydanie |
| 8 | Zgody na zakresy `odczyt`, `serwer`, `wiadomosci` (konfiguracja serwera, DNS, poczty) | najpierw `odczyt` i `serwer` | można przygotować serwer bez publikacji |
| 9 | Zgoda na publiczną publikację PL + EN (`publikacja`) | dopiero po 1–7 | strona staje się publiczna |

## 7. Zdjęcie „Diagnostyka RTG” – potrzebny materiał

Obecne `rtg-hero.png` (monitor ze zdjęciem rentgenowskim) ma potwierdzoną tylko kompozycję; poprawność anatomiczna nie jest potwierdzona (D-161). Zatwierdzonego zamiennika w projekcie nie ma. Jest użyte w czterech miejscach: hero podstrony i kafelek na „Usługi” w PL i EN.

- **Wariant 1 (rekomendowany):** lekarz przekazuje **zanonimizowane** prawdziwe zdjęcie zębowe (punktowe RTG, najlepiej trzonowce dolne, JPEG/PNG, bez imienia, nazwiska, daty, numerów i opisów na obrazie) z pisemną zgodą na użycie. To materiał pochodzący od pacjenta: przed użyciem trzeba sprawdzić podstawę prawną (`CLAUDE.md` pkt 6), a oryginał zostaje poza repozytorium. Wstawimy je w ekran na obecnej fotografii – kompozycja, kadr i gradient zostają.
- **Wariant 2:** nowa fotografia. Poziomo, co najmniej 3120 × 1328 px (proporcje ok. 2,35 : 1); temat przy prawej krawędzi (kadr ustawiony na 100%), lewa połowa ciemna i spokojna (leży na niej tytuł); bez osób i danych na ekranach; prawa do publikacji na stronie.

W obu wariantach: ocena anatomii przez lekarza dentystę, kopie WebP 640–2400 px, kontrola kadru i kontrastu, Twoja akceptacja przed zmianą na stronie.
