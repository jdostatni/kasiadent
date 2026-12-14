# Polityka prywatności PL i EN – propozycja korekty (2026-12-12, aktualizacja 2026-12-14)

**Status: wersja robocza do weryfikacji prawnej** (decyzje właściciela z 2026-12-12 – pkt 2). Nie jest to zgoda na publikację. Zatwierdzone teksty (`content/polityka-prywatnosci_pl.md`, `content/polityka-prywatnosci_en.md`, D-222) nie zostały zmienione. Dokument nie jest opinią prawną.

## 1. Najważniejsze wnioski

- Obecna polityka jest niezgodna z modelem poczty D-261: nie mówi, że **każda** wiadomość z formularza trafia do Gmaila (sekcje 4, 6 i 7).
- Pomija też identyfikatory tworzone z adresu IP, konkretne okresy przechowywania i kopie zapasowe (sekcje 2, 5 i 9). O cookies mówi „może wykorzystywać”, choć strona ich nie używa.
- Proponuję 11 poprawek (Z1–Z11) w sekcjach 2–7 i 9; Z10 to mapa Google (pkt 9), Z11 – dzienniki bezpieczeństwa Hostido. Układ 11 sekcji oraz sekcje 1, 8, 10 i 11 pozostają bez zmian.
- **Aktualizacja 2026-12-14 (D-307–D-309):** potwierdzony dostawca i umowa powierzenia, pakiet NVME 2 (kopie do 14 dni), okresy logów z publicznej dokumentacji Hostido, ostrożny opis dzienników bezpieczeństwa. **Nie rozstrzyga to** bezpłatnego Gmaila, automatycznego ładowania mapy, rozbieżności w § 2 ust. 3 umowy ani podstaw przetwarzania danych o zdrowiu.
- Tekst opisuje model **docelowy**. Poczta nie jest jeszcze skonfigurowana, więc polityki nie można opublikować przed jej uruchomieniem i sprawdzeniem.
- **Najważniejsza blokada to bezpłatny Gmail.** Nie znalazłem warunków powierzenia danych (art. 28 RODO), które obejmowałyby bezpłatne konto Gmail. Dodatek Google o przetwarzaniu danych dotyczy klientów usług firmowych, np. Google Workspace. Zgodnie z D-261 pkt 7 bez pozytywnej oceny prawnej formularz nie może ruszyć dla pacjentów. Sama poprawka polityki tego nie rozwiązuje.

### Oznaczenia w tekstach

Znaczniki w nawiasach wskazują fragmenty, których nie wolno opublikować bez potwierdzenia. Przed publikacją się je usuwa.

| Znacznik | Co trzeba potwierdzić | Kto |
|---|---|---|
| [H1] | lokalizacja serwerów w Polsce: publiczna informacja Hostido (serwerownia w Gdańsku), nie wynika z umowy; warunek D-222 pkt 3 | właściciel |
| [P1] | dopuszczalność bezpłatnego Gmaila i rola Google | prawnik |
| [P2] | podstawa przekazywania danych do Google poza EOG | prawnik |
| [P3] | podstawa prawna i okresy: limity 24 h, dziennik 30 dni, korespondencja 180 dni z przeglądem | prawnik |
| [P4] | mapa Google ładowana bez zgody; teksty z tym znacznikiem zostają tylko po pozytywnej ocenie | prawnik |
| [T1] | brak cookies na docelowej domenie | kontrola techniczna przed publikacją |
| [T2] | przekierowanie do Gmaila działa zgodnie z opisem | kontrola techniczna po konfiguracji poczty |

## 2. Decyzje właściciela (2026-12-12, D-302)

| Nr | Decyzja | Status |
|---|---|---|
| PP-1 | Teksty Z1–Z9 w PL i EN mogą zostać przygotowane do weryfikacji prawnej jako wersje robocze. Nie jest to zgoda na publikację ani na zmianę plików w `content/`. | **Zaakceptowana** |
| PP-2 | Preferowane są standardowe kopie zapasowe Hostido, bez wyłączania bazy limitów i bez dodatkowej rotacji klucza HMAC. | **Zaakceptowana warunkowo – warunek OTWARTY** |
| PP-3 | Rozszerzenie zapytania do Hostido o pięć pytań. Wiadomość jest gotowa w `docs/HOSTIDO_ZAPYTANIE_KOPIE.md`, niewysłana. | **Zaakceptowana** |

> **2026-12-14:** D-308 zastępuje warunek PP-2 i zapytanie z PP-3: zostają standardowe kopie, do Hostido niczego nie wysyłamy. Otwarta pozostaje ocena prawna.

**Warunek PP-2 (zapis z 2026-12-12, historyczny):**

- [ ] rzeczywisty okres przechowywania kopii w pakiecie gabinetu (pytanie 3);
- [ ] zakres danych w kopiach, w tym logi i skrzynki (pytania 3, 5 i 8);
- [ ] miejsce i zabezpieczenia kopii (pytanie 3);
- [ ] ocena prawna (pkt 5).

Po weryfikacji prawnej potrzebna będzie osobna decyzja: zatwierdzenie ostatecznego brzmienia PL i EN, zastępującego treść z D-222.

## 3. Proponowane zmiany

### Z1 – sekcja 2: Identyfikator utworzony z adresu IP

**Uzasadnienie:** Backend zapisuje przy próbie wysłania formularza identyfikator HMAC i czas (`backend/src/AdresIp.php`, `Limity.php`). D-263 uznaje te dane za spseudonimizowane, a nie anonimowe, więc polityka powinna je wymieniać.

**PL – obecnie:**

> - dane techniczne związane z korzystaniem ze strony internetowej, w tym adres IP, informacje o przeglądarce i urządzeniu.

**PL – propozycja:**

> - dane techniczne związane z korzystaniem ze strony internetowej, w tym adres IP, informacje o przeglądarce i urządzeniu;
> - spseudonimizowany identyfikator utworzony na podstawie adresu IP oraz czas próby wysłania formularza (sekcja 9).

**EN – obecnie:**

> - technical data related to the use of the website, including IP address, browser and device information.

**EN – propozycja:**

> - technical data related to the use of the website, including IP address, browser and device information;
> - a pseudonymised identifier derived from the IP address and the time of the attempt to send the form (section 9).

### Z2 – sekcja 3: Cel: ochrona formularza

**Uzasadnienie:** Wskazuje konkretny interes administratora, który uzasadnia limity wysyłek. Podstawa prawna pozostaje ta sama co w zatwierdzonym tekście.

**PL – obecnie:**

> - zapewnienia prawidłowego działania i bezpieczeństwa strony internetowej (art. 6 ust. 1 lit. f RODO);

**PL – propozycja:**

> - zapewnienia prawidłowego działania i bezpieczeństwa strony internetowej, w tym ochrony formularza kontaktowego przed spamem i nadużyciami (art. 6 ust. 1 lit. f RODO); [P3]

**EN – obecnie:**

> - ensure the proper functioning and security of the website (Article 6(1)(f) GDPR);

**EN – propozycja:**

> - ensure the proper functioning and security of the website, including protection of the contact form against spam and abuse (Article 6(1)(f) GDPR); [P3]

### Z3 – sekcja 4: Rzeczywista droga wiadomości

**Uzasadnienie:** Obecny tekst kończy opis na skrzynce u hostingu, a według D-261 każda wiadomość trafia do Gmaila. Zdanie o braku kopii w bazie jest prawdziwe (baza SQLite zawiera tylko limity) i zostaje. Tekst celowo nie rozstrzyga, czy kopia zostaje na Hostido, bo tego jeszcze nie wiadomo (pkt 4.3).

**PL – obecnie:**

> Wiadomości przesłane za pomocą formularza dostarczane są do skrzynki pocztowej gabinetu utrzymywanej przez dostawcę usług hostingowych. Strona internetowa nie przechowuje dodatkowych kopii wiadomości w bazie danych.

**PL – propozycja:**

> Wiadomości przesłane za pomocą formularza wysyłane są przez serwer pocztowy dostawcy usług hostingowych (Hostido) na adres gabinetu w domenie kasiadent.pl, a następnie automatycznie przekierowywane do skrzynki gabinetu w usłudze Gmail (drkasiadent@gmail.com). Administrator odczytuje wiadomości i odpowiada na nie w usłudze Gmail. [T2] Strona internetowa nie przechowuje dodatkowych kopii wiadomości w bazie danych. Dane z formularza mogą natomiast zostać zarejestrowane w dziennikach bezpieczeństwa dostawcy usług hostingowych (sekcja 9).

**EN – obecnie:**

> Messages sent using the form are delivered to the practice's mailbox maintained by the hosting service provider. The website does not store additional copies of messages in a database.

**EN – propozycja:**

> Messages sent using the form are sent by the mail server of the hosting service provider (Hostido) to the practice's address in the kasiadent.pl domain and are then automatically forwarded to the practice's Gmail mailbox (drkasiadent@gmail.com). The controller reads and answers messages in Gmail. [T2] The website does not store additional copies of messages in a database. Data from the form may, however, be recorded in the hosting service provider's security logs (section 9).

### Z4 – sekcja 5: Korespondencja: 180 dni i miesięczny przegląd

**Uzasadnienie:** D-262 przewiduje ręczny przegląd raz w miesiącu, bez automatycznego kasowania. Wiadomość może więc istnieć dłużej niż 180 dni, a obecny tekst obiecuje termin, którego procedura nie dotrzyma co do dnia.

**PL – obecnie:**

> Dane osobowe zawarte w zwykłej korespondencji organizacyjnej przechowywane są przez 180 dni od zakończenia korespondencji.

**PL – propozycja:**

> Dane osobowe zawarte w zwykłej korespondencji organizacyjnej przechowywane są przez 180 dni od zakończenia korespondencji. Wiadomości usuwane są podczas comiesięcznego przeglądu, dlatego usunięcie może nastąpić do miesiąca po upływie tego okresu. [P3]

**EN – obecnie:**

> Personal data contained in routine organisational correspondence are kept for 180 days from the end of the correspondence.

**EN – propozycja:**

> Personal data contained in routine organisational correspondence are kept for 180 days from the end of the correspondence. Messages are deleted during a monthly review, so deletion may take place up to one month after the end of this period. [P3]

### Z5 – sekcja 5: Konkretne okresy danych technicznych i kopie zapasowe

**Uzasadnienie:** „Okres niezbędny” nie mówi, jak długo. Dla danych formularza znamy okresy z kodu i z D-278/D-280, a dla logów i kopii – z publicznej bazy wiedzy Hostido. „Co do zasady” przy 24 godzinach jest potrzebne, bo D-278 pkt 6 wprost nie gwarantuje usunięcia przy długiej awarii crona. Pakiet gabinetu to NVME 2: kopie do 14 dni wstecz (publiczna baza wiedzy Hostido, odczyt 2026-12-14).

**PL – obecnie:**

> Dane techniczne związane z działaniem strony przechowywane są przez okres niezbędny do zapewnienia jej prawidłowego funkcjonowania i bezpieczeństwa.

**PL – propozycja:**

> Dane techniczne związane z działaniem strony przechowywane są przez następujące okresy:
>
> - spseudonimizowane identyfikatory służące do ograniczania liczby wysyłek formularza – przez 24 godziny, po czym są automatycznie usuwane, co do zasady w ciągu kilku minut; [P3]
> - dziennik zdarzeń technicznych formularza, który nie zawiera adresów IP, danych kontaktowych ani treści wiadomości – przez 30 dni, z dokładnością do jednej doby; [P3]
> - logi prowadzone przez dostawcę usług hostingowych – według jego informacji: logi strony internetowej do 14 dni, logi zapory zabezpieczającej (mogą zawierać dane z formularza, sekcja 9) do 4 tygodni, logi serwera poczty do 6 miesięcy.
>
> Dane zapisane na serwerze hostingowym, w tym logi, mogą ponadto – także po upływie powyższych okresów – pozostawać w standardowych kopiach zapasowych dostawcy usług hostingowych. Według jego informacji kopie są dostępne do 14 dni wstecz.
>
> Po usunięciu wiadomości z poczty Gmail jej kopie mogą przez ograniczony czas pozostawać w systemach Google. Według informacji Google usuwanie trwa zwykle około dwóch miesięcy, a w zaszyfrowanych kopiach zapasowych dane mogą pozostawać do sześciu miesięcy.

**EN – obecnie:**

> Technical data related to the operation of the website are kept for as long as necessary to ensure its proper functioning and security.

**EN – propozycja:**

> Technical data related to the operation of the website are kept for the following periods:
>
> - pseudonymised identifiers used to limit the number of form submissions – for 24 hours, after which they are deleted automatically, as a rule within a few minutes; [P3]
> - the form's technical event log, which does not contain IP addresses, contact details or message content – for 30 days, to within one day; [P3]
> - logs kept by the hosting service provider – according to the provider: website logs for up to 14 days, security firewall logs (which may contain form data, section 9) for up to 4 weeks, mail server logs for up to 6 months.
>
> Data stored on the hosting server, including logs, may also remain – even after the above periods have ended – in the hosting service provider's standard backups. According to the provider, backups go back up to 14 days.
>
> After a message is deleted from Gmail, copies may remain in Google's systems for a limited time. According to Google, deletion usually takes around two months, and data may remain in encrypted backups for up to six months.

### Z6 – sekcja 6: Odbiorcy: pełna nazwa Hostido i rola Gmaila

**Uzasadnienie:** Obecny tekst ogranicza udział Google do bezpośredniego kontaktu na adres Gmail, co po przekierowaniu jest nieprawdą. Tekst nie określa roli Google (podmiot przetwarzający czy odrębny administrator), bo to wymaga oceny prawnej.

**PL – obecnie:**

> - dostawcy usług hostingowych i poczty elektronicznej – Hostido;
> - dostawcy usługi poczty elektronicznej Gmail – Google, w przypadku kontaktu za pośrednictwem adresu Gmail gabinetu;

**PL – propozycja:**

> - dostawcy usług hostingowych i poczty elektronicznej – Hostido.pl Gałązka Spółka jawna z siedzibą w Gdańsku (Hostido);
> - dostawcy usługi poczty elektronicznej Gmail – Google Ireland Limited, w zakresie wiadomości z formularza przekierowywanych do Gmaila, wiadomości wysłanych bezpośrednio na adres Gmail gabinetu oraz odpowiedzi na nie; [P1]

**EN – obecnie:**

> - the hosting and email service provider – Hostido;
> - the Gmail email service provider – Google, when contact is made via the practice's Gmail address;

**EN – propozycja:**

> - the hosting and email service provider – Hostido.pl Gałązka Spółka jawna, based in Gdańsk, Poland (Hostido);
> - the Gmail email service provider – Google Ireland Limited, with regard to form messages forwarded to Gmail, messages sent directly to the practice's Gmail address and replies to them; [P1]

### Z7 – sekcja 7: Miejsce serwerów i przekazywanie danych przez Gmail

**Uzasadnienie:** Przekazywanie poza EOG dotyczy każdej wiadomości z formularza, a nie tylko wyjątków. Art. 13 ust. 1 lit. f RODO wymaga wskazania konkretnych zabezpieczeń i miejsca, w którym można się z nimi zapoznać. Tekst powołuje się na deklarację Google, bo nie jest to ustalenie gabinetu.

**PL – obecnie:**

> Serwery wykorzystywane do hostingu strony internetowej znajdują się w Polsce.
>
> Korzystanie z usług zewnętrznych dostawców, w szczególności poczty elektronicznej Gmail, może wiązać się z przetwarzaniem danych poza Europejskim Obszarem Gospodarczym.
>
> W takich przypadkach przekazywanie danych odbywa się z zastosowaniem odpowiednich podstaw i zabezpieczeń przewidzianych w RODO.

**PL – propozycja:**

> Serwery wykorzystywane do hostingu strony internetowej znajdują się w Polsce. [H1]
>
> Wiadomości z formularza i pozostała korespondencja e-mail przechowywane są w usłudze Gmail. Google może przetwarzać dane na serwerach znajdujących się poza Europejskim Obszarem Gospodarczym, w tym w Stanach Zjednoczonych.
>
> Według informacji Google przekazywanie danych odbywa się na podstawie decyzji Komisji Europejskiej stwierdzających odpowiedni stopień ochrony, w tym decyzji dotyczącej Ram ochrony danych UE–USA (Data Privacy Framework), a w pozostałych przypadkach na podstawie standardowych klauzul umownych. [P2] Szczegóły opisuje strona policies.google.com/privacy/frameworks.

**EN – obecnie:**

> The servers used to host the website are located in Poland.
>
> The use of external service providers, in particular Gmail email, may involve processing data outside the European Economic Area.
>
> In such cases, data are transferred on the basis of appropriate grounds and safeguards provided for in the GDPR.

**EN – propozycja:**

> The servers used to host the website are located in Poland. [H1]
>
> Form messages and other email correspondence are stored in Gmail. Google may process data on servers located outside the European Economic Area, including in the United States.
>
> According to Google, data are transferred on the basis of European Commission adequacy decisions, including the decision on the EU-U.S. Data Privacy Framework, and in other cases on the basis of standard contractual clauses. [P2] Details are available at policies.google.com/privacy/frameworks.

### Z8 – sekcja 9: Cookies: stan faktyczny zamiast „może wykorzystywać”

**Uzasadnienie:** Strona nie ma własnych cookies, localStorage ani sessionStorage; z zewnętrznego serwera ładuje się automatycznie tylko mapa Google na stronie Kontakt (D-304), dlatego zdania poniżej dotyczą własnych plików i narzędzi strony. Zdanie, że ograniczenie cookies może wpłynąć na działanie strony, jest więc nieprawdziwe. Tekst wspiera publikację bez bannera (D-217 pkt 1) i art. 399 Prawa komunikacji elektronicznej.

**PL – obecnie:**

> Strona internetowa może wykorzystywać pliki cookies oraz podobne technologie niezbędne do jej prawidłowego działania i zapewnienia bezpieczeństwa.
>
> Pliki cookies to niewielkie informacje zapisywane na urządzeniu użytkownika podczas korzystania ze strony internetowej.
>
> Strona nie wykorzystuje plików cookies do celów reklamowych ani analitycznych.
>
> Użytkownik może zarządzać plikami cookies za pomocą ustawień swojej przeglądarki internetowej. Ograniczenie stosowania niektórych plików cookies może wpłynąć na działanie strony.

**PL – propozycja:**

> Strona internetowa nie zapisuje własnych plików cookies na urządzeniu użytkownika ani nie korzysta z podobnych technologii, takich jak pamięć lokalna przeglądarki; mapę Google na stronie „Kontakt” opisano niżej. [T1]
>
> Pliki cookies to niewielkie informacje zapisywane na urządzeniu użytkownika podczas korzystania ze strony internetowej.
>
> Strona nie korzysta z własnych narzędzi reklamowych ani analitycznych.
>
> Użytkownik może zarządzać plikami cookies za pomocą ustawień swojej przeglądarki internetowej. Jeżeli strona zacznie korzystać z plików cookies lub podobnych technologii, polityka prywatności zostanie wcześniej zaktualizowana, a gdy będzie to wymagane, użytkownik zostanie poproszony o zgodę.

**EN – obecnie:**

> The website may use cookies and similar technologies necessary for its proper functioning and security.
>
> Cookies are small pieces of information stored on the user's device while using the website.
>
> The website does not use cookies for advertising or analytics.
>
> Users can manage cookies through their browser settings. Restricting the use of certain cookies may affect how the website works.

**EN – propozycja:**

> The website itself does not store cookies on the user's device and does not use similar technologies such as the browser's local storage; the Google map on the “Contact” page is described below. [T1]
>
> Cookies are small pieces of information stored on the user's device while using the website.
>
> The website does not use advertising or analytics tools of its own.
>
> Users can manage cookies through their browser settings. If the website starts using cookies or similar technologies, this privacy policy will be updated beforehand and, where required, users will be asked for their consent.

### Z9 – sekcja 9: Limity wysyłek i dziennik zdarzeń

**Uzasadnienie:** Opisuje dokładnie to, co robi kod (`Magazyn.php`, `Dziennik.php`). Obecny tekst mówi tylko o logach serwera.

**PL – obecnie:**

> Dane te wykorzystywane są w celu zapewnienia bezpieczeństwa, diagnostyki błędów oraz prawidłowego funkcjonowania strony.

**PL – propozycja:**

> Dane te wykorzystywane są w celu zapewnienia bezpieczeństwa, diagnostyki błędów oraz prawidłowego funkcjonowania strony.
>
> Przy próbie wysłania formularza serwer tworzy na podstawie adresu IP, za pomocą tajnego klucza, identyfikator (HMAC). W bazie limitów zapisywane są wyłącznie ten identyfikator, rodzaj zdarzenia i jego czas – bez adresu IP i treści wiadomości. Pozwala to ograniczyć liczbę wiadomości wysyłanych z jednego połączenia i chronić formularz przed spamem. Identyfikator jest spseudonimizowany, a nie anonimowy, dlatego podlega ochronie jak dane osobowe.
>
> Strona prowadzi także dziennik zdarzeń technicznych formularza. Zapisywane są w nim wyłącznie czas i rodzaj zdarzenia, na przykład wysłanie wiadomości lub błąd.

**EN – obecnie:**

> These data are used to ensure security, diagnose errors and keep the website functioning properly.

**EN – propozycja:**

> These data are used to ensure security, diagnose errors and keep the website functioning properly.
>
> When an attempt is made to send the form, the server uses a secret key to create an identifier (HMAC) from the IP address. Only this identifier, the type of event and its time are stored in the limits database – without the IP address or message content. This makes it possible to limit the number of messages sent from one connection and to protect the form against spam. The identifier is pseudonymised, not anonymous, and is therefore protected as personal data.
>
> The website also keeps a technical event log for the form. It records only the time and type of event, for example a message being sent or an error.

### Z11 – sekcja 9: Dzienniki bezpieczeństwa dostawcy hostingu (D-309)

**Uzasadnienie:** Zapora ModSecurity zostaje włączona, a zakresu jej logów nie ustalamy z Hostido. Tekst obejmuje możliwe sytuacje i nie twierdzi, że treść wiadomości na pewno jest zapisywana. Odesłania do tego akapitu są w sekcjach 4 i 5 (Z3, Z5).

Polityka rozróżnia: bazę limitów formularza i dziennik techniczny formularza (prowadzone przez stronę, bez treści wiadomości), logi serwera i zapory Hostido, pocztę (Hostido i Gmail) oraz standardowe kopie zapasowe.

**PL – nowy akapit:**

> Dostawca usług hostingowych stosuje mechanizmy zabezpieczające stronę internetową przed nieautoryzowanym dostępem, atakami i nadużyciami. W ramach tych mechanizmów w dziennikach bezpieczeństwa mogą być rejestrowane dane techniczne oraz dane przesyłane w żądaniach do serwera, w tym fragmenty lub całość danych wprowadzonych do formularza kontaktowego. Dane te mogą być przetwarzane w celu zapewnienia bezpieczeństwa infrastruktury informatycznej, wykrywania zagrożeń oraz diagnostyki zdarzeń związanych z bezpieczeństwem.

**EN – nowy akapit:**

> The hosting service provider uses mechanisms that protect the website against unauthorised access, attacks and misuse. As part of these mechanisms, security logs may record technical data and data sent in requests to the server, including parts or all of the data entered into the contact form. These data may be processed in order to ensure the security of the IT infrastructure, detect threats and diagnose security-related events.

## 4. Na czym opierają się teksty

### 4.1. Potwierdzone w kodzie i wydaniu

| Ustalenie | Źródło |
|---|---|
| Formularz wysyła imię, e-mail, telefon i wiadomość, a w wersji EN także oznaczenie języka. Nie ma załączników. | `backend/klient/kontakt-wysylka.js`, `backend/src/Wiadomosc.php` |
| Treść wiadomości nie jest zapisywana w bazie ani w dzienniku. | `backend/src/Magazyn.php`, `Dziennik.php` |
| Baza limitów zawiera rodzaj zdarzenia, identyfikator HMAC (adres IPv6 skrócony do /64) i czas. Globalny licznik nie ma identyfikatora. | `backend/src/Magazyn.php`, `AdresIp.php`, `Limity.php` |
| Wpisy limitów są usuwane po 24 h przez cron co minutę i przy każdym żądaniu. Projektowo do 24 h + 90 s, bez gwarancji przy długiej awarii crona. | `backend/src/Magazyn.php`, D-278 |
| Dziennik zdarzeń zawiera tylko czas i kod zdarzenia. Pliki są dzienne i usuwane po 30 dniach. | `backend/src/Dziennik.php`, D-280 |
| Własny kod strony nie używa cookies, localStorage ani sessionStorage. Ramkę z zewnętrznego serwera ma tylko strona Kontakt (mapa Google, D-304). | przeszukanie wydania; `docs/MAPA_GOOGLE.md` |

**Uwaga do dziennika:** plik jest usuwany, gdy cała jego doba wyjdzie z okna 30 dni, więc najstarszy wpis może mieć prawie 31 dni. Komentarz w `Dziennik.php` podaje „najwyżej `dni` dni”, co jest nieścisłe. Sformułowanie „z dokładnością do jednej doby” w Z5 jest zgodne z działaniem. Kodu nie zmieniałem.

### 4.2. Publiczne deklaracje dostawców (poza nazwą dostawcy niepotwierdzone indywidualnie; do Hostido nie piszemy – D-308)

| Deklaracja | Źródło |
|---|---|
| Dostawcą jest Hostido.pl Gałązka Spółka jawna z siedzibą w Gdańsku – potwierdzone umową powierzenia nr 407/2026 (D-307). | umowa; polityka prywatności Hostido |
| Serwery są w centrum danych IQ w Gdańsku. O miejscu kopii zapasowych strona nie mówi. | hostido.pl/serwerownia |
| Logi zawierają adresy IP. Okresy: WWW 14 dni, zapora ModSecurity 4 tygodnie, SMTP 6 miesięcy, IMAP/POP3 90 dni. Logi WWW mogą dłużej pozostawać w kopiach zapasowych. | baza wiedzy, wpis 229 |
| Kopie plików co 24 h oraz kopie tygodniowe. Okres: NVME 2 – 14 dni, NVME 3 – 28, NVME 4 – 42, NVME 5 i 6 – 56. Konto gabinetu: NVME 2 (D-307). | baza wiedzy, wpis 25 |
| Skrzynki e-mail są objęte codziennymi kopiami. Okresu dla skrzynek nie podano. | baza wiedzy, wpis 157 |
| Umowę powierzenia klient tworzy sam: Panel Klienta → RODO → „Utwórz nową umowę”. Wykonane: nr 407/2026. | baza wiedzy, wpis 230 |
| Adres w domenie można przekierować do Gmaila. Jeśli istnieje też skrzynka o tym adresie, trzeba osobno sprawdzić dostarczanie do niej. | baza wiedzy, wpis 180 |
| W EOG usługi Google świadczy Google Ireland Limited. | Warunki korzystania z usług Google |
| Dane mogą być przetwarzane poza krajem użytkownika. Google LLC deklaruje udział w Data Privacy Framework i stosowanie standardowych klauzul umownych. | policies.google.com/privacy/frameworks |
| Usuwanie danych trwa zwykle około 2 miesięcy, w kopiach zapasowych do 6 miesięcy. | policies.google.com/technologies/retention |

### 4.3. Nieustalone

- Czy po przekierowaniu na Hostido zostaje kopia wiadomości. Jeśli `kontakt@kasiadent.pl` będzie samym przekierowaniem, bez skrzynki, kopia w skrzynce nie powinna powstać. Formularz potrzebuje jednak konta SMTP do wysyłania. Najprościej użyć do tego **osobnego adresu technicznego**. Do rozstrzygnięcia w planie konfiguracji poczty (D-261 pkt 5), razem z próbą doręczenia.
- Jeśli kopia miałaby zostawać, w sekcji 4 trzeba dopisać: „Kopia wiadomości pozostaje w skrzynce u dostawcy usług hostingowych do czasu usunięcia jej przez administratora.” EN: “A copy of the message remains in the mailbox at the hosting service provider until the controller deletes it.”
- Miejsce kopii zapasowych, okres kopii skrzynek i rzeczywisty zakres logów zapory – Hostido nie pytamy (D-308, D-309); tekst obejmuje możliwe sytuacje.
- Adres gabinetu w CEIDG (warunek publikacji z D-222).

## 5. Pytania do prawnika

> Przed publikacją zadajemy trzy pytania z początku `docs/PYTANIA_DO_PRAWNIKA.md`; poniższa lista to materiał pomocniczy. Umowa z Hostido w § 2 ust. 3 odwołuje się do art. 9 ust. 2 lit. b RODO (D-307).

1. **Bezpłatny Gmail:** czy gabinet może odbierać i przechowywać w nim wiadomości pacjentów bez umowy powierzenia? Jaką rolę ma Google? Jeśli nie może – jaki wariant jest dopuszczalny (np. Google Workspace z umową albo poczta wyłącznie na Hostido)?
2. **Przekazywanie poza EOG:** czy powołanie się na decyzję o Data Privacy Framework i klauzule umowne jest właściwe dla bezpłatnego konta? Od wyroku Sądu UE podtrzymującego tę decyzję wniesiono odwołanie (C-703/25 P). Nie znalazłem rozstrzygnięcia, więc aktualny stan trzeba sprawdzić.
3. **Dane o zdrowiu:** co zrobić, gdy pacjent poda je mimo ostrzeżenia? Sekcja 3 wymienia tylko podstawy z art. 6 RODO, bez art. 9.
4. **Podstawy prawne:** czy art. 6 ust. 1 lit. b i f RODO są właściwe dla formularza bez pola zgody (D-212, D-260)?
5. **Okresy:** czy 180 dni z miesięcznym przeglądem, 24 h dla limitów i 30 dni dla dziennika są uzasadnione? Czy dziennik bez adresów IP jest danymi osobowymi, skoro przez 14 dni można go zestawić z logami serwera?
6. **Prawo sprzeciwu:** czy wymaga wyraźniejszego wyróżnienia (art. 21 ust. 4 RODO)? Obecnie jest jednym z punktów listy w sekcji 8.
7. **Klauzula przy formularzu (D-213 pkt 6):** czy wystarcza z odnośnikiem do polityki, bez nazwy administratora?
8. **Wersja EN:** weryfikacja tłumaczenia razem z wersją PL (D-300 D2).
9. **Tożsamość administratora:** właściciel chce czasowo ograniczyć podawanie nazwiska lekarki na stronie (D-303, `docs/WYKLUCZENIE_NAZWISKA.md`, PR #58). Gdzie i w jakiej formie musi ono pozostać, w szczególności ze względu na art. 13 ust. 1 lit. a RODO? Do czasu odpowiedzi sekcja 1 polityki pozostaje bez zmian.

## 6. Pytania do Hostido (archiwalne)

Nie wysyłamy ich (D-308). Treść zostaje w `docs/HOSTIDO_ZAPYTANIE_KOPIE.md` jako historia. To, że nie wiemy, czy zapora zapisuje pola formularza, obejmuje ostrożny opis z Z11 (D-309).

## 7. Kolejność do publikacji

1. Decyzje PP-1–PP-3 – podjęte; PP-2 i PP-3 zmienione przez D-308.
2. Umowa powierzenia – zawarta (D-307).
3. Akceptacja projektu PL i EN przez właściciela oraz wąska weryfikacja prawna.
4. Konfiguracja poczty i test doręczenia – po osobnej zgodzie (D-261 pkt 5). Potwierdzenie [T2].
5. Kontrola cookies na docelowej domenie. Potwierdzenie [T1].
6. Ostateczne brzmienie bez znaczników, decyzja właściciela, dopiero potem zmiana `content/` i nowe wydanie.

Późniejsze zmiany – GA4 (D-209) i IQdental (D-211) – wymagają kolejnej aktualizacji polityki. Mapa Google (D-304): propozycja w pkt 9.

## 8. Źródła zewnętrzne (odczyt 2026-12-12; Hostido – logi, kopie, serwerownia ponownie 2026-12-14)

- Hostido: [logi](https://hostido.pl/baza-wiedzy/wpis/229/jak-dlugo-przechowywane-sa-logi-i-czy-zawieraja-adresy-ip), [kopie zapasowe](https://hostido.pl/baza-wiedzy/wpis/25/jak-czesto-sa-wykonywane-kopie-bezpieczenstwa), [kopie skrzynek](https://hostido.pl/baza-wiedzy/wpis/157/jak-przywrocic-kopie-zapasowa-skrzynki-e-mail), [umowa powierzenia](https://hostido.pl/baza-wiedzy/wpis/230/jak-wygenerowac-umowe-powierzenia-przetwarzania-danych-osobowych), [przekierowanie do Gmaila](https://hostido.pl/baza-wiedzy/wpis/180/jak-dodac-konto-e-mail-we-wlasnej-domenie-do-interfejsu-poczty-gmail), [serwerownia](https://hostido.pl/serwerownia), [polityka prywatności](https://hostido.pl/regulaminy/Polityka-prywatnosci-na-strone.pdf)
- Google: [warunki korzystania](https://policies.google.com/terms?hl=en-GB&gl=PL), [przekazywanie danych](https://policies.google.com/privacy/frameworks?hl=en-GB), [usuwanie danych](https://policies.google.com/technologies/retention?hl=en-GB), [dodatek o przetwarzaniu danych dla usług firmowych](https://cloud.google.com/terms/data-processing-addendum)
- Prawo: [art. 399 Prawa komunikacji elektronicznej](https://arslege.pl/prawo-komunikacji-elektronicznej/k2200/a152402/), [odwołanie C-703/25 P](https://eur-lex.europa.eu/eli/C/2025/6610/oj)

## Załącznik A. Pełny tekst PL z poprawkami

Metadane (`metaTitle`, `metaDescription`) bez zmian. Sekcja 1 z danymi administratora pozostaje bez zmian.

### Polityka prywatności

#### 1. Administrator danych osobowych

Administratorem danych osobowych jest Katarzyna Dostatnia, prowadząca Indywidualną Praktykę Dentystyczną, NIP: 9581562430, REGON: 220829426.

Dane kontaktowe administratora:

**dr KASIA DENT**

ul. Osadnicza 3/B33

84-240 Reda

Telefon: 505 518 718

E-mail: drkasiadent@gmail.com

Niniejsza polityka prywatności dotyczy korzystania ze strony internetowej www.kasiadent.pl oraz kontaktu z gabinetem za jej pośrednictwem.

#### 2. Zakres przetwarzanych danych

W związku z korzystaniem ze strony internetowej oraz kontaktem z gabinetem mogą być przetwarzane następujące dane:

- imię;
- adres e-mail;
- numer telefonu;
- treść wiadomości;
- dane techniczne związane z korzystaniem ze strony internetowej, w tym adres IP, informacje o przeglądarce i urządzeniu;
- spseudonimizowany identyfikator utworzony na podstawie adresu IP oraz czas próby wysłania formularza (sekcja 9).

Zakres przetwarzanych danych zależy od sposobu korzystania ze strony oraz wybranej formy kontaktu.

#### 3. Cele i podstawy prawne przetwarzania danych

Dane osobowe przetwarzane są w celu:

- obsługi zapytań i prowadzenia korespondencji – na podstawie prawnie uzasadnionego interesu administratora, polegającego na zapewnieniu kontaktu z gabinetem (art. 6 ust. 1 lit. f RODO);
- podejmowania działań na żądanie osoby zainteresowanej przed zawarciem umowy o świadczenie usług (art. 6 ust. 1 lit. b RODO);
- zapewnienia prawidłowego działania i bezpieczeństwa strony internetowej, w tym ochrony formularza kontaktowego przed spamem i nadużyciami (art. 6 ust. 1 lit. f RODO); [P3]
- wypełniania obowiązków wynikających z przepisów prawa (art. 6 ust. 1 lit. c RODO);
- ustalenia, dochodzenia lub obrony roszczeń (art. 6 ust. 1 lit. f RODO).

Dane nie są wykorzystywane do wysyłania newsletterów ani prowadzenia marketingu bezpośredniego.

#### 4. Formularz kontaktowy i poczta elektroniczna

Formularz kontaktowy służy wyłącznie do kontaktu organizacyjnego z gabinetem.

Prosimy nie podawać informacji dotyczących stanu zdrowia ani danych zawartych w dokumentacji medycznej. Formularz nie umożliwia przesyłania załączników.

Podanie danych jest dobrowolne, jednak podanie informacji oznaczonych jako obowiązkowe jest niezbędne do przesłania formularza i obsługi zapytania.

Wiadomości przesłane za pomocą formularza wysyłane są przez serwer pocztowy dostawcy usług hostingowych (Hostido) na adres gabinetu w domenie kasiadent.pl, a następnie automatycznie przekierowywane do skrzynki gabinetu w usłudze Gmail (drkasiadent@gmail.com). Administrator odczytuje wiadomości i odpowiada na nie w usłudze Gmail. [T2] Strona internetowa nie przechowuje dodatkowych kopii wiadomości w bazie danych. Dane z formularza mogą natomiast zostać zarejestrowane w dziennikach bezpieczeństwa dostawcy usług hostingowych (sekcja 9).

W przypadku kontaktu bezpośrednio za pośrednictwem poczty elektronicznej przetwarzane są również dane zawarte w przesłanej korespondencji.

Jeżeli mimo powyższego ostrzeżenia wiadomość zawiera dane dotyczące zdrowia, administrator ogranicza ich przetwarzanie do zakresu niezbędnego i prawnie dopuszczalnego, z zachowaniem obowiązku poufności.

#### 5. Okres przechowywania danych

Dane osobowe zawarte w zwykłej korespondencji organizacyjnej przechowywane są przez 180 dni od zakończenia korespondencji. Wiadomości usuwane są podczas comiesięcznego przeglądu, dlatego usunięcie może nastąpić do miesiąca po upływie tego okresu. [P3]

Okres ten może zostać wydłużony, jeżeli dalsze przechowywanie danych jest niezbędne ze względu na obowiązujące przepisy prawa lub konieczność ustalenia, dochodzenia albo obrony roszczeń.

Dane stanowiące część dokumentacji medycznej przechowywane są zgodnie z odrębnymi przepisami dotyczącymi dokumentacji medycznej.

Dane techniczne związane z działaniem strony przechowywane są przez następujące okresy:

- spseudonimizowane identyfikatory służące do ograniczania liczby wysyłek formularza – przez 24 godziny, po czym są automatycznie usuwane, co do zasady w ciągu kilku minut; [P3]
- dziennik zdarzeń technicznych formularza, który nie zawiera adresów IP, danych kontaktowych ani treści wiadomości – przez 30 dni, z dokładnością do jednej doby; [P3]
- logi prowadzone przez dostawcę usług hostingowych – według jego informacji: logi strony internetowej do 14 dni, logi zapory zabezpieczającej (mogą zawierać dane z formularza, sekcja 9) do 4 tygodni, logi serwera poczty do 6 miesięcy.

Dane zapisane na serwerze hostingowym, w tym logi, mogą ponadto – także po upływie powyższych okresów – pozostawać w standardowych kopiach zapasowych dostawcy usług hostingowych. Według jego informacji kopie są dostępne do 14 dni wstecz.

Po usunięciu wiadomości z poczty Gmail jej kopie mogą przez ograniczony czas pozostawać w systemach Google. Według informacji Google usuwanie trwa zwykle około dwóch miesięcy, a w zaszyfrowanych kopiach zapasowych dane mogą pozostawać do sześciu miesięcy.

#### 6. Odbiorcy danych osobowych

Dane osobowe mogą być przekazywane podmiotom wspierającym administratora w zakresie niezbędnym do funkcjonowania strony internetowej i obsługi korespondencji, w szczególności:

- dostawcy usług hostingowych i poczty elektronicznej – Hostido.pl Gałązka Spółka jawna z siedzibą w Gdańsku (Hostido);
- dostawcy usługi poczty elektronicznej Gmail – Google Ireland Limited, w zakresie wiadomości z formularza przekierowywanych do Gmaila, wiadomości wysłanych bezpośrednio na adres Gmail gabinetu oraz odpowiedzi na nie; [P1]
- dostawcy mapy osadzonej na stronie „Kontakt” – Google Ireland Limited; [P4]
- podmiotom świadczącym usługi informatyczne, jeżeli ich udział jest niezbędny.

Dane mogą być również udostępniane podmiotom uprawnionym do ich otrzymania na podstawie obowiązujących przepisów prawa.

#### 7. Przekazywanie danych poza Europejski Obszar Gospodarczy

Serwery wykorzystywane do hostingu strony internetowej znajdują się w Polsce. [H1]

Wiadomości z formularza i pozostała korespondencja e-mail przechowywane są w usłudze Gmail. Google może przetwarzać dane na serwerach znajdujących się poza Europejskim Obszarem Gospodarczym, w tym w Stanach Zjednoczonych.

Według informacji Google przekazywanie danych odbywa się na podstawie decyzji Komisji Europejskiej stwierdzających odpowiedni stopień ochrony, w tym decyzji dotyczącej Ram ochrony danych UE–USA (Data Privacy Framework), a w pozostałych przypadkach na podstawie standardowych klauzul umownych. [P2] Szczegóły opisuje strona policies.google.com/privacy/frameworks.

#### 8. Prawa osób, których dane dotyczą

Osobie, której dane dotyczą, przysługuje, na zasadach określonych w RODO, prawo do:

- dostępu do danych osobowych;
- sprostowania danych;
- usunięcia danych;
- ograniczenia przetwarzania;
- przenoszenia danych;
- wniesienia sprzeciwu wobec przetwarzania danych;
- wycofania zgody, jeżeli przetwarzanie odbywa się na jej podstawie, bez wpływu na zgodność z prawem wcześniejszego przetwarzania.

W celu skorzystania z przysługujących praw można skontaktować się z administratorem pod adresem drkasiadent@gmail.com.

Osobie, której dane dotyczą, przysługuje również prawo wniesienia skargi do Prezesa Urzędu Ochrony Danych Osobowych (www.uodo.gov.pl).

Dane osobowe nie są wykorzystywane do zautomatyzowanego podejmowania decyzji, w tym profilowania.

#### 9. Pliki cookies i dane techniczne

Strona internetowa nie zapisuje własnych plików cookies na urządzeniu użytkownika ani nie korzysta z podobnych technologii, takich jak pamięć lokalna przeglądarki; mapę Google na stronie „Kontakt” opisano niżej. [T1]

Pliki cookies to niewielkie informacje zapisywane na urządzeniu użytkownika podczas korzystania ze strony internetowej.

Strona nie korzysta z własnych narzędzi reklamowych ani analitycznych.

Użytkownik może zarządzać plikami cookies za pomocą ustawień swojej przeglądarki internetowej. Jeżeli strona zacznie korzystać z plików cookies lub podobnych technologii, polityka prywatności zostanie wcześniej zaktualizowana, a gdy będzie to wymagane, użytkownik zostanie poproszony o zgodę.

Korzystanie ze strony może wiązać się z automatycznym zapisywaniem danych technicznych w logach serwera, takich jak adres IP, data i godzina połączenia, adres odwiedzanej podstrony oraz informacje o przeglądarce.

Dane te wykorzystywane są w celu zapewnienia bezpieczeństwa, diagnostyki błędów oraz prawidłowego funkcjonowania strony.

Dostawca usług hostingowych stosuje mechanizmy zabezpieczające stronę internetową przed nieautoryzowanym dostępem, atakami i nadużyciami. W ramach tych mechanizmów w dziennikach bezpieczeństwa mogą być rejestrowane dane techniczne oraz dane przesyłane w żądaniach do serwera, w tym fragmenty lub całość danych wprowadzonych do formularza kontaktowego. Dane te mogą być przetwarzane w celu zapewnienia bezpieczeństwa infrastruktury informatycznej, wykrywania zagrożeń oraz diagnostyki zdarzeń związanych z bezpieczeństwem.

Przy próbie wysłania formularza serwer tworzy na podstawie adresu IP, za pomocą tajnego klucza, identyfikator (HMAC). W bazie limitów zapisywane są wyłącznie ten identyfikator, rodzaj zdarzenia i jego czas – bez adresu IP i treści wiadomości. Pozwala to ograniczyć liczbę wiadomości wysyłanych z jednego połączenia i chronić formularz przed spamem. Identyfikator jest spseudonimizowany, a nie anonimowy, dlatego podlega ochronie jak dane osobowe.

Strona prowadzi także dziennik zdarzeń technicznych formularza. Zapisywane są w nim wyłącznie czas i rodzaj zdarzenia, na przykład wysłanie wiadomości lub błąd.

Na stronie „Kontakt” znajduje się mapa Google, która ładuje się automatycznie. Przeglądarka użytkownika łączy się wtedy z serwerami Google i przekazuje m.in. adres IP, informacje o przeglądarce i urządzeniu oraz adres witryny. Google może zapisywać lub odczytywać pliki cookies i podobne dane, zwłaszcza jeżeli użytkownik korzysta z konta Google, i może przetwarzać dane poza Europejskim Obszarem Gospodarczym. Zasady opisuje Polityka prywatności Google: https://policies.google.com/privacy [P4]

#### 10. Odnośniki do zewnętrznych stron internetowych

Strona internetowa może zawierać odnośniki do zewnętrznych serwisów. Po przejściu do takiego serwisu zastosowanie mają zasady ochrony prywatności określone przez jego dostawcę.

#### 11. Zmiany polityki prywatności

Polityka prywatności może być aktualizowana w związku ze zmianami przepisów prawa, funkcjonalności strony internetowej lub sposobu przetwarzania danych osobowych.

Aktualna wersja polityki prywatności jest dostępna na stronie www.kasiadent.pl.

## Załącznik B. Pełny tekst EN z poprawkami

Metadane bez zmian. Zdanie o pierwszeństwie wersji polskiej pozostaje. Sekcja 1 z danymi administratora pozostaje bez zmian.

### Privacy policy

In case of any discrepancy, the Polish version prevails.

#### 1. Personal data controller

The controller of personal data is Katarzyna Dostatnia, running an Individual Dental Practice (Indywidualna Praktyka Dentystyczna), Tax ID (NIP): 9581562430, REGON: 220829426.

Controller's contact details:

**dr KASIA DENT**

ul. Osadnicza 3/B33

84-240 Reda, Poland

Phone: +48 505 518 718

Email: drkasiadent@gmail.com

This privacy policy applies to the use of the www.kasiadent.pl website and to contacting the practice through it.

#### 2. Scope of data processed

In connection with the use of the website and contact with the practice, the following data may be processed:

- first name;
- email address;
- phone number;
- message content;
- technical data related to the use of the website, including IP address, browser and device information;
- a pseudonymised identifier derived from the IP address and the time of the attempt to send the form (section 9).

The scope of data processed depends on how the website is used and on the chosen form of contact.

#### 3. Purposes and legal bases for processing

Personal data are processed in order to:

- handle enquiries and conduct correspondence – on the basis of the controller's legitimate interest in ensuring contact with the practice (Article 6(1)(f) GDPR);
- take steps at the request of the person concerned prior to entering into a contract for the provision of services (Article 6(1)(b) GDPR);
- ensure the proper functioning and security of the website, including protection of the contact form against spam and abuse (Article 6(1)(f) GDPR); [P3]
- comply with legal obligations (Article 6(1)(c) GDPR);
- establish, exercise or defend legal claims (Article 6(1)(f) GDPR).

The data are not used to send newsletters or for direct marketing.

#### 4. Contact form and email

The contact form is intended solely for organisational contact with the practice.

Please do not provide information about your health or data contained in medical records. The form does not allow attachments to be sent.

Providing data is voluntary; however, the information marked as required is necessary to send the form and handle the enquiry.

Messages sent using the form are sent by the mail server of the hosting service provider (Hostido) to the practice's address in the kasiadent.pl domain and are then automatically forwarded to the practice's Gmail mailbox (drkasiadent@gmail.com). The controller reads and answers messages in Gmail. [T2] The website does not store additional copies of messages in a database. Data from the form may, however, be recorded in the hosting service provider's security logs (section 9).

When you contact us directly by email, the data contained in the correspondence sent are also processed.

If, despite the above warning, a message contains health data, the controller limits their processing to the extent necessary and legally permissible, while maintaining the duty of confidentiality.

#### 5. Data retention period

Personal data contained in routine organisational correspondence are kept for 180 days from the end of the correspondence. Messages are deleted during a monthly review, so deletion may take place up to one month after the end of this period. [P3]

This period may be extended if further storage of the data is necessary under applicable law or in order to establish, exercise or defend legal claims.

Data forming part of medical records are kept in accordance with separate regulations on medical records.

Technical data related to the operation of the website are kept for the following periods:

- pseudonymised identifiers used to limit the number of form submissions – for 24 hours, after which they are deleted automatically, as a rule within a few minutes; [P3]
- the form's technical event log, which does not contain IP addresses, contact details or message content – for 30 days, to within one day; [P3]
- logs kept by the hosting service provider – according to the provider: website logs for up to 14 days, security firewall logs (which may contain form data, section 9) for up to 4 weeks, mail server logs for up to 6 months.

Data stored on the hosting server, including logs, may also remain – even after the above periods have ended – in the hosting service provider's standard backups. According to the provider, backups go back up to 14 days.

After a message is deleted from Gmail, copies may remain in Google's systems for a limited time. According to Google, deletion usually takes around two months, and data may remain in encrypted backups for up to six months.

#### 6. Recipients of personal data

Personal data may be transferred to entities supporting the controller to the extent necessary for the operation of the website and the handling of correspondence, in particular:

- the hosting and email service provider – Hostido.pl Gałązka Spółka jawna, based in Gdańsk, Poland (Hostido);
- the Gmail email service provider – Google Ireland Limited, with regard to form messages forwarded to Gmail, messages sent directly to the practice's Gmail address and replies to them; [P1]
- the provider of the map embedded on the “Contact” page – Google Ireland Limited; [P4]
- entities providing IT services, if their involvement is necessary.

The data may also be disclosed to entities authorised to receive them under applicable law.

#### 7. Transfer of data outside the European Economic Area

The servers used to host the website are located in Poland. [H1]

Form messages and other email correspondence are stored in Gmail. Google may process data on servers located outside the European Economic Area, including in the United States.

According to Google, data are transferred on the basis of European Commission adequacy decisions, including the decision on the EU-U.S. Data Privacy Framework, and in other cases on the basis of standard contractual clauses. [P2] Details are available at policies.google.com/privacy/frameworks.

#### 8. Rights of data subjects

In accordance with the GDPR, data subjects have the right to:

- access their personal data;
- rectify their data;
- erase their data;
- restrict processing;
- data portability;
- object to the processing of their data;
- withdraw consent, where processing is based on consent, without affecting the lawfulness of processing carried out before its withdrawal.

To exercise these rights, please contact the controller at drkasiadent@gmail.com.

Data subjects also have the right to lodge a complaint with the President of the Personal Data Protection Office (Prezes Urzędu Ochrony Danych Osobowych, www.uodo.gov.pl).

Personal data are not used for automated decision-making, including profiling.

#### 9. Cookies and technical data

The website itself does not store cookies on the user's device and does not use similar technologies such as the browser's local storage; the Google map on the “Contact” page is described below. [T1]

Cookies are small pieces of information stored on the user's device while using the website.

The website does not use advertising or analytics tools of its own.

Users can manage cookies through their browser settings. If the website starts using cookies or similar technologies, this privacy policy will be updated beforehand and, where required, users will be asked for their consent.

Using the website may involve technical data being automatically recorded in server logs, such as the IP address, the date and time of the connection, the address of the page visited and browser information.

These data are used to ensure security, diagnose errors and keep the website functioning properly.

The hosting service provider uses mechanisms that protect the website against unauthorised access, attacks and misuse. As part of these mechanisms, security logs may record technical data and data sent in requests to the server, including parts or all of the data entered into the contact form. These data may be processed in order to ensure the security of the IT infrastructure, detect threats and diagnose security-related events.

When an attempt is made to send the form, the server uses a secret key to create an identifier (HMAC) from the IP address. Only this identifier, the type of event and its time are stored in the limits database – without the IP address or message content. This makes it possible to limit the number of messages sent from one connection and to protect the form against spam. The identifier is pseudonymised, not anonymous, and is therefore protected as personal data.

The website also keeps a technical event log for the form. It records only the time and type of event, for example a message being sent or an error.

The “Contact” page contains a Google map that loads automatically. The user's browser then connects to Google servers and sends, among other things, the IP address, information about the browser and device, and the address of the website. Google may store or read cookies and similar data, especially if the user uses a Google account, and may process data outside the European Economic Area. Details are set out in the Google Privacy Policy: https://policies.google.com/privacy [P4]

#### 10. Links to external websites

The website may contain links to external services. Once you go to such a service, the privacy rules set by its provider apply.

#### 11. Changes to the privacy policy

This privacy policy may be updated in connection with changes in the law, in the website's functionality or in the way personal data are processed.

The current version of the privacy policy is available at www.kasiadent.pl.

## 9. Mapa Google na stronie Kontakt (D-304, D-305) – propozycja uzupełnienia (Z10)

**Do weryfikacji prawnej. Nie zmienia `content/`.** Stan faktyczny (pomiar, `docs/MAPA_GOOGLE.md`): po wejściu na Kontakt przeglądarka łączy się z serwerami Google bez działania użytkownika; w świeżym profilu nie zapisano cookies ani danych w pamięci przeglądarki, czego nie można uogólnić.

### 9.1. Do rozstrzygnięcia przez prawnika przed publikacją

1. Czy automatyczne załadowanie mapy wymaga uprzedniej zgody (art. 399 Prawa komunikacji elektronicznej – zapis i odczyt informacji na urządzeniu; cookies Google u zalogowanych użytkowników)?
2. Podstawa przekazania adresu IP i danych przeglądarki do Google (art. 6 ust. 1 lit. a albo f RODO).
3. Rola Google: odrębny administrator czy współadministrowanie osadzonym elementem (wyrok TSUE C-40/17, Fashion ID); czy potrzebne są uzgodnienia z art. 26 RODO.
4. Przekazywanie poza EOG (Data Privacy Framework, standardowe klauzule).
5. Czy wystarcza informacja w polityce, czy potrzebna także przy mapie.

**Jeżeli zgoda jest wymagana**, wariant A nie może być opublikowany bez mechanizmu zgody uruchomionego przed mapą (D-217 pkt 4, D-216). Możliwości: baner zgody przy zachowaniu A po wyrażeniu zgody albo wariant B.

### 9.2. Proponowany tekst (jeżeli prawnik dopuści mapę bez zgody)

Teksty są już w załącznikach A i B ze znacznikiem [P4]. Jeżeli zgoda okaże się wymagana, trzeba je zmienić razem z mechanizmem mapy. Podstawę prawną dopisać w sekcji 3 po odpowiedzi na pytanie 2.

Sekcja 6, nowy punkt listy odbiorców:

> - dostawcy mapy osadzonej na stronie „Kontakt” – Google Ireland Limited; [P4]

> - the provider of the map embedded on the “Contact” page – Google Ireland Limited; [P4]

Sekcja 9, nowy akapit:

> Na stronie „Kontakt” znajduje się mapa Google, która ładuje się automatycznie. Przeglądarka użytkownika łączy się wtedy z serwerami Google i przekazuje m.in. adres IP, informacje o przeglądarce i urządzeniu oraz adres witryny. Google może zapisywać lub odczytywać pliki cookies i podobne dane, zwłaszcza jeżeli użytkownik korzysta z konta Google, i może przetwarzać dane poza Europejskim Obszarem Gospodarczym. Zasady opisuje Polityka prywatności Google: https://policies.google.com/privacy [P4]

> The “Contact” page contains a Google map that loads automatically. The user's browser then connects to Google servers and sends, among other things, the IP address, information about the browser and device, and the address of the website. Google may store or read cookies and similar data, especially if the user uses a Google account, and may process data outside the European Economic Area. Details are set out in the Google Privacy Policy: https://policies.google.com/privacy [P4]
