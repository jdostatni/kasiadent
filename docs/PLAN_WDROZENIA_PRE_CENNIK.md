# Podmiana cennika (D-306) na `/pre/` – plan (2026-12-13)

**Status: przygotowany, niewykonany.** Wymaga osobnej zgody właściciela; ten dokument jej nie zastępuje. Nie obejmuje produkcji, `/test/`, poczty, DNS, aplikacji PHP, crona ani polityk prywatności.

## Zakres

Wariant `kasiadent-witryna/cennik-main-a0f008b/pre` (zbudowany z `main` `a0f008b`): 115 plików, sitemap 32, tryb „Wykluczenie nazwiska” (D-303), mapa na Kontakcie PL i EN (D-304, D-305), ochrona Basic Auth. Względem wdrożonego `pre-mapa-20261213-a` zmieniają się **tylko `cennik.html` i `en/pricing.html`**. Suma SHA-256 `manifest.sha256`: `91414beea679047f1f21b678eb977f3717680e63e14de18422230b01a1109fab`.

## Warunki

1. Zgoda właściciela na wdrożenie.
2. `main` = `origin/main`; `content/` i `wydanie/` bez lokalnych zmian.
3. Klucz SSH w agencie (alias `hostido`); hasło do `/pre/` właściciel wpisuje wyłącznie w ukrytym terminalu (D-265).

## Polecenia (PowerShell, katalog `C:\Kuguar\Strona\kasiadent`)

```powershell
$bash='C:\Program Files\Git\bin\bash.exe'; $py='C:\Kuguar\Strona\kasiadent-narzedzia\venv-pillow\Scripts\python.exe'; $war='C:/Kuguar/Strona/kasiadent-witryna/cennik-main-a0f008b/pre'; $pelne='C:/Kuguar/Strona/kasiadent-witryna/cennik-main-a0f008b/opt'; $obecny='C:/Kuguar/Strona/kasiadent-witryna/pre-mapa-20261213-a'; $zdalny='domains/host126812.xce.pl/public_html/pre'; $env:KD_PHP_CLI='/opt/alt/php83/usr/bin/php'; $env:PYTHONIOENCODING='utf-8'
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
& $bash -c "tr -d '\r' < '$obecny/manifest.sha256' | ssh hostido 'cd $zdalny && sha256sum -c --quiet - && find . -type f | wc -l'"
```

```powershell
curl.exe -s -o NUL -w "%{http_code}" https://host126812.xce.pl/pre/
```

Warunki: sumy bez błędów i 115 plików, bez hasła `401`. Zapisać wynik `diagnoza` (odcisk `/test/`, cron, konfiguracja). Niezgodność = przerwać i zgłosić.

### 3. Wdrożenie

```powershell
& $bash wydanie/pre/wdroz-pre.sh strona $war
```

Skrypt sprawdza manifest i blokadę, rozpakowuje obok, podmienia katalog i kontroluje `401` (przy błędzie sam wycofuje). **Kopia poprzedniego wydania** zostaje poza katalogiem WWW jako `~/wydania/pre-poprzednie-…` – zapisać nazwę. Drugą kopią jest lokalny `pre-mapa-20261213-a`.

### 4. Kontrola po wdrożeniu

```powershell
& $bash -c "tr -d '\r' < '$war/manifest.sha256' | ssh hostido 'cd $zdalny && sha256sum -c --quiet - && find . -type f | wc -l'"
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
| sumy `/pre/` | manifest wariantu bez błędów, 115 plików |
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
