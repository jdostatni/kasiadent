# Wdrożenie produkcyjne – procedura, wycofanie i konfiguracja

**Status: narzędzia gotowe, połączenie ZABLOKOWANE, nic nie wykonane na serwerze (stan 2026-12-14).** Nic z tego dokumentu nie zostało zrobione na Hostido, w DNS ani w poczcie. Każdy krok na serwerze, w DNS i w poczcie wymaga osobnej zgody właściciela. Dokument nie zmienia `CLAUDE.md` ani decyzji. Przebieg sesji uruchomieniowej, DNS, telefony i decyzje: `docs/archiwum/URUCHOMIENIE_PRODUKCJI.md`.

## 1. Trzy różne gotowości

| Gotowość | Stan | Czego brakuje |
|---|---|---|
| **Narzędzia** | strona, aplikacja formularza, konfiguracja, baza i cron: sprawdzone na atrapie (połączenie SSH w kodzie, domyślnie zablokowane) | zgody właściciela dla zakresów (pkt 3); pierwsze rozpoznanie prawdziwego konta |
| **Konfiguracja produkcyjna** | brak | domena niedodana do konta, DNS zaparkowany w AfterMarket, brak poczty, konfiguracji i crona |
| **Publiczna publikacja** | zablokowana | warunki prawne i decyzje z `docs/archiwum/WARUNKI_PUBLIKACJI.md` |

## 2. Warunki przed pierwszym wdrożeniem (wszystkie muszą być spełnione)

| Nr | Warunek | Kto | Jak sprawdzić |
|---|---|---|---|
| W1 | Zamknięte warunki prawne i treściowe (RODO, polityki, mapa, cennik, fotografie, teksty EN, znieczulenie) | właściciel, prawnik | `docs/archiwum/WARUNKI_PUBLIKACJI.md` §1 i §6 |
| W2 | Zgoda na publikację PL + EN razem (D-296) | właściciel | wyraźna wiadomość |
| W3 | Wydanie zbudowane łańcuchem generatorów, w trybie zgodnym z `wydanie/tryb-wydania.txt` | Claude | `kontrola_wydania.py` i `wykluczenie_nazwiska.py blokada` |
| W4 | Zatwierdzona suma SHA-256 pliku `manifest.sha256` | właściciel | suma zapisana w zgodzie na wdrożenie |
| W5 | Domena `kasiadent.pl` dodana do konta; potwierdzony katalog `~/domains/kasiadent.pl` i to, czy `private_html` jest dowiązaniem | Claude po zgodzie (odczyt), właściciel (panel) | rozpoznanie tylko do odczytu |
| W6 | DNS wskazuje Hostido; certyfikat ważny dla `kasiadent.pl` i `www.kasiadent.pl` | właściciel (panel) | `https://www.kasiadent.pl/` odpowiada bez ostrzeżenia |
| W7 | PHP ≥ 8.3 z `pdo_sqlite`, `mbstring`, `openssl` dla WWW i crona | Claude po zgodzie | jak w etapie Z1 dla `/pre/` |
| W8 | Aplikacja, konfiguracja, inicjalizacja bazy i cron gotowe (pkt 5.2) | Claude po zgodzie; hasło wpisuje właściciel | `php bin/czyszczenie.php --status` |
| W9 | Poczta skonfigurowana (pkt 5.4) | właściciel i Claude | jedna wiadomość próbna za zgodą |
| W10 | Scalone narzędzia produkcyjne, zgody dla zakresów w `wydanie/prod/autoryzacja.txt` i wpisy w `docs/DECISIONS.md`, klucz załadowany w agencie | właściciel | `ssh-add -l`; `rozpoznanie` |

Obecny kandydat: `kasiadent-witryna/cennik-main-a0f008b/wydanie` (115 plików, tryb „wykluczenie”), suma manifestu `2f804ecada022e1f892493da43cc53c4afeafd94d02a62eacf764b29ae1bf1f0`. Kontrole wydania 2026-12-13: OK. **Jeżeli po ocenie prawnej zmienią się polityki, mapa lub teksty, powstanie nowe wydanie i nowa suma.**

## 3. Wdrożenie

**Blokada połączenia.** Bez zgody skrypt kończy się kodem 3 przed jakimkolwiek połączeniem. Zgoda na zakres to jeden wpis w `docs/DECISIONS.md` o tytule `### D-NNN – Hostido produkcja: <zakres>` ze statusem „Zatwierdzona” i wiersz `<zakres> D-NNN` w `wydanie/prod/autoryzacja.txt`.

| Zakres | Polecenia |
|---|---|
| `odczyt` (zawarty w pozostałych) | `rozpoznanie`, `porownaj`, `status`, `lista` |
| `serwer` | `aplikacja`, `aplikacja-przywroc`, `kopia` |
| `wiadomosci` | `konfiguracja`, `konfiguracja-wycofaj`, `konfiguracja-przywroc`, `inicjuj`, `cron-wlacz`, `cron-wylacz` |
| `publikacja` | `strona`, `wycofaj` |

Połączenie: Windows OpenSSH, alias `hostido` w `~/.ssh/config`, klucz w agencie Windows, `BatchMode` (bez pytań o hasło). Skrypt nie kopiuje ani nie zapisuje kluczy. `konfiguracja`, `strona` i `wycofaj` wymagają klawiatury (uruchamia je właściciel w swoim terminalu).

1. Kontrola lokalna wydania:

```bash
python wydanie/kontrola_wydania.py <wydanie>/public_html
python wydanie/wykluczenie_nazwiska.py blokada <wydanie>/public_html
sha256sum <wydanie>/manifest.sha256      # musi być równa zatwierdzonej sumie (W4)
```

2. Wdrożenie strony (druga wartość to zatwierdzona suma):

```bash
bash wydanie/prod/wdroz-prod.sh rozpoznanie                        # zapisać stan_public_html
bash wydanie/prod/wdroz-prod.sh strona <wydanie> <suma> <stan_public_html>   # właściciel; pyta o słowo PUBLIKUJ
```

Skrypt po kolei: sprawdza manifest, sumy i pełną listę plików, porównuje sumę z zatwierdzoną, wymaga odcisku bieżącego `public_html`, stosuje blokadę D-303, sprawdza, czy adres kontroli odpowiada po HTTPS, wysyła pliki **obok** katalogu WWW, na serwerze ponownie sprawdza sumy, listę plików, wymagania produkcji i tryb, odmawia, jeżeli `public_html` zmienił się od rozpoznania, zapisuje sumy zastępowanej wersji, podmienia katalog zmianą nazwy i sprawdza stronę. **Zanotować nazwę poprzedniej wersji** z ostatniego wiersza.

3. Aplikacja formularza, konfiguracja i cron (pkt 5.2) – przy pierwszym wdrożeniu.
4. Kontrole po wdrożeniu (tylko odczyt):

```bash
bash wydanie/prod/wdroz-prod.sh porownaj <wydanie>
python wydanie/prod/kontrola-prod.py <wydanie> --php
```

5. Jedna prawdziwa wiadomość z formularza PL i jedna z EN (osobna zgoda): dotarcie do Gmaila, `Reply-To` = adres nadawcy, w nagłówkach `dkim=pass` i `dmarc=pass`.
6. Prawdziwe telefony: iPhone (Safari) i Android – wygląd czcionek, menu, przełącznik języka, cennik, mapa, formularz.
7. Search Console i Bing Webmaster Tools: weryfikacja domeny, zgłoszenie `sitemap.xml`.

## 4. Wycofanie i awarie

| Kod / sytuacja | Znaczenie | Działanie |
|---|---|---|
| 0 | wdrożone i sprawdzone | kontrole z pkt 3.4 |
| 2 | złe lub niezatwierdzone wydanie, blokada trybu albo adres nie odpowiada | na serwerze nic nie zmieniono; usunąć przyczynę |
| 9 | odmowa na serwerze (ścieżka, sumy, wymagania produkcji) albo przerwana zamiana | przeczytać powód; skrypt przywraca poprzedni stan |
| 1 | kontrola po podmianie nieudana, **poprzednia wersja przywrócona** | sprawdzić przyczynę przed ponowieniem |
| 4 | kontrola nieudana i poprzedniej nie przywrócono | zostaje nowe wydanie; decyzja właściciela |
| zerwane połączenie | nie wiadomo, czy zamiana się odbyła | `porownaj <wydanie>` i `lista` |
| brak `public_html` | przerwanie w środku zamiany | `lista`, potem `wycofaj prod-poprzednie-…` |

Wycofanie:

```bash
bash wydanie/prod/wdroz-prod.sh lista
bash wydanie/prod/wdroz-prod.sh wycofaj <prod-poprzednie-…>
```

Wycofanie odmawia, jeżeli kopia zmieniła się od zapisania, nie ma zapisanych sum, nie spełnia wymagań produkcji albo łamie tryb „Wykluczenie nazwiska”. Skrypt niczego nie usuwa; wszystkie wersje zostają w `~/wydania`.

**Pierwsze wdrożenie nie ma wersji, do której skrypt wróci:** domyślna strona hostingu nie spełnia wymagań produkcji. Wtedy poprawiamy nowym wydaniem albo właściciel decyduje o wyłączeniu strony w panelu. Narzędzie nie ma trybu „wyłącz witrynę”.

**DNS:** przed zmianą zapisać obecne rekordy (pkt 5.3); wycofanie = ich przywrócenie. Przywrócenie zaparkowanych rekordów wyłącza stronę i pocztę.

**Aplikacja, konfiguracja i baza:** `aplikacja` zostawia poprzedni kod w `~/wydania/aplikacja-poprzednia-…` (`aplikacja-przywroc` go włącza); `kopia` zapisuje konfigurację i crontab (bazy limitów nie kopiujemy – D-278); `konfiguracja-wycofaj` zamyka formularz (503), `konfiguracja-przywroc` przywraca. Utrata bazy: `inicjuj po-utracie` po świadomej decyzji (`backend/README.md`).

## 5. Konfiguracja produkcyjna

### 5.1 Hosting

- Domena `kasiadent.pl` w panelu; `drkasiadent.pl` jako alias (wskaźnik domeny) tej samej witryny. Przekierowanie wszystkich hostów na `https://www.kasiadent.pl` jest już w `.htaccess` wydania – trzeba tylko certyfikatu także dla `drkasiadent.pl`.
- Certyfikat (Let's Encrypt z panelu) dla czterech hostów: obie domeny z `www` i bez.
- PHP 8.3 wybrane dla domeny.
- HTTPS, przekierowania, CSP, pamięć podręczna, kompresja i strony 404 PL/EN są w wydaniu (`.htaccess`, `en/.htaccess`). Po wdrożeniu powtórzyć kontrolę 404 na LiteSpeed (D-299, D-301) i odczekać ok. 80 s po każdej zmianie `.htaccess`.
- HSTS: osobna decyzja, dopiero po sprawdzeniu HTTPS na obu hostach (wtedy zmiana w wydaniu i `--hsts` w kontroli).

### 5.2 Aplikacja formularza

Układ (sprawdzony na atrapie):

```
~/domains/kasiadent.pl/
  public_html/   <- wydanie (755/644), w tym kontakt-wyslij.php i kontakt-znacznik.php
  src/ bin/ vendor/ composer.json composer.lock   <- 700/600
  config/konfiguracja.php                          <- 600, tylko na serwerze
  dane/limity.sqlite, dane/dziennik/               <- 700/600
```

- Punkty wejścia bez `KD_KORZEN` biorą katalog nadrzędny `public_html`, więc `SetEnv` nie jest potrzebny. (`docs/archiwum/WARUNKI_PUBLIKACJI.md` mówi o ustawieniu `KD_KORZEN` – to był wymóg układu `/pre/`; dla tego układu jest zbędny.) Katalog aplikacji musi leżeć w katalogu domeny, bo `open_basedir` blokuje resztę.
- Kod wgrywa `wdroz-prod.sh aplikacja` (z sumami, kontrolą składni i zgodności `vendor/` z `composer.lock`); katalogów o tych nazwach, których nie założył, nie rusza.
- `vendor/`: `composer install --no-dev`. Przed wdrożeniem przegląd licencji PHPMailer 7.4.1 (LGPL-2.1).
- `config/konfiguracja.php` tworzy `wdroz-prod.sh konfiguracja` ze wzoru `wydanie/prod/konfiguracja-prod.wzor.php`: klucz losowany na serwerze; ścieżki bezwzględne; `katalogi_publiczne` = `public_html` (i `private_html`, jeśli to osobny katalog); `dozwolone_hosty` = `www.kasiadent.pl`, `kasiadent.pl`; odbiorca `kontakt@kasiadent.pl`. **Hasło wpisuje właściciel** (D-265). Produkcja odrzuca `localhost`, `.invalid`, brak szyfrowania i brak uwierzytelnienia (sprawdzone).
- Jednorazowo: `wdroz-prod.sh inicjuj`. Bez tego formularz odpowiada 503.
- `wdroz-prod.sh cron-wlacz`: uruchamiacz `cron-prod.sh` (blokada, dziennik błędów) co minutę z `/opt/alt/php83/usr/bin/php`; inne wpisy crontaba bez zmian. Kontrola: `status` i po 24 h.

### 5.3 DNS

Stan publiczny odczytany 2026-12-13 (obie domeny tak samo):

| Rekord | Wartość |
|---|---|
| NS | `ns1.aftermarket.pl`, `ns2.aftermarket.pl` |
| A (domena i `www`) | `185.253.212.22` |
| MX | `10 blackhole.aftermarket.pl` |
| TXT (SPF) | `v=spf1 mx -all` |
| `_dmarc` | `v=DMARC1; p=reject; adkim=s; aspf=s` |

Skutki: dziś domena nie odbiera poczty, a każda wiadomość wysłana „z @kasiadent.pl” zostałaby odrzucona. Dwie drogi (decyzja właściciela; porównanie i instrukcja: `docs/archiwum/URUCHOMIENIE_PRODUKCJI.md` pkt 3):

- **A – przekazać DNS do Hostido** (zmiana NS w AfterMarket). Panel sam zakłada A, MX, SPF i DKIM; mniej ręcznego przepisywania. Rekomendacja.
- **B – zostawić DNS w AfterMarket** i ręcznie wpisać A, MX, SPF, DKIM wartościami z panelu Hostido.

W obu: adresów i kluczy nie zgadujemy – kopiujemy z panelu. DMARC `p=reject` z dopasowaniem ścisłym zostaje, o ile DKIM podpisuje `d=kasiadent.pl`; to trzeba potwierdzić przed pierwszą wiadomością.

### 5.4 Poczta (D-261)

`formularz → uwierzytelniony, szyfrowany SMTP Hostido → kontakt@kasiadent.pl → automatyczne przekierowanie → drkasiadent@gmail.com`

- Odbiorca: `kontakt@kasiadent.pl`. Czytanie i odpowiadanie wyłącznie w Gmailu, ze zwykłego adresu Gmail; bez aliasu domenowego w Gmailu i bez pobierania POP/IMAP (D-261 pkt 2–3).
- Nadawca (`od` i użytkownik SMTP): osobna skrzynka techniczna (np. `formularz@kasiadent.pl`, nazwa do wyboru) – hasło do niej leży na serwerze, więc nie otwiera skrzynki z korespondencją. `Reply-To` = adres pacjenta (ustawia aplikacja).
- Serwer i port SMTP: z panelu Hostido (465 `ssl` albo 587 `tls`).
- Kopie: preferowane przekierowanie bez kopii na Hostido (D-261 pkt 4), o ile działa niezawodnie. Na czas testu doręczenia zostawić kopię, potem zdecydować.
- Przekierowanie psuje SPF, więc doręczenie do Gmaila opiera się na DKIM. W Gmailu dodać filtr „nigdy nie oznaczaj jako spam” dla nadawcy technicznego.
- Test po uruchomieniu: pkt 3.5.
- Warunek prawny przed uruchomieniem: ocena bezpłatnego Gmaila (D-261 pkt 7) i zgodność polityki prywatności z tym modelem.

### 5.5 Kopie, dzienniki, certyfikat

- Kopie: standardowe kopie Hostido pakietu NVME 2 – do 14 dni wstecz (publiczna dokumentacja, 2026-12-14; D-308); lokalnie zatwierdzone wydanie z manifestem i kod w Git; `~/wydania` na serwerze. Konfiguracji z hasłem nie kopiujemy poza serwer.
- Dzienniki: aplikacja 30 dni (bez danych osobowych); logi hostingu wg publicznej dokumentacji: WWW 14 dni, WAF 4 tygodnie, SMTP 6 miesięcy (D-309).
- Monitoring: `docs/MONITORING_PLAN.md`.

## 6. Co da się zrobić jednym etapem po zgodzie, a co wymaga właściciela

| Claude może wykonać (po zgodzie, przez SSH) | Tylko właściciel (panel, rejestrator, hasła, klawiatura) |
|---|---|
| rozpoznanie tylko do odczytu | dodanie domen do konta Hostido |
| kod aplikacji, inicjalizacja bazy, cron, status | zmiany DNS / NS w AfterMarket, certyfikaty w panelu |
| `porownaj`, `kontrola-prod.py`, kontrole 404 | skrzynki, przekierowanie, umowa powierzenia, filtr w Gmailu |
| | `konfiguracja` (hasło SMTP), `strona` (słowo `PUBLIKUJ`), załadowanie klucza SSH |

## 7. Próby narzędzi (atrapa, bez połączenia)

```bash
KD_PYTHON=<python> bash wydanie/prod/test-wdroz-prod.sh <wydanie-w-trybie> <pełne-wydanie> <nowy-katalog>
KD_PHP=<php> bash wydanie/prod/test-aplikacja-prod.sh <wydanie-w-trybie> <nowy-katalog>
python -m unittest discover -s wydanie -p "test_*.py"
```

Wyniki 2026-12-14: publikacja 42/42; blokada, aplikacja, konfiguracja, baza, cron, kopie i formularz bez wysyłania 47/47; testy statyczne 63 (13 pominiętych). Publikacja obejmuje: przerwane przesyłanie i zamianę (w tym sygnał i `kill -9`), błędny manifest i pliki, brak odcisku i zmianę `public_html` po rozpoznaniu, brak dostępu i katalogu domeny, nieudaną kontrolę, pełne strony O mnie, wycofanie i naruszoną kopię. Ograniczenia atrapy: Windows nie odwzorowuje uprawnień POSIX, wielkości liter ani dowiązań jak serwer; zamiast `ssh` i `crontab` działają atrapy; LiteSpeed zastępuje Apache.
