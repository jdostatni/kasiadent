# Podmiana cennika (D-306) na `/pre/` – plan (2026-12-13)

**Status: wykonany 2026-12-13, 20:10:40** (zgoda właściciela w zadaniu zamknięcia cennika). Wyniki: punkt „Wynik wdrożenia”. Nie obejmował produkcji, `/test/`, poczty, DNS, aplikacji PHP, crona ani polityk prywatności.

## Zakres

Wariant `kasiadent-witryna/cennik-main-a0f008b/pre` (zbudowany z `main` `a0f008b`): 115 plików, sitemap 32, tryb „Wykluczenie nazwiska” (D-303), mapa na Kontakcie PL i EN (D-304, D-305), ochrona Basic Auth. Względem wdrożonego `pre-mapa-20261213-a` zmieniają się **tylko `cennik.html` i `en/pricing.html`**. Suma SHA-256 `manifest.sha256`: `91414beea679047f1f21b678eb977f3717680e63e14de18422230b01a1109fab`.

## Warunki

1. Zgoda właściciela na wdrożenie.
2. `main` = `origin/main`; `content/` i `wydanie/` bez lokalnych zmian.
3. Klucz SSH w agencie (alias `hostido`); hasło do `/pre/` właściciel wpisuje wyłącznie w ukrytym terminalu (D-265).

## Polecenia (PowerShell, katalog `C:\Kuguar\Strona\kasiadent`)

```powershell
$bash='C:\Program Files\Git\bin\bash.exe'; $py='C:\Kuguar\Strona\kasiadent-narzedzia\venv-pillow\Scripts\python.exe'; $war='C:/Kuguar/Strona/kasiadent-witryna/cennik-main-a0f008b/pre'; $pelne='C:/Kuguar/Strona/kasiadent-witryna/cennik-main-a0f008b/opt'; $obecny='C:/Kuguar/Strona/kasiadent-witryna/pre-mapa-20261213-a'; $ssh='/c/Windows/System32/OpenSSH/ssh.exe -o BatchMode=yes -o ConnectTimeout=30 hostido'; $sumy='cd domains/host126812.xce.pl/public_html/pre && { cat; find . -type f -exec sha256sum {} +; find . -type l; } | tr -d [*] | tr -s [:blank:] | sed s,[.]/,, | LC_ALL=C sort | uniq -u | { ! grep . ; } && echo ZGODNE'; $env:KD_PHP_CLI='/opt/alt/php83/usr/bin/php'; $env:PYTHONIOENCODING='utf-8'
```

### 1. Kontrola lokalna

```powershell
(Get-FileHash "$war/manifest.sha256" -Algorithm SHA256).Hash.ToLower()
```

```powershell
& $py wydanie\wykluczenie_nazwiska.py blokada "$war/pre"
```

### 2. Stan przed wdrożeniem (tylko odczyt)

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
& $bash -c "test -s '$obecny/manifest.sha256' && tr -d '\r' < '$obecny/manifest.sha256' | $ssh '$sumy'"; "kod=$LASTEXITCODE"
```

```powershell
curl.exe -s -o NUL -w "%{http_code}" https://host126812.xce.pl/pre/
```

Kontrola sum używa tego samego klienta SSH co `wdroz-pre.sh` (Windows OpenSSH z agentem; `ssh` z Git Bash agenta nie widzi). Porównuje pełną listę plików z manifestem: wypisuje każdy wiersz obecny tylko po jednej stronie (zmieniony, brakujący, nadmiarowy, dowiązanie) i kończy się kodem 1; błąd połączenia daje kod 255, a brak lub pusty manifest – kod 1 bez `ZGODNE`. W poleceniu nie ma ukośników wstecznych po stronie serwera: w drodze z PowerShella do Git Bash `\\` zamienia się w `\`.

Warunki: `ZGODNE` i `kod=0`, bez hasła `401`. Zapisać wynik `diagnoza` (odcisk `/test/`, cron, konfiguracja). Niezgodność = przerwać i zgłosić.

### 3. Wdrożenie

```powershell
& $bash wydanie/pre/wdroz-pre.sh strona $war
```

Skrypt sprawdza manifest i blokadę, rozpakowuje obok, podmienia katalog i kontroluje `401` (przy błędzie sam wycofuje). **Kopia poprzedniego wydania** zostaje poza katalogiem WWW jako `~/wydania/pre-poprzednie-…` – zapisać nazwę. Drugą kopią jest lokalny `pre-mapa-20261213-a`.

### 4. Kontrola po wdrożeniu

```powershell
& $bash -c "test -s '$war/manifest.sha256' && tr -d '\r' < '$war/manifest.sha256' | $ssh '$sumy'"; "kod=$LASTEXITCODE"
```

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
curl.exe -s -D - -o NUL -u kasiadent https://host126812.xce.pl/pre/kontakt
```

```powershell
curl.exe -s -D - -o NUL -u kasiadent https://host126812.xce.pl/pre/cennik
```

```powershell
& $bash wydanie/pre/wdroz-pre.sh diagnoza
```

| Kontrola | Warunek zaliczenia |
|---|---|
| sumy `/pre/` | `ZGODNE`, `kod=0` (115 plików jak w manifeście, bez nadmiarowych) |
| `kontrola-wykluczenia` | `WYNIK: OK` (strony tymczasowe, sitemap, wycofane adresy i fotografie, nazwisko) |
| `kontrola-pre` | 0 błędów (autoryzacja, HTTPS, pliki, nagłówki, przekierowania, 404) |
| `kontrola-bez-hasla` | żadnej treści bez hasła |
| CSP | jedna polityka na stronę; `/pre/kontakt` i `/pre/en/contact`: `frame-src https://www.google.com`, `/pre/cennik`: `frame-src 'none'` |
| `diagnoza` | `/test/`, cron, konfiguracja jak przed wdrożeniem |

Ręcznie, z hasłem (komputer i prawdziwy telefon): `/pre/cennik` i `/pre/en/pricing` – 42 pozycje, znieczulenie 50, bonding „za punkt” / „per point”; `/pre/kontakt` i `/pre/en/contact` – mapa z wizytówką i przycisk trasy; `/pre/o-mnie` i `/pre/en/about` – strony tymczasowe.

`kontakt-wyslij.php` z hasłem nie wywoływać (dopisuje wiersz do dziennika).

## Wycofanie (wyłącznie do wersji z wykluczeniem)

Do kopii z tego wdrożenia (stan `pre-mapa-20261213-a`: tryb „wykluczenie”, mapa, stary cennik):

```powershell
& $bash wydanie/pre/wdroz-pre.sh wycofaj <pre-poprzednie-z-tego-wdrozenia>
```

Gdyby kopii na serwerze nie dało się użyć, ponownie wdrożyć lokalny wariant:

```powershell
& $bash wydanie/pre/wdroz-pre.sh strona $obecny
```

Po wycofaniu: `401` bez hasła i sumy zgodne z `$obecny/manifest.sha256` (polecenie z pkt 2). **Nie wycofywać do `pre-poprzednie-20261212-180909`** ani innej wersji sprzed trybu wykluczenia (pełne strony O mnie). Wyciek treści lub błąd ochrony hasłem:

```powershell
& $bash wydanie/pre/wdroz-pre.sh wylacz
```

Wycofanie zmian lokalnych (źródło i zatwierdzone prototypy) to osobna czynność: odwrócenie zmiany w `content/` i `aktualizuj-cennik.py --przywroc <manifest>`.

## Wynik wdrożenia (2026-12-13)

| Dane | Wartość |
|---|---|
| Wydanie | `cennik-main-a0f008b` (`kasiadent-witryna/cennik-main-a0f008b/pre`), źródło `a0f008b`; `main` w chwili wdrożenia `5d49fd5` (różni się od źródła tylko plikami w `docs/`) |
| Manifest | `91414beea679047f1f21b678eb977f3717680e63e14de18422230b01a1109fab`, 115 plików |
| Godzina | 20:10:40; bez hasła `401` |
| Kopia poprzedniego wydania | `~/wydania/pre-poprzednie-20261213-201038` (stan `pre-mapa-20261213-a`; sumy zgodne z jego manifestem) |
| Wycofanie | nie było potrzebne |

| Kontrola | Wynik |
|---|---|
| Przed wdrożeniem: sumy, pliki, `401`, HTTPS, CSP, `/test/`, cron, miejsce | sumy zgodne z `pre-mapa-20261213-a`; zgodnie z oczekiwaniem |
| Sumy po wdrożeniu (pełna lista w obu kierunkach) | `ZGODNE`, `kod=0`; względem poprzedniego wydania 2 pliki (`cennik.html`, `en/pricing.html`) |
| `kontrola-wykluczenia` | 196 zapytań, OK |
| `kontrola-pre` | 32/0 |
| `kontrola-bez-hasla` | 936 zapytań, brak treści bez hasła (301 → HTTPS, 401, 403) |
| Strony, CSP, odnośniki | 36 stron 200; jedna polityka CSP na stronę (Kontakt PL i EN `frame-src https://www.google.com`, pozostałe 36, w tym 404, `'none'`); 101 adresów 200; ramka tylko na Kontakcie; `noindex, nofollow`; sitemap 32, jak w wydaniu |
| Cennik z serwera | PL i EN 42/42 jak w `content/`; 24 zmienione, 17 bez zmian, 1 nowa; bez dopisku o doliczaniu znieczulenia |
| Cennik w przeglądarce (Edge; 390, 768, 1440, 1920) | 70/70: bez błędów konsoli i sieci, bez przewijania poziomego, kwoty w jednym wierszu, kolumny wyrównane, kotwice, menu mobilne, przełącznik języka; axe bez naruszeń (390 i 1440); nagłówki, tabele i style jak w zatwierdzonym prototypie |
| Mapa, pozostałe strony, nawigacja | 160/160 |
| Po kontrolach: `/test/`, cron, aplikacja PHP, konfiguracja, dziennik | bez zmian (zmienia się tylko znacznik czasu bazy limitów – cron) |

Nie sprawdzono: prawdziwego telefonu (tylko emulacja), Safari, Firefoksa, ręcznego przeglądu przez właściciela. `kontakt-wyslij.php` z hasłem nie wywoływano.
