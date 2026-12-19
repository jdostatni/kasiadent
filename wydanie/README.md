# Optymalizacja przedpublikacyjna wydania

Krok po generatorze `buduj-witryne-produkcja.py` (poza repozytorium). Czyta gotowy `public_html` i zapisuje **nowy** katalog; wejścia, źródeł strony i blokad (D-154/D-259) nie zmienia.

```powershell
C:\Kuguar\Strona\kasiadent-narzedzia\venv-pillow\Scripts\python.exe wydanie\optymalizuj.py <kandydat>\public_html <nowy-katalog>
```

Wynik: `public_html/`, `manifest.sha256`, `raport.json` oraz zastąpione pliki TTF obok (poza `public_html`).

| Krok | Opis |
|---|---|
| Czcionki | TTF → WOFF2; podzbiór: łaciński podstawowy i rozszerzony, interpunkcja, waluty, strzałki, symbole. Osie zmienne, funkcje OpenType i hinting zachowane. Skrypt przerywa, gdy w witrynie jest znak pominięty w podzbiorze. |
| Licencja czcionek | Podzbiór to wersja zmodyfikowana (SIL OFL 1.1), a „Source” jest nazwą zastrzeżoną, dlatego nazwy wewnętrzne plików to „KD Sans 3” i „KD Serif 4”. Nazwy w CSS bez zmian. Prawa autorskie i teksty licencji zachowane, `OFL-MODYFIKACJE.txt` dodany. |
| HERO | Warianty 640, 960, 1280, 1920 i 2560 px (WebP q=82) oraz oryginał 4096 px; `srcset`/`sizes`. Ten sam kadr i proporcje. |
| Pasek CTA | `<div class="cta-bar">` → `<nav class="cta-bar" aria-label="Umów wizytę">`. |
| Komentarze | Usuwane z HTML, CSS, JS (parser, porównanie drzewa składni), SVG, PHP (tokenizer), `robots.txt`, `.htaccess`. |
| `.htaccess` | CSP, `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options`, `Cache-Control`, kompresja `mod_deflate`. **Bez HSTS** – po potwierdzeniu HTTPS na hostingu. |

Znaki spoza podzbioru (np. cyrylica wpisana w formularzu) wyświetlą się czcionką systemową.

Po każdej zmianie arkusza `d/style.css` (układ hero) sprawdź wartość `HERO_SIZES`.

## Tryb „Wykluczenie nazwiska” (D-303)

```powershell
C:\Kuguar\Strona\kasiadent-narzedzia\venv-pillow\Scripts\python.exe wydanie\wykluczenie_nazwiska.py buduj <wynik-optymalizacji> <nowy-katalog>
```

Dopóki `tryb-wydania.txt` nie wskazuje decyzji kończącej tryb, `przedprodukcja.py` i `pre/wdroz-pre.sh` odrzucają wydanie z pełnymi stronami O mnie, także przy wycofaniu. Kontrola dowolnego katalogu: `wykluczenie_nazwiska.py blokada <katalog>` (kod 2 = nie publikować). Każdy nowy skrypt wdrożeniowy musi wywoływać tę kontrolę. Kontrola kompletności i SEO gotowego wydania: `python wydanie\kontrola_wydania.py <public_html>`. Projekt wdrożenia produkcyjnego (tylko atrapa): `wydanie/prod/`. Opis: `docs/WYKLUCZENIE_NAZWISKA.md`.

## Testy

```powershell
C:\Kuguar\Strona\kasiadent-narzedzia\venv-pillow\Scripts\python.exe -m unittest discover -s wydanie
```

Testy na prawdziwym wydaniu: `KD_WYDANIE=<pełny-wynik-optymalizacji>`.

Narzędzia już zainstalowane w `kasiadent-narzedzia/` (bez nowych instalacji): Pillow, biblioteka fontTools z `venv/Lib/site-packages` (samo środowisko `venv` nie działa – brak Pythona 3.10), Node (Brotli, `oxc-parser`), PHP.

## Środowisko przedprodukcyjne /pre/ (D-297)

```powershell
C:\Kuguar\Strona\kasiadent-narzedzia\venv-pillow\Scripts\python.exe wydanie\przedprodukcja.py <wydanie-w-obowiązującym-trybie>\public_html <nowy-katalog>
```

Wariant: podkatalog `/pre/`, hasło (Basic Auth), `X-Robots-Tag: noindex`, przekierowanie tylko na HTTPS, `SetEnv KD_KORZEN`; zmienia wyłącznie `.htaccess`, `404.html` i `kontakt.html` (ścieżki od katalogu głównego). Reszta identyczna z wynikiem optymalizacji.

- `pre/wdroz-pre.sh` (Git Bash, klucz SSH w agencie): polecenia `rozpoznanie`, `strona`, `wycofaj`, `wylacz` (awaryjne wyłączenie `/pre/`), `aplikacja`, `konfiguracja`, `cron-wlacz|cron-wylacz|cron-przelacz`, `status`, `diagnoza`, `diagnostyka-wlacz|diagnostyka-wylacz`, `lista`. Logikę serwerową wykonuje `pre/pre-serwer.sh` (przesyłany przez SSH na standardowe wejście): strażnicy ścieżek i dowiązań, kontrola sum i kompletności, podmiana z przywróceniem, odcisk `/test/`. Niczego nie usuwa; `/test/` jest tylko odczytywany.
- `pre/test-wdroz-pre.sh`: lokalna próba wszystkich poleceń z udawanym katalogiem domowym i crontabem, z wstrzykniętymi awariami (`KD_PYTHON=… KD_PHP_CLI=… bash wydanie/pre/test-wdroz-pre.sh <wydanie-w-obowiązującym-trybie>/public_html <nowy-katalog>`).
- `pre/kontrola-pre.py <wariant> [--php] [--diagnostyka]`: kontrola przez HTTPS (hasło: `KD_PRE_HASLO` albo pytanie w terminalu); sprawdza też, czy PHP nie jest serwowany jako źródło.
- `pre/kontrola-bez-hasla.py <wariant>`: bez hasła – żaden plik ani adres `/pre/` (także zapytania warunkowe, Range, błędne hasło) nie może zwrócić treści; uruchamiać także po kontroli z hasłem (zapełniony cache).
- `pre/kontrola-wykluczenia.py <wariant> <pełne-wydanie>`: po wdrożeniu w trybie „Wykluczenie nazwiska” – strony tymczasowe, sitemap, wycofane adresy, nazwisko. Plan wdrożenia: `docs/archiwum/PLAN_WDROZENIA_PRE_WYKLUCZENIE.md`.
- `pre/kd-diagnostyka.php`: tymczasowa diagnostyka PHP/LiteSpeed (tylko wartości logiczne i wersje), włączana i wyłączana przez `wdroz-pre.sh`.
- `pre/konfiguracja-pre.wzor.php`: konfiguracja środowiska testowego bez sekretów; `smtp.zablokowana => true` (żadne połączenie SMTP) i adresy `.invalid`, więc żadna wiadomość nie wychodzi.

Przegląd bezpieczeństwa: `docs/archiwum/AUDYT_PRE_BEZPIECZENSTWO.md`.

Plan i stan: `docs/archiwum/PLAN_PREPRODUKCJA_HOSTIDO.md`.
