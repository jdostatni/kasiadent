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

## Testy

```powershell
C:\Kuguar\Strona\kasiadent-narzedzia\venv-pillow\Scripts\python.exe -m unittest discover -s wydanie
```

Narzędzia już zainstalowane w `kasiadent-narzedzia/` (bez nowych instalacji): Pillow, biblioteka fontTools z `venv/Lib/site-packages` (samo środowisko `venv` nie działa – brak Pythona 3.10), Node (Brotli, `oxc-parser`), PHP.
