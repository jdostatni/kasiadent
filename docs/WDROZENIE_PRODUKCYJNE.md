# Wdrożenie produkcyjne – procedura, wycofanie i konfiguracja

**Status: PROJEKT, niewykonany (stan 2026-12-13).** Nic z tego dokumentu nie zostało zrobione na Hostido, w DNS ani w poczcie. Każdy krok na serwerze, w DNS i w poczcie wymaga osobnej zgody właściciela. Dokument nie zmienia `CLAUDE.md` ani decyzji.

## 1. Trzy różne gotowości

| Gotowość | Stan | Czego brakuje |
|---|---|---|
| **Narzędzia** | strona statyczna: sprawdzona na atrapie (w tym HTTPS z produkcyjnym `.htaccess` i backendem w trybie produkcyjnym) | połączenie SSH z produkcją (celowo nie ma go w kodzie) oraz polecenia dla aplikacji formularza, konfiguracji i crona (dziś istnieją tylko dla `/pre/`) |
| **Konfiguracja produkcyjna** | brak | domena niedodana do konta, DNS zaparkowany w AfterMarket, brak poczty, konfiguracji i crona |
| **Publiczna publikacja** | zablokowana | warunki prawne i decyzje z `docs/WARUNKI_PUBLIKACJI.md` |

## 2. Warunki przed pierwszym wdrożeniem (wszystkie muszą być spełnione)

| Nr | Warunek | Kto | Jak sprawdzić |
|---|---|---|---|
| W1 | Zamknięte warunki prawne i treściowe (RODO, polityki, mapa, cennik, fotografie, teksty EN, znieczulenie) | właściciel, prawnik | `docs/WARUNKI_PUBLIKACJI.md` §1 i §6 |
| W2 | Zgoda na publikację PL + EN razem (D-296) | właściciel | wyraźna wiadomość |
| W3 | Wydanie zbudowane łańcuchem generatorów, w trybie zgodnym z `wydanie/tryb-wydania.txt` | Claude | `kontrola_wydania.py` i `wykluczenie_nazwiska.py blokada` |
| W4 | Zatwierdzona suma SHA-256 pliku `manifest.sha256` | właściciel | suma zapisana w zgodzie na wdrożenie |
| W5 | Domena `kasiadent.pl` dodana do konta; potwierdzony katalog `~/domains/kasiadent.pl` i to, czy `private_html` jest dowiązaniem | Claude po zgodzie (odczyt), właściciel (panel) | rozpoznanie tylko do odczytu |
| W6 | DNS wskazuje Hostido; certyfikat ważny dla `kasiadent.pl` i `www.kasiadent.pl` | właściciel (panel) | `https://www.kasiadent.pl/` odpowiada bez ostrzeżenia |
| W7 | PHP ≥ 8.3 z `pdo_sqlite`, `mbstring`, `openssl` dla WWW i crona | Claude po zgodzie | jak w etapie Z1 dla `/pre/` |
| W8 | Aplikacja, konfiguracja, inicjalizacja bazy i cron gotowe (pkt 5.2) | Claude po zgodzie; hasło wpisuje właściciel | `php bin/czyszczenie.php --status` |
| W9 | Poczta skonfigurowana (pkt 5.4) | właściciel i Claude | jedna wiadomość próbna za zgodą |
| W10 | Scalony PR z połączeniem SSH; klucz załadowany w agencie przez właściciela | Claude (PR), właściciel (klucz) | `ssh-add -l` |

Obecny kandydat: `kasiadent-witryna/cennik-main-a0f008b/wydanie` (115 plików, tryb „wykluczenie”), suma manifestu `2f804ecada022e1f892493da43cc53c4afeafd94d02a62eacf764b29ae1bf1f0`. Kontrole wydania 2026-12-13: OK. **Jeżeli po ocenie prawnej zmienią się polityki, mapa lub teksty, powstanie nowe wydanie i nowa suma.**

## 3. Wdrożenie

Polecenia działają dziś wyłącznie na atrapie (`KD_PROD_LOKALNIE`, `KD_PROD_ADRES`). Po PR z połączeniem te same polecenia obejmą serwer.

1. Kontrola lokalna wydania:

```bash
python wydanie/kontrola_wydania.py <wydanie>/public_html
python wydanie/wykluczenie_nazwiska.py blokada <wydanie>/public_html
sha256sum <wydanie>/manifest.sha256      # musi być równa zatwierdzonej sumie (W4)
```

2. Wdrożenie strony (druga wartość to zatwierdzona suma):

```bash
bash wydanie/prod/wdroz-prod.sh strona <wydanie> <suma>
```

Skrypt po kolei: sprawdza manifest, sumy i pełną listę plików, porównuje sumę z zatwierdzoną, stosuje blokadę D-303, sprawdza, czy adres kontroli odpowiada po HTTPS, wysyła pliki **obok** katalogu WWW, na serwerze ponownie sprawdza sumy, listę plików, wymagania produkcji i tryb, zapisuje sumy zastępowanej wersji, podmienia katalog zmianą nazwy i sprawdza stronę. **Zanotować nazwę poprzedniej wersji** z ostatniego wiersza.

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

**Aplikacja i baza:** przed podmianą `src/`, `bin/`, `vendor/`, `config/` zrobić kopię katalogu w `~/wydania`. Bazy limitów nie przywraca się z kopii bez potrzeby (patrz `backend/README.md`, inicjalizacja i utrata bazy).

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

- Punkty wejścia bez `KD_KORZEN` biorą katalog nadrzędny `public_html`, więc `SetEnv` nie jest potrzebny. (`docs/WARUNKI_PUBLIKACJI.md` mówi o ustawieniu `KD_KORZEN` – to był wymóg układu `/pre/`; dla tego układu jest zbędny.) Katalog aplikacji musi leżeć w katalogu domeny, bo `open_basedir` blokuje resztę.
- `vendor/`: `composer install --no-dev`. Przed wdrożeniem przegląd licencji PHPMailer 7.4.1 (LGPL-2.1).
- `config/konfiguracja.php` na podstawie `backend/config/konfiguracja.przyklad.php`: `srodowisko` = `produkcja`; klucz losowany na serwerze; ścieżki bezwzględne; `katalogi_publiczne` = `public_html` (i `private_html`, jeśli to osobny katalog); `dozwolone_hosty` = `www.kasiadent.pl`; `smtp` wg pkt 5.4. **Hasło wpisuje właściciel** (D-265). Produkcja odrzuca `localhost`, `.invalid`, brak szyfrowania i brak uwierzytelnienia (sprawdzone).
- Jednorazowo: `php bin/czyszczenie.php --inicjuj`. Bez tego formularz odpowiada 503.
- Cron co minutę z pełną ścieżką PHP 8.3 (na `/pre/`: `/opt/alt/php83/usr/bin/php`), przez skrypt z blokadą i dziennikiem błędów jak `cron-pre.sh`. Kontrola: `--status` i po 24 h.

### 5.3 DNS

Stan publiczny odczytany 2026-12-13 (obie domeny tak samo):

| Rekord | Wartość |
|---|---|
| NS | `ns1.aftermarket.pl`, `ns2.aftermarket.pl` |
| A (domena i `www`) | `185.253.212.22` |
| MX | `10 blackhole.aftermarket.pl` |
| TXT (SPF) | `v=spf1 mx -all` |
| `_dmarc` | `v=DMARC1; p=reject; adkim=s; aspf=s` |

Skutki: dziś domena nie odbiera poczty, a każda wiadomość wysłana „z @kasiadent.pl” zostałaby odrzucona. Dwie drogi (decyzja właściciela):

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

- Kopie: automatyczne kopie Hostido (retencja do potwierdzenia, `docs/HOSTIDO_ZAPYTANIE_KOPIE.md`); lokalnie zatwierdzone wydanie z manifestem i kod w Git; `~/wydania` na serwerze. Konfiguracji z hasłem nie kopiujemy poza serwer.
- Dzienniki: aplikacja 30 dni (bez danych osobowych); logi hostingu – retencja do potwierdzenia.
- Monitoring: `docs/MONITORING_PLAN.md`.

## 6. Co da się zrobić jednym etapem po zgodzie, a co wymaga właściciela

| Claude może wykonać (po zgodzie, przez SSH) | Tylko właściciel (panel, rejestrator, hasła) |
|---|---|
| PR z połączeniem i poleceniami aplikacji, konfiguracji i crona | dodanie domen do konta Hostido |
| rozpoznanie tylko do odczytu (ścieżki, PHP, uprawnienia) | zmiany DNS / NS w AfterMarket |
| wdrożenie strony, aplikacji, inicjalizacja bazy, cron | certyfikaty w panelu (jeśli nie ma ich automatycznie) |
| konfiguracja z losowanym kluczem, bez hasła | utworzenie skrzynek i przekierowania, wpisanie haseł |
| `porownaj`, `kontrola-prod.py`, kontrole 404 i crona | umowa powierzenia w panelu, filtr w Gmailu |
| test formularza (za zgodą na wysłanie) | załadowanie klucza SSH, konta Search Console i Bing |

## 7. Próby narzędzi

```bash
KD_PYTHON=<python> bash wydanie/prod/test-wdroz-prod.sh <wydanie-w-trybie> <pełne-wydanie> <nowy-katalog>
```

Atrapa obejmuje: poprawne wdrożenie, przerwane przesyłanie i zamianę (w tym sygnał i `kill -9`), nieprawidłowy manifest, brakujący, nadmiarowy i zmieniony plik, brak dostępu, brak katalogu domeny, nieudaną kontrolę bezpieczeństwa, pełne strony O mnie, niezatwierdzone wydanie, wycofanie, naruszoną kopię, błąd przywracania i ponowienie po przerwaniu. Ograniczenia atrapy: Windows nie odwzorowuje uprawnień POSIX ani wielkości liter w nazwach; LiteSpeed zastępuje Apache.
