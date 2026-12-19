# Wzorzec Bloga i Pierwszej wizyty PL

Dokument uzupełnia decyzje D-190–D-195 w `docs/DECISIONS.md` (przy rozbieżności obowiązuje rejestr). Wspólne elementy i układ treści: `docs/WZORZEC_PODSTRON_USLUG.md`. Status (29.11.2026): **prototypy zaakceptowane i zintegrowane** (BP1–BP3); strony **nie są gotowe do publikacji** (pkt 7).

## 1. Źródła treści (D-192)
| Plik | Zawartość |
|---|---|
| `content/blog_pl.md` | metaTitle, metaDescription; H1 „Blog”; jeden akapit wprowadzenia |
| `content/blog-<slug>_pl.md` | front matter artykułu + treść (H1 = `title`) |
| `content/pierwsza-wizyta_pl.md` | metaTitle, metaDescription; treść |

Front matter artykułu (wartości w cudzysłowie): `title`, `slug` (`/blog/<slug>`, zgodny z nazwą pliku i mapą URL), `metaTitle` (zakończony „| dr KASIA DENT”), `metaDescription` (50–160 znaków; także opis karty), `author: "dr KASIA DENT"`, `datePublished` (`""` do faktycznej publikacji, potem RRRR-MM-DD), `dateModified` (tylko przy rzeczywistej aktualizacji), `kolejnosc` (wymagana bez daty publikacji), `zdjecie` (trasa usługi `/uslugi/…` lub plik w `kasiadent-zrodla-witryny/zdjecia-blog/`), `focus_keyword`, `status`. Inne pola – błąd. Daty nie są wyświetlane.

Kolejność kart: artykuły bez daty – według `kolejnosc`; artykuły z datą – od najnowszej. Obecnie: Licówki 1, Leczenie kanałowe 2, Mycie zębów 3.

## 2. Wygląd (D-190, D-191)
- **Strona zbiorcza:** baner „Blog” → okruszki → wprowadzenie (#DCE7F7) → karty jak kafelki strony „Usługi” (zdjęcie 3 : 2, tytuł, opis, „Czytaj więcej”; cała karta klikalna). Karta bez zdjęcia – pole w kolorze banera z kreską.
- **Artykuł:** baner z tytułem i „Autor: dr KASIA DENT” → okruszki „Start › Blog › tytuł” (ostatni element skracany wielokropkiem) → treść w układzie A2.4. Bez dat, powiązanych artykułów, udostępniania, CTA i odnośnika „wróć”.
- **Pierwsza wizyta:** baner → okruszki → treść w układzie A2.4; bez nowych komponentów i zdjęć.
- Arkusz `assets/css/blog.css` (strony Bloga); Pierwsza wizyta – wyłącznie istniejące arkusze.

## 3. Generowanie (D-193)
`kasiadent-podstrony-raport/narzedzia/buduj-blog-pw.py` (lokalnie, poza repozytorium): funkcje generatora usług bez zmiany jego kodu; cała treść z Markdown; zapis wyłącznie do `podstrony-test*`; blokady. Źródło każdego pliku: repozytorium, jeżeli zawiera `metaTitle`, w przeciwnym razie kopia robocza `narzedzia/zrodla-lokalne/content/` (do archiwizacji po scaleniu PR L).

Obsługiwany Markdown: H2, H3, akapity, listy punktowane i numerowane, tabela, zdjęcie (osobny akapit), odnośniki do tras z mapy URL, `https://` (nowa karta z informacją dla czytników), `tel:`, `mailto:`. Inne elementy (np. cytat, H4) – błąd, nic nie jest zapisywane.

## 4. Dodanie artykułu (D-193)
1. `content/blog-<slug>_pl.md` z kompletnym front matter (`datePublished: ""` do publikacji, `kolejnosc`).
2. Trasy PL i EN w `content/docs/URL_MAP_PL_EN.md`.
3. Opcjonalnie zdjęcia w `kasiadent-zrodla-witryny/zdjecia-blog/` (WebP, PNG lub JPEG; małe litery i myślniki).
4. `python -I buduj-blog-pw.py --bez-zapisu` – kontrola.
5. Pull request i akceptacja (D-023, D-090); weryfikacja medyczna przed publikacją.
6. Kontrolowana aktualizacja zablokowanych stron (D-154): nowa strona i nowa wersja strony zbiorczej, nowe sumy blokad, kopie archiwalne, wycofanie.

Paginacja – do rozważenia przy ok. 12–15 artykułach.

## 5. Zdjęcia i tabele w treści (D-193)
- Zdjęcie: `![tekst alternatywny](plik.webp "podpis")` → `figure` w kolumnie tekstu; tekst alternatywny wymagany, wymiary odczytywane z pliku, podpis opcjonalny.
- Tabela: wiersz nagłówków, `|---|`, wiersze o tej samej liczbie kolumn → struktura ARIA; na komputerze tabela, na telefonie (< 640 px) nazwa cechy nad wartościami. **Akceptacja warunkowa** – kontrola czytnikiem ekranu przed publikacją.

## 6. Integracja i ochrona (D-194)
Strony w `kasiadent-zrodla-witryny/podstrony/` (`blog.html`, `blog/<slug>.html`, `pierwsza-wizyta.html`, `assets/css/blog.css`); 67 aktywnych odnośników z 11 wcześniejszych stron; 16 zintegrowanych stron PL; 15 blokad w `uslugi.json`; wycofanie całości – `przenies-bp2.py --przywroc`.

## 7. Przed publikacją PL (D-195)
Weryfikacja medyczna artykułów; rzeczywiste daty publikacji; BlogPosting; rozstrzygnięcie FAQ; klawiatura w Safari (Option+Tab); tabela ARIA – czytnik ekranu (przy problemach – poprawka); testy poziomu C; pozostałe zadania przedpublikacyjne bez zmian. Wersja EN – po publikacji PL.
