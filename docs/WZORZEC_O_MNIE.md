# Wzorzec strony O mnie PL

Dokument uzupełnia decyzje D-196–D-201 w `docs/DECISIONS.md` (przy rozbieżności obowiązuje rejestr). Wspólne elementy i typografia treści: `docs/WZORZEC_PODSTRON_USLUG.md`; funkcje budowania z Markdown: `docs/WZORZEC_BLOGA_I_PIERWSZEJ_WIZYTY.md`. Status (29.11.2026): **prototyp zaakceptowany i zintegrowany** (O1–O3); strona **nie jest gotowa do publikacji** (pkt 6).

## 1. Źródło – `content/o-mnie_pl.md` (D-196, D-199)
| Element Markdown | Wynik |
|---|---|
| front matter `metaTitle`, `metaDescription` | metadane (inne pola – błąd) |
| `# O mnie` | H1 w banerze |
| akapity przed pierwszym zdjęciem | podpis wprowadzenia (imię i nazwisko) |
| akapit `![tekst alternatywny](15114.jpg)` | blok „zdjęcie + tekst”: kolejne bloki na zmianę – zdjęcie po prawej, po lewej (komputer) |
| `## …`, akapity, listy, odnośniki do tras | treść bloku (pierwszy akapit po pierwszym zdjęciu – akapit wiodący) |
| `## Galeria` + wiersze `![tekst alternatywny](plik.jpg)` | minigaleria – ostatnia sekcja strony |

Tekst alternatywny jest wymagany; zdjęcie w treści – wyłącznie jako osobny akapit.

## 2. Wygląd (D-196, D-197)
Baner „O mnie” → okruszki → blok 1 (podpis, wprowadzenie, „Czym się zajmuję?”; portret po prawej) → blok 2 (zdjęcie przy mikroskopie po lewej; dalsza treść) → minigaleria. Poniżej 1024 px – jedna kolumna (podpis, zdjęcie, tekst), zdjęcia do 480 px. Zdjęcia w treści – kadr 4 : 5, bez powiększania; kadr każdego zdjęcia – modyfikator `.o-mnie-zdjecie--<nazwa pliku>` w `assets/css/o-mnie.css` (15114: skala 1,08, 50% 36%; 15125: 55% 30%; domyślnie 50% 30%).

## 3. Minigaleria i lightbox (D-198)
- Siatka 1/2/3 kolumny, niepełny ostatni rząd wyśrodkowany; miniatury 3 : 2 z ikoną powiększenia; powiększanie wyłącznie zdjęć galerii.
- `assets/js/galeria.js`: natywny `<dialog>`; zdjęcie ≤ 200% szerokości i wysokości wyświetlanej miniatury, w granicach ekranu; X, Escape, kliknięcie poza oknem; przyciski, ←/→, Home/End, gest; licznik, podpis; powrót fokusu. Etykiety – atrybuty `data-etykieta-*` listy galerii.
- Bez JavaScriptu – odnośnik do wariantu 960 px.

## 4. Fotografie i dodawanie zdjęć (D-197, D-199)
- Oryginały: `kasiadent-prototypy/o-mnie-zdjecia/<nazwa>.jpg` (poza repozytorium); kopie: `zoptymalizowane/<nazwa>-<szerokość>.webp` (`srcset` z dostępnych szerokości).
- Kopie WebP: `node webp-hero.cjs --katalog o-mnie-zdjecia --rozszerzenie jpg --szerokosci 640,960,1280,1600 <nazwa>` (zdjęcia w treści: np. 480,720,960,1280). Tryb domyślny skryptu (hero usług) – bez zmian.
- Nowe zdjęcie galerii: oryginał → kopie WebP → wiersz pod `## Galeria` → `python -I buduj-o-mnie.py --bez-zapisu` → pull request i akceptacja → kontrolowana aktualizacja (D-154). Przed publikacją – prawa i zgody (pkt 6).

## 5. Integracja i ochrona (D-200)
Strona: `kasiadent-prototypy/podstrony/o-mnie.html` (+ `assets/css/o-mnie.css`, `assets/js/galeria.js`); 48 odnośników z 16 stron; blokada `o-mnie.html` w `uslugi.json` (razem 16 blokad, 17 zintegrowanych stron PL); wycofanie całości – `przenies-o2.py --przywroc`.

## 6. Przed publikacją PL (D-201)
Prawa do fotografii; zgody na publikację wizerunku pacjenta (15123, 15125; opiekun prawny); fotografie poza repozytorium do czasu potwierdzenia; galeria i lightbox w testach poziomu C – rzeczywiste Safari (Option+Tab) i czytnik ekranu; `knowsLanguage` do potwierdzenia; pozostałe zadania przedpublikacyjne bez zmian. Ostrzeżenia akceptowane (D-198 pkt 4): Tab z okna do interfejsu przeglądarki, przesunięcie treści za tłem lightboxa, ostrzeżenie walidatora o roli „list”.
