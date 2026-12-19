# Wdrożenie wydania z „Wykluczeniem nazwiska” na `/pre/` – plan wykonawczy (2026-12-12)

**Status: wykonany na `/pre/` 2026-12-12 za zgodą właściciela (wyniki: pkt 7).** Kolejne uruchomienie wymaga osobnej zgody; ten dokument jej nie zastępuje. Nie obejmuje produkcji, `/test/`, poczty ani DNS.

## 1. Co się zmienia

| | Teraz na `/pre/` (ostatni znany stan) | Po wdrożeniu |
|---|---|---|
| Wydanie | pełne PL + EN (`pre-20261208-en-e`) | `pre-wn-20261212-a` z `wykluczenie-20261212-d` |
| Pliki | 141 | 115 |
| Adresy w sitemap | 34 | 32 |
| `/o-mnie`, `/en/about` | pełne biogramy i fotografie | strony tymczasowe (`noindex, follow`) |
| Znika | – | 24 fotografie, `o-mnie.css`, `galeria.js` |

Względem obecnego wydania zmieniają się tylko `o-mnie.html`, `en/about.html`, `sitemap.xml` i wymienione pliki usuwane. Pliki PHP, `.htaccess` (hasło, `noindex`) i pozostałe strony są identyczne.

Suma SHA-256 pliku `pre-wn-20261212-a/manifest.sha256`: `c516879fb8a11c2196d935e86175fbb18b844d81b0be13c279d9799b1c2dcffc`.

**Czego wdrożenie nie dotyka:** `/test/`, aplikacji `kasiadent-pre` (kod, konfiguracja, baza limitów, dziennik), crona, ustawień SMTP. Nie uruchamia się poleceń `aplikacja`, `konfiguracja`, `cron-*` ani `diagnostyka-*`.

## 2. Zasady bezpieczeństwa

- **Nie ma powrotu do pełnej wersji.** Skrypt zablokuje `wycofaj` na obecne wydanie, dopóki obowiązuje tryb (D-303). Nie należy tego obchodzić.
- **Przy pierwszym wdrożeniu nieudana kontrola hasła wyłącza `/pre/`**, bo poprzedniej, pełnej wersji nie wolno przywrócić. `/pre/` pozostaje niedostępne do ponownego wdrożenia.
- Poprzednia wersja nie jest usuwana. Trafia do `~/wydania/`, poza katalog WWW.
- Blokada chroni przed **przypadkowym** wdrożeniem pełnych stron. Nie jest ochroną przed osobą z pełnym dostępem do serwera lub repozytorium ani przed ręcznym wgraniem plików przez FTP lub panel.
- Hasło do `/pre/` wpisuje wyłącznie właściciel, w ukrytym polu (D-265).

## 3. Warunki przed startem

1. Zgoda właściciela na wdrożenie.
2. Lokalny `main` równy `origin/main`, z poleceniem `wylacz` i plikiem `kontrola-wykluczenia.py`.
3. Klucz SSH załadowany do agenta przez właściciela (alias `hostido`).
4. Właściciel zna hasło do `/pre/` i ma czas na wpisanie go przy trzech kontrolach.

## 4. Polecenia (PowerShell, katalog `C:\Kuguar\Strona\kasiadent`)

Zmienne dla całej sesji:

```powershell
$bash='C:\Program Files\Git\bin\bash.exe'; $py='C:\Kuguar\Strona\kasiadent-narzedzia\venv-pillow\Scripts\python.exe'; $war='C:/Kuguar/Strona/kasiadent-witryna/pre-wn-20261212-a'; $pelne='C:/Kuguar/Strona/kasiadent-witryna/produkcja-opt-20261212-a'; $env:KD_PHP_CLI='/opt/alt/php83/usr/bin/php'; $env:PYTHONIOENCODING='utf-8'
```

### 4.1. Kontrola lokalna

```powershell
git fetch; git status --short --branch; git log -1 --format=%h origin/main
```

```powershell
(Get-FileHash "$war/manifest.sha256" -Algorithm SHA256).Hash.ToLower()
```

```powershell
& $py wydanie\wykluczenie_nazwiska.py blokada "$war/pre"
```

Warunki: `main` bez różnic, suma jak w pkt 1, `OK: wolno publikować`. Jeżeli wariantu nie ma albo suma jest inna, buduje się nowy (`wykluczenie_nazwiska.py buduj`, potem `przedprodukcja.py`) i porównuje manifesty.

### 4.2. Kontrola serwera przed wdrożeniem (tylko odczyt)

```powershell
& $bash wydanie/pre/wdroz-pre.sh rozpoznanie
```

```powershell
& $bash wydanie/pre/wdroz-pre.sh diagnoza
```

```powershell
& $bash wydanie/pre/wdroz-pre.sh lista
```

```powershell
curl.exe -s -o NUL -w "%{http_code}" https://host126812.xce.pl/pre/
```

Zapisać wynik `diagnoza`. Warunki kontynuacji:

- `/pre/` istnieje, a bez hasła zwraca `401`;
- plik haseł istnieje, konfiguracja ma `wysylka_zablokowana=true`, jeden wpis crona;
- zapisany odcisk `/test/`;
- w `public_html` domeny nie ma kopii ani katalogów z dawnymi stronami O mnie poza `/pre/` i `/test/`. Nieznany katalog = przerwać i zgłosić.

### 4.3. Wdrożenie

```powershell
& $bash wydanie/pre/wdroz-pre.sh strona $war
```

Oczekiwane: `rozpakowano i sprawdzono: 115 plików`, `zastapiona=pre-poprzednie-…`, `wdrożone do /pre/; bez hasła: 401`. Zapisać nazwę zastąpionej wersji. Bez opcji `--bez-php`: punkty wejścia formularza zostają jak dotąd.

### 4.4. Kontrola po wdrożeniu

```powershell
& $py wydanie\pre\kontrola-wykluczenia.py $war $pelne
```

```powershell
& $py wydanie\pre\kontrola-pre.py $war
```

```powershell
& $py wydanie\pre\kontrola-bez-hasla.py $war
```

```powershell
curl.exe -s -i -u kasiadent https://host126812.xce.pl/pre/kontakt-wyslij.php
```

```powershell
& $bash wydanie/pre/wdroz-pre.sh diagnoza
```

| Kontrola | Zakres | Warunek zaliczenia |
|---|---|---|
| `kontrola-wykluczenia` | strony tymczasowe PL i EN, `noindex`, sitemap, 26 wycofanych adresów, nazwisko we wszystkich plikach | `WYNIK: OK` |
| `kontrola-pre` | autoryzacja, HTTPS, wszystkie pliki, nagłówki, cache, przekierowania, 404 PL i EN | 0 błędów |
| `kontrola-bez-hasla` (po dwóch poprzednich, na zapełnionym cache) | brak treści bez hasła | `WYNIK: OK` |
| `curl` | PHP jest wykonywane | `405`, brak kodu źródłowego `<?php` |
| `diagnoza` | `/test/`, cron, konfiguracja | jak przed wdrożeniem |

Kontrola formularza (`kontrola-pre.py --php`) zapisuje testowe zdarzenie w bazie limitów. Nie jest potrzebna, bo aplikacja i pliki PHP się nie zmieniają.

Ręcznie: `/pre/o-mnie` i `/pre/en/about` na telefonie i komputerze.

## 5. Awarie i odzyskiwanie

| Objaw | Stan `/pre/` | Działanie |
|---|---|---|
| `STOP` przed wysyłką (blokada, manifest, brak SSH) | bez zmian | usunąć przyczynę, powtórzyć 4.3 |
| `STOP` przy rozpakowaniu na serwerze | bez zmian | odczytać komunikat; katalog `pre-nowe-…` zostaje w `~/wydania` |
| `AWARIA: bez hasła HTTP …`, potem `wyłączam /pre/` | wyłączone | `diagnoza` (plik haseł, uprawnienia), powtórzyć 4.3. Druga awaria: zostawić wyłączone i zgłosić |
| Zerwane połączenie w trakcie | nieznany | sprawdzić `curl` bez hasła i `diagnoza`. Brak `/pre/` → powtórzyć 4.3. Kod inny niż `401` przy istniejącym `/pre/` → `wylacz` |
| Błąd w kontroli po wdrożeniu (hasło działa) | nowe wydanie | ocenić błąd. Wyciek treści lub nazwiska → `wylacz`, poprawić, wdrożyć od nowa |

Awaryjne wyłączenie:

```powershell
& $bash wydanie/pre/wdroz-pre.sh wylacz
```

Po wyłączeniu `curl` powinien zwrócić `404`, a `diagnoza` pokazać `/pre/: brak`. Odzyskanie to ponowne 4.3 z tym samym wariantem. `wycofaj` wolno stosować tylko do wersji w trybie wykluczenia, czyli dopiero od drugiego takiego wdrożenia.

## 6. Ograniczenia po wdrożeniu

- Przeglądarka, która wcześniej otwierała `/pre/o-mnie`, może przez maksymalnie 7 dni trzymać stare fotografie we własnej pamięci podręcznej. Serwer ich już nie udostępnia.
- `/test/` (za hasłem) nadal zawiera pełne strony O mnie. Zmiana wymaga osobnego zadania.
- Pełne wersje pozostają w `~/wydania/` na serwerze, poza katalogiem WWW.
- Próby były lokalne (atrapa serwera i Apache). Zachowanie LiteSpeed sprawdzą dopiero kontrole z pkt 4.

## 7. Wykonanie (2026-12-12, `main` = `4f453b3`)

Wdrożono `pre-wn-20261212-a` (godz. 18:09). Zastąpiona pełna wersja: `~/wydania/pre-poprzednie-20261212-180909`. Wyłączenie awaryjne i ponowienie nie były potrzebne.

**Na Hostido (LiteSpeed):**

| Kontrola | Wynik |
|---|---|
| Przed wdrożeniem: `/pre/` a `pre-20261208-en-e` | bajtowo zgodne (141 plików); ochrona, uprawnienia i konfiguracja zgodne z zapisami |
| Po wdrożeniu: pliki na serwerze a manifest wariantu | bajtowo zgodne (115 plików) |
| `kontrola-wykluczenia.py` | OK, 196 zapytań |
| `kontrola-pre.py` | 33/33 |
| `kontrola-bez-hasla.py` | 936 zapytań bez hasła: 690 × 401, 234 × 301 w obrębie `/pre/`, 12 × 403 – żadnej treści witryny |
| Odnośniki i zasoby z 36 stron | 101 adresów, wszystkie 200; przełączniki PL/EN wzajemne |
| PHP | znacznik 200, `kontakt-wyslij.php` GET 405, bez kodu źródłowego, bez hasła 401 |
| `/test/` | odcisk treści i metadanych identyczny przed i po |
| Aplikacja, konfiguracja, crontab, uprawnienia | identyczne; wysyłka nadal zablokowana |
| Baza limitów | 0 wpisów przed i po; zmieniają się tylko znaczniki czasu pracy crona |

Kontrola PHP dopisała jeden wiersz `metoda` do dziennika technicznego (bez danych osobowych). Odpowiedź `/pre/en/404.html` → 200 tuż po obsłużeniu 404 to znane odstępstwo D-299.

**Nie sprawdzano na Hostido:** wysyłki formularza, próby `wycofaj` do pełnej wersji (blokada sprawdzona na atrapie), wyglądu w przeglądarce.
