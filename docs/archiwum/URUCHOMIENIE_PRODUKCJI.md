# Uruchomienie produkcyjne – przebieg, domena i poczta, telefony, decyzje właściciela

**Stan:** 2026-12-14. Wykonane: odczyt (D-311) i zaplecze serwera (D-316) – kopia i kod formularza poza `public_html` (107 plików zgodnych z repozytorium, uprawnienia 700/600); `public_html`, `/pre/`, `/test/` i cudze wpisy crona bez zmian. Skrzynki, konfiguracji SMTP, bazy i crona produkcji jeszcze nie ma; DNS i publiczna strona bez zmian. **Czynności właściciela: `docs/archiwum/INSTRUKCJA_WLASCICIELA.md`.** Dokument nie zastępuje decyzji ani zgód z `CLAUDE.md`. Szczegóły techniczne: `docs/archiwum/WDROZENIE_PRODUKCYJNE.md`.

## 1. Etapy i zgody

| Etap | Co | Zmienia publiczną stronę? | Zgoda |
|---|---|---|---|
| **A** – odczyt | domeny w panelu (bez zmiany DNS), `rozpoznanie`, `lista` | nie | czynność właściciela; `odczyt` |
| **B** – konfiguracja | DNS, SSL, poczta, kod formularza poza `public_html`, SMTP, baza, cron | po zmianie DNS adres pokazuje stronę domyślną hostingu (nie naszą) | DNS, poczta, `serwer`, `wiadomosci` |
| **C** – wydanie | finalne polityki, ewentualna korekta mapy, `BlogPosting`, poprawki z decyzji | nie | akceptacja treści i sumy wydania |
| **D** – publikacja | podmiana `public_html`, testy na domenie i telefonach | **tak** | `publikacja` (D-296) |
| **E** – po publikacji | indeksowanie i monitoring | nie | – |

Nie ma trybu ukrytego na domenie docelowej: wgranie strony jest publikacją.

**Odblokowanie połączenia:** dla każdego zakresu wpis w `docs/DECISIONS.md` o tytule `### D-NNN – Hostido produkcja: <zakres>` i wiersz `<zakres> D-NNN` w `wydanie/prod/autoryzacja.txt`. Bez obu skrypt odmawia przed jakimkolwiek połączeniem. Po uruchomieniu wiersze można usunąć.

## 2. Konfiguracja (etap B) i publikacja (etap D)

Kroki 1–4 należą do etapu B, kroki 5–10 do etapu D (mogą być w osobnych sesjach).

**Przed publikacją (kroki 5–6) muszą być gotowe:** etapy A–C; domena na koncie i DNS rozpropagowany; `https://www.kasiadent.pl/` odpowiada bez ostrzeżenia; skrzynka nadawcy i przekierowanie `kontakt@` utworzone; zapisane zgody dla czterech zakresów; klucz SSH załadowany w agencie.

Polecenia w PowerShell z katalogu repozytorium; `$b = 'C:\Program Files\Git\bin\bash.exe'`.

| Nr | Kto uruchamia | Polecenie (`& $b wydanie/prod/…`) | Kryterium przejścia dalej |
|---|---|---|---|
| 1 | Claude | `wdroz-prod.sh rozpoznanie` | domena jest; dowiązania zrozumiałe; PHP 8.3 z rozszerzeniami; zapisany `stan_public_html` |
| 2 | Claude | `wdroz-prod.sh aplikacja`, `porownaj-aplikacja` – **wykonane 2026-12-14** | „ZGODNE” |
| 3 | **właściciel** | `sesja-wiadomosci.sh` (D-317: konfiguracja, próba logowania SMTP bez wysyłania, `inicjuj`, `cron-wlacz`, `status`) | „GOTOWE” (hasło wpisane dwa razy, niewidoczne) |
| 4 | Claude | po 24 h `wdroz-prod.sh status` | 1 wpis crona; brak błędów; 0 plików prywatnych w `public_html` |
| 5 | Claude | `wdroz-prod.sh rozpoznanie` | świeży `stan_public_html` |
| 6 | **właściciel** | `wdroz-prod.sh strona <wydanie> <suma> <stan_public_html>` i słowo `PUBLIKUJ` | „wdrożone” |
| 7 | Claude | `wdroz-prod.sh porownaj <wydanie>`; `python wydanie/prod/kontrola-prod.py <wydanie> --php` | „ZGODNE” i 0 błędów |
| 8 | właściciel | jedna wiadomość z formularza PL i jedna EN | dociera do Gmaila; `dkim=pass`, `dmarc=pass`; „Odpowiedz” wskazuje nadawcę |
| 9 | właściciel | telefony (pkt 4) | lista odhaczona |
| 10 | Claude | po 24 h `status`; Search Console i Bing (właściciel: konta) | cron bez błędów, wiek wpisów ≤ 24 h + 90 s |

**Wycofanie:** strona – `wycofaj <prod-poprzednie-…>` (przy pierwszej publikacji nie ma do czego wracać: poprawka nowym wydaniem albo wyłączenie w panelu); formularz – `konfiguracja-wycofaj` (odpowiada 503, strona pokazuje telefon i e-mail); cron – `cron-wylacz`; aplikacja – `aplikacja-przywroc <aplikacja-poprzednia-…>`.

## 3. Domena, DNS i poczta

**Od 2026-12-16 obowiązuje D-332: DNS zostaje w AfterMarket.** To wariant oznaczony w tabeli poniżej literą **B** (w rozmowie nazywany „wariantem A”). Aktualne kroki: `docs/archiwum/INSTRUKCJA_WLASCICIELA.md`. Opis migracji serwerów nazw poniżej jest historyczny i nie jest wykonywany.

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

### 3.2 Stan zmierzony 2026-12-14 i migracja (droga A – nie przełączać przed zgodą)

| Rekord | AfterMarket (publicznie teraz) | Strefa Hostido (już obsługiwana przez `ns1–ns3.hostido.net.pl`) |
|---|---|---|
| A, `www` | `185.253.212.22` | `185.110.48.173` (serwer konta) |
| MX | `10 blackhole.aftermarket.pl` | `10 mail.kasiadent.pl` (także dla aliasu) |
| SPF | `v=spf1 mx -all` | `v=spf1 a mx include:spf.hostido.pl -all` |
| DMARC | `p=reject; adkim=s; aspf=s` | `p=quarantine; adkim=s; aspf=s` → ustawić `reject` |
| DKIM `x._domainkey` | brak | jest (obie domeny) |
| DNSSEC | **włączony**: DS w rejestrze `.pl` (TTL 86400 s; tagi 11872 i 12365), DNSKEY | brak (strefa niepodpisana) |

TTL w AfterMarket: NS 86400 s, A 21600 s, MX i SPF 300 s, DNSKEY 3600 s. Docelowo `drkasiadent.pl` bez poczty: SPF `v=spf1 -all`, DMARC `reject`.

**Kontrola:** `python wydanie/prod/kontrola-dns.py` – pyta wszystkie serwery rejestru `.pl`, resolvery publiczne, AfterMarket i trzy serwery Hostido; zapisuje zrzut do `kasiadent-witryna/dns/` i podaje dwa werdykty (DNSSEC, strefa Hostido). Uruchamiany ręcznie, niczego nie planuje.

**Kolejność (osobna zgoda na DNS):**

1. Poprawki stref w panelu Hostido (`docs/archiwum/INSTRUKCJA_WLASCICIELA.md`, część A) → werdykt „strefa Hostido: kompletna”.
2. Wyłączenie DNSSEC w AfterMarket dla obu domen. AfterMarket nie opisuje publicznie, czy po wyłączeniu nadal podpisuje strefę; jeśli przestanie od razu, domeny mogą do 24 h nie rozwiązywać się u części dostawców. Przed publikacją nic naszego pod nimi nie działa.
3. Czekać na werdykt „DS wygasł”: żaden serwer rejestru i resolver nie podaje DS **oraz** od pierwszego takiego pomiaru minął TTL rekordu. Samo „minęła doba od kliknięcia” nie wystarcza. Pierwszy pomiar zrobić od razu po wyłączeniu.
4. Zmiana serwerów nazw obu domen; starej strefy w AfterMarket nie usuwać (stare odpowiedzi żyją w pamięciach do 24 h, propagacja do 48 h).
5. Certyfikaty Let's Encrypt dla czterech nazw; kontrola z serwera: `wdroz-prod.sh tls-sprawdz 185.110.48.173 kasiadent.pl:443 www.kasiadent.pl:443 drkasiadent.pl:443 www.drkasiadent.pl:443`. Stan przed migracją: pod czterema nazwami certyfikat ogólny serwera (niezgodna nazwa) i strona domyślna hostingu; alias pokazuje ten sam katalog co `kasiadent.pl`. Lokalny antywirus podmienia certyfikaty, więc z komputera gabinetu HTTPS nie jest miarodajny.
6. Próba poczty `formularz@` → `kontakt@` → Gmail (`dkim=pass`, `dmarc=pass`).

**Przywrócenie delegacji:** w AfterMarket z powrotem `ns1/ns2.aftermarket.pl`; rekordy tam zostają. DNSSEC włączyć dopiero po powrocie. DNSSEC w Hostido – osobna decyzja po starcie.

**Poczta (D-261):** nadawca `formularz@kasiadent.pl` (skrzynka), `kontakt@` jako samo przekierowanie do Gmaila; SMTP `host126812.xce.pl`, 465 `ssl` (certyfikat Let's Encrypt zgodny z nazwą – sprawdzony z serwera; `mail.kasiadent.pl` nie ma zgodnego certyfikatu).

**Limit Hostido (informacja właściciela, 2026-12-16):** 20 wiadomości dziennie dla całego konta. Zatwierdzony limit globalny formularza to 100/24 h (D-263) i konfiguracja produkcyjna nie może go nadpisać, więc przed publikacją potrzebna jest decyzja i zmiana w kodzie. Nie wiadomo, czy przekierowanie do Gmaila liczy się jako druga wiadomość (sprawdzić licznikiem przy próbie poczty). Po przekroczeniu limitu przy wysyłce formularz pokaże błąd z telefonem i e-mailem; odrzucenie samego przekierowania nie byłoby widoczne dla pacjenta.

**Izolacja PHP** (włączona 2026-12-16 dla obu domen) – **zgodna z zapleczem** (sonda D-318, 2026-12-16): PHP strony 8.3.37 (LiteSpeed), `open_basedir` = katalog domeny `~/domains/kasiadent.pl/` i ścieżki systemowe; kod formularza wczytany, plik konfiguracji poza `public_html` czytelny, SQLite poza `public_html` z zapisem i transakcją, połączenie TLS z SMTP; druga domena i `~/wydania` niewidoczne dla PHP strony. Izolacja zostaje włączona. Cron działa w PHP CLI i izolacja go nie dotyczy.

## 4. Test na prawdziwych telefonach (właściciel)

Emulacja nie zastępuje tego testu. Etap D: przed publikacją na chronionym `/pre/` (hasło ma właściciel), po publikacji krótko na `https://www.kasiadent.pl/`. iPhone (Safari) **i** telefon z Androidem (Chrome), obie wersje językowe.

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

## 5. Paczki na zewnątrz

1. **Prawnik:** nic do wysłania – odpowiedzi przekazał właściciel (D-312–D-315).
2. **Hostido:** nic nie wysyłamy (D-308).

## 6. Otwarte decyzje właściciela

Zebrane w jednym miejscu: `docs/archiwum/DECYZJE_PRZED_PUBLIKACJA.md` (otwarte decyzje i wniosek o zgodę na odczyt).

## 7. Odczyt Hostido – instrukcja dla właściciela

### 7.1 Dodanie domen (bez zmiany DNS)

Według bazy wiedzy Hostido (odczyt 2026-12-14: [dodanie domeny](https://hostido.pl/baza-wiedzy/wpis/37/jak-dodac-domene-na-hostingu), [wskaźniki domen](https://hostido.pl/baza-wiedzy/wpis/170/jak-dodac-alias-do-adresu-witryny-wskazniki-domen)):

1. Panel Klienta Hostido → usługa host126812 → Opcje → Zaloguj (otworzy się DirectAdmin).
2. Domeny → Domeny → **Dodaj nową** → `kasiadent.pl` (małe litery, bez `www`). Zostawić domyślne opcje (bezpieczny SSL, PHP) → **Utwórz**.
3. Wejść w `kasiadent.pl` → Domeny → **Wskaźniki domeny** → **Utwórz wskaźnik domeny** → źródło `drkasiadent.pl`, jako **alias**, nie przekierowanie (przekierowanie na `www.kasiadent.pl` robi `.htaccess` strony). Nie dodawać `drkasiadent.pl` jako osobnej domeny. Jeśli panel odmówi przed zmianą DNS – zostawić na etap B.
4. Niczego nie zmieniać w AfterMarket i nie zakładać skrzynek.

### 7.2 Czy katalogi są prawidłowe

W DirectAdmin → Menedżer plików powinien być katalog `domains/kasiadent.pl/public_html`. `drkasiadent.pl` nie ma własnego katalogu – widać go tylko na liście wskaźników. To samo sprawdzi `rozpoznanie`.

### 7.3 Klucz SSH w agencie Windows

Sprawdzenie (powinien być wiersz z kluczem ED25519):

```powershell
& C:\Windows\System32\OpenSSH\ssh-add.exe -l
```

Załadowanie, gdyby go nie było (hasło klucza wpisujesz tylko Ty):

```powershell
& C:\Windows\System32\OpenSSH\ssh-add.exe $env:USERPROFILE\.ssh\hostido_kasiadent
```

2026-12-14 klucz był załadowany; agent Windows pamięta go także po restarcie.

### 7.4 Co sprawdzi skrypt

`rozpoznanie` (tylko czyta): domeny na koncie z zawartością katalogów i uprawnieniami; uprawnienia katalogu domowego; katalog `kasiadent.pl`, dowiązania, `public_html` (liczba plików, nazwy na wierzchu, odcisk stanu); obecność aplikacji, konfiguracji i bazy; `~/wydania`; liczbę zadań crona; wersje PHP i rozszerzenia; narzędzia systemowe; wolne miejsce. `lista`: zawartość `~/wydania`. Żadne z nich nie pokazuje treści plików konfiguracji ani danych osobowych. Wolne miejsce to wynik `df` na serwerze, nie limit konta – zajętość z pakietu 10 GB widać w DirectAdmin. Jeśli `~/wydania` jeszcze nie istnieje, `lista` zgłosi brak katalogu.

### 7.5 Co nie zmienia publicznej strony

Dodanie domen w panelu (DNS zostaje w AfterMarket), sprawdzenie i załadowanie klucza (czynność lokalna), `rozpoznanie` i `lista`. Publiczny adres zmieni się dopiero po zmianie serwerów nazw (etap B) i po wgraniu strony (etap D).
