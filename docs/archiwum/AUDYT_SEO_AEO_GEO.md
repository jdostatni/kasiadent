# Audyt SEO / AEO / GEO witryny PL i kandydat warstwy SEO (2026-12-06)

**Status:** audyt techniczny i **kandydat** wdrożenia zatwierdzonych elementów SEO. Nic nie zostało wdrożone na Hostido, nie zmieniono zatwierdzonych treści, wyglądu, prototypów ani plików zablokowanych (D-154, D-259). Dokument nie jest decyzją – pozycje wymagające akceptacji zebrano w punkcie 6.

**Aktualizacja 2026-12-06 (po decyzjach właściciela):** pozycje 1–6 z punktu 6 rozstrzygnięto decyzjami D-281–D-286: meta description strony głównej dodane w prototypie (kontrolowana aktualizacja, D-281); przełącznik EN ukryty w produkcji (D-282); `Dentist` (D-283); `robots.txt` wariant B po weryfikacji zasad robotów (D-284); obraz OG przygotowany i **oczekuje na akceptację** (D-285); generator wariantu produkcyjnego `buduj-witryne-produkcja.py` (D-286) – kandydat `kasiadent-witryna/produkcja-20261206-202900/` (19 stron, vnu 0 błędów, samokontrola zgodna; reguły `.htaccess` sprawdzone na lokalnym Apache 2.4: host kanoniczny jednym skokiem 301, adresy bez `.html`, prawdziwy status 404 także dla `/404` i `/404.html`). Pozycja 7 bez zmian. Katalogi `kandydat-seo-*` z punktu 3 są nieaktualne (zastąpione wariantem produkcyjnym).

## 1. Zakres i metoda
- Źródło: wydanie `/test/` `kasiadent-witryna/wydanie-20261205-183747/test/` (19 stron PL; suma kontrolna wydania zgodna z `manifest.sha256` po audycie – wydanie nienaruszone).
- Wzorzec: `docs/SEO.md` (pkt 1 – status pozycji), metaTitle/metaDescription z `content/*_pl.md`, NAP z `content/kontakt_pl.md`, decyzje D-142, D-205, D-206, D-228/D-231 (404), D-253 (przełącznik EN w teście), polityka prywatności (`noindex, follow`, poza sitemap).
- Narzędzie: `kasiadent-podstrony-raport/narzedzia/seo-kandydat.py` (lokalne, poza repozytorium; biblioteka standardowa Pythona; SHA-256 w raporcie zbiorczym). Skrypt: (a) audytuje wydanie, (b) tworzy **nowy** katalog kandydata – nie nadpisuje istniejących.
- Walidacja kandydata: Nu HTML Checker (lokalny `vnu`) – 0 błędów (wyłącznie ostrzeżenia informacyjne istniejące wcześniej: zbędna rola `list`, `article` bez nagłówka); JSON-LD sparsowany na każdej stronie; `sitemap.xml` poprawny składniowo (XML).

## 2. Wyniki audytu wydania /test/
| Obszar | Wynik |
|---|---|
| `title` | 19/19 zgodne z zatwierdzonym metaTitle; żaden nie przekracza 60 znaków |
| `meta description` | 18/19 zgodne z zatwierdzonym metaDescription; **strona główna nie ma meta description** (zatwierdzony tekst istnieje w `content/strona-glowna_pl.md`) – plik zablokowany, poprawka wymaga kontrolowanej aktualizacji (D-154) |
| H1 | dokładnie jeden na każdej stronie |
| Obrazy | wszystkie mają `alt` oraz `width`/`height` (brak przesunięć układu) |
| `lang`, `charset`, `viewport` | obecne na wszystkich stronach |
| Okruszki | widoczne na 17 stronach (bez strony głównej i 404), zgodne ze wzorcem D-205 |
| Linki wewnętrzne | brak martwych odnośników do stron PL; jedyne nieistniejące cele to **tymczasowy przełącznik EN** (19 stron, D-253 – akceptacja tylko dla /test/) |
| NAP | numer telefonu w zatwierdzonym zapisie obecny na każdej stronie (stopka); dane zgodne z `kontakt_pl.md` |
| Indeksowanie | wszystkie strony `noindex` (środowisko testowe – zgodnie z założeniem); brak canonical, Open Graph, JSON-LD i `sitemap.xml` – **oczekiwane w /test/**, do uzupełnienia w wersji produkcyjnej |
| Strona 404 | odnośniki od korzenia `/test/` (D-230) – w produkcji wymagany prefiks `/` (zatwierdzony wariant produkcyjny D-231/D-232) |
| Wydajność (orientacyjnie) | 5,7 MB całego wydania; największy plik: fotografia HERO 4096 px WebP 424 KB (warianty rozmiarów istnieją); brak plików > 450 KB |

## 3. Kandydat warstwy SEO (lokalny, niewdrożony)
Katalog: `C:\Kuguar\Strona\kasiadent-witryna\kandydat-seo-20261206-b\` (raport maszynowy obok: `kandydat-seo-20261206-b-raport.json`).

Wdrożone **wyłącznie zatwierdzone** elementy (`docs/SEO.md` pkt 1):
- `<link rel="canonical">` absolutny `https://www.kasiadent.pl/...`, bez `.html` (strona główna: `/`) – 17 stron;
- usunięcie `noindex` środowiska testowego na 17 stronach; **bez zmian** `noindex, follow` na stronie 404 i polityce prywatności (zatwierdzone);
- Open Graph z tymi samymi tekstami co title/description (`og:type` website, dla artykułów bloga article; `og:locale` pl_PL; `og:site_name`; `og:url`) – **bez obrazu OG** (niezatwierdzony);
- JSON-LD `WebSite` (strona główna) oraz `BreadcrumbList` (17 stron) z nazwami **identycznymi z widocznymi okruszkami** i adresami absolutnymi;
- `sitemap.xml` (17 adresów, bez 404 i polityki prywatności, bez `lastmod` – brak rzetelnej daty zmiany treści, `docs/SEO.md` pkt 5.3);
- meta description strony głównej z zatwierdzonego tekstu – **wyłącznie w kandydacie** (oryginał zablokowany, punkt 6 poz. 1);
- strona 404 z prefiksem `/` (różni się od zatwierdzonego wariantu produkcyjnego `podstrony-test-404-pl-2/404.html` wyłącznie komentarzami usuwanymi przy budowie wydania).

Nie wygenerowano (propozycje bez akceptacji): `robots.txt` w katalogu głównym (minimalna propozycja w `_propozycje/robots.txt`), hreflang, `WebPage`, `Dentist`/`LocalBusiness`, `Person`, `llms.txt`, IndexNow. Konfiguracja `.htaccess` z wydania testowego przeniesiona do `_propozycje/` (produkcyjna zależy od hostingu).

**Ograniczenie:** kandydat powstał z wydania testowego, więc zawiera elementy środowiska testowego (przełącznik EN z komunikatem, skrypt `shared/proto.js`, szkic mapy). To wzorzec warstwy SEO, **nie** gotowe wydanie produkcyjne. Wydanie produkcyjne wymaga trybu produkcyjnego w `buduj-witryne.py` (prefiks `/`, bez elementów testowych) – do zaplanowania razem z decyzjami z punktu 6.

## 4. AEO / GEO – obserwacje
- Treści są tekstem HTML dostępnym bez JS, z jednym H1, okruszkami i spójnym NAP – podstawy dla wyszukiwarek i asystentów AI są spełnione.
- Największy brakujący sygnał lokalny to dane strukturalne podmiotu (`Dentist`/`LocalBusiness` z NAP z `kontakt_pl.md`) – obecnie propozycja (pkt 6 poz. 3).
- Polityka crawlerów AI (`robots.txt`, Google-Extended, AIPREF) pozostaje otwarta; brak `robots.txt` oznacza pełny dostęp wszystkich robotów, w tym treningowych.
- Audyt odpowiedzi AI (zestaw 13/45 pytań) możliwy dopiero po publikacji i indeksacji.
- Brak `og:image` – podgląd linku w komunikatorach/mediach bez obrazu.

## 5. Błędy wykryte i ich obsługa
| Nr | Błąd | Stan |
|---|---|---|
| B1 | brak meta description na stronie głównej | poprawione w kandydacie; w prototypie wymaga zgody (D-154) |
| B2 | przełącznik EN prowadzi do nieistniejących stron | zgodne z D-253 w teście; dla produkcji – decyzja (pkt 6 poz. 2) |
| B3 | prefiks `/test/` w 404 | w kandydacie prefiks `/`; w produkcji – wariant zatwierdzony |

## 6. Kwestie do decyzji właściciela (z rekomendacjami)
1. **Meta description strony głównej** (kontrolowana aktualizacja zablokowanego `podstrony/index.html`, D-154, D-259): dodać zatwierdzony tekst z `content/strona-glowna_pl.md`. *Rekomendacja: zatwierdzić* – brak treści, wyglądu ani funkcji do zmiany.
2. **Przełącznik EN w produkcji** przed publikacją wersji EN: (a) ukryć, (b) pozostawić z komunikatem jak w teście. *Rekomendacja: (a)* – brak odnośników do nieistniejących stron (SEO.md pkt 5.1, D-142).
3. **Dane strukturalne `Dentist`** (NAP, godziny, telefon z `kontakt_pl.md`; bez ocen i opinii). *Rekomendacja: zatwierdzić* – najmocniejszy sygnał lokalny, dane już zatwierdzone.
4. **Forma `robots.txt`**: minimalna (`Allow: /` + `Sitemap`) teraz, polityka AI później – albo pięć grup z SEO.md pkt 5.2. *Rekomendacja: wersja pięciogrupowa z SEO.md*, jeśli właściciel akceptuje politykę ograniczania treningu; inaczej minimalna.
5. **Obraz OG** (np. kadr HERO 1200×630 bez wizerunku pacjentów). *Rekomendacja: zatwierdzić jeden wspólny obraz.*
6. **Tryb produkcyjny `buduj-witryne.py`** (prefiks `/`, bez elementów testowych, warstwa SEO z `seo-kandydat.py`, `sitemap.xml`). *Rekomendacja: zaplanować jako osobne zadanie przed publikacją.*
7. **hreflang/`WebPage`/`llms.txt`/IndexNow** – bez zmian (otwarte w SEO.md pkt 17); wracają przy wersji EN.
