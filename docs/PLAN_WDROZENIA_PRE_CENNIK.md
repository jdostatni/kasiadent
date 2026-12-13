# Wdrożenie cennika (D-306) na `/pre/` – plan (2026-12-13)

**Status: przygotowany, niewykonany.** Wymaga osobnej zgody właściciela; ten dokument jej nie zastępuje. Nie obejmuje produkcji, `/test/`, poczty, DNS, aplikacji PHP ani crona.

## Zakres

Wariant `kasiadent-witryna/cennik-final-20261213/pre`: 115 plików, sitemap 32. Względem obecnego `/pre/` (`pre-mapa-20261213-a`) zmieniają się tylko `cennik.html` i `en/pricing.html`. Suma SHA-256 `manifest.sha256`: `91414beea679047f1f21b678eb977f3717680e63e14de18422230b01a1109fab`.

## Warunki

1. Zgoda na wdrożenie; PR z D-306 scalony; `main` = `origin/main`.
2. Klucz SSH w agencie (alias `hostido`); hasło do `/pre/` właściciel wpisuje w ukrytym terminalu (D-265).

## Polecenia (PowerShell, katalog `C:\Kuguar\Strona\kasiadent`)

```powershell
$bash='C:\Program Files\Git\bin\bash.exe'; $py='C:\Kuguar\Strona\kasiadent-narzedzia\venv-pillow\Scripts\python.exe'; $war='C:/Kuguar/Strona/kasiadent-witryna/cennik-final-20261213/pre'; $pelne='C:/Kuguar/Strona/kasiadent-witryna/cennik-final-20261213/opt-1'; $env:KD_PHP_CLI='/opt/alt/php83/usr/bin/php'; $env:PYTHONIOENCODING='utf-8'
```

### 1. Kontrola lokalna

```powershell
(Get-FileHash "$war/manifest.sha256" -Algorithm SHA256).Hash.ToLower()
```

```powershell
& $py wydanie\wykluczenie_nazwiska.py blokada "$war/pre"
```

### 2. Kontrola serwera (tylko odczyt)

```powershell
& $bash wydanie/pre/wdroz-pre.sh rozpoznanie
```

```powershell
& $bash wydanie/pre/wdroz-pre.sh diagnoza
```

```powershell
& $bash wydanie/pre/wdroz-pre.sh lista
```

Sumy plików `/pre/` na serwerze muszą być zgodne z `pre-mapa-20261213-a/manifest.sha256` (115 plików), bez hasła `401`. Niezgodność = przerwać i zgłosić. Zapisać odcisk `/test/`.

### 3. Wdrożenie

```powershell
& $bash wydanie/pre/wdroz-pre.sh strona $war
```

Zapisać nazwę zastąpionej wersji (`pre-poprzednie-…`).

### 4. Kontrola po wdrożeniu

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
& $bash wydanie/pre/wdroz-pre.sh diagnoza
```

Manifest: sumy `/pre/` = manifest wariantu (115 plików); różnica wobec stanu sprzed wdrożenia dokładnie w 2 plikach. Ręcznie, z hasłem: `/pre/cennik` i `/pre/en/pricing` – 42 pozycje, znieczulenie 50, bonding „za punkt” / „per point”, także na prawdziwym telefonie.

## Wycofanie

```powershell
& $bash wydanie/pre/wdroz-pre.sh wycofaj <pre-poprzednie-z-tego-wdrozenia>
```

Poprzednia wersja jest w trybie wykluczenia i ma stary cennik; po wycofaniu sprawdzić `401` bez hasła i sumy zgodne z `pre-mapa-20261213-a`. Nie wycofywać do `pre-poprzednie-20261212-180909` (pełne strony O mnie). Wyciek treści lub błąd ochrony hasłem: `wylacz`.

Wycofanie zmian lokalnych (źródło i zatwierdzone prototypy) to osobna czynność: odwrócenie zmiany w `content/` i `aktualizuj-cennik.py --przywroc`.
