# Wzorzec strony O mnie PL

Dokument uzupełnia decyzje D-196–D-201 oraz D-235–D-241 w `docs/DECISIONS.md` (przy rozbieżności obowiązuje rejestr). Wspólne elementy i typografia treści: `docs/WZORZEC_PODSTRON_USLUG.md`; funkcje budowania z Markdown: `docs/WZORZEC_BLOGA_I_PIERWSZEJ_WIZYTY.md`. Status (4.12.2026): **wariant B zaakceptowany** (zdjęcia, minigaleria, pierwsza sekcja, kafelki usług – D-235–D-241); strona **nie jest gotowa do publikacji** (pkt 6).

## 1. Źródło – `content/o-mnie_pl.md` (D-196, D-199)
| Element Markdown | Wynik |
|---|---|
| front matter `metaTitle`, `metaDescription` | metadane (inne pola – błąd) |
| `# O mnie` | H1 w banerze |
| akapity przed pierwszym zdjęciem | podpis wprowadzenia (imię i nazwisko) |
| akapit `![tekst alternatywny](Kasia_28.11.2026-48.jpg)` | blok „zdjęcie + tekst”: kolejne bloki na zmianę – zdjęcie po prawej, po lewej (komputer) |
| `## …`, akapity, listy, odnośniki do tras | treść bloku (pierwszy akapit po pierwszym zdjęciu – akapit wiodący); lista „Czym się zajmuję?” – sześć kafelków (D-239) |
| `## Galeria` + wiersze `![tekst alternatywny](plik.jpg)` | minigaleria – ostatnia sekcja strony; cztery zdjęcia (D-237) |

Tekst alternatywny jest wymagany; zdjęcie w treści – wyłącznie jako osobny akapit.

## 2. Wygląd (D-196, D-197, D-238, D-239)
Baner „O mnie” → okruszki → blok 1 (imię i nazwisko, wprowadzenie, „Czym się zajmuję?” z sześcioma kafelkami usług; portret 48 po prawej) → blok 2 (zdjęcie 29 przy mikroskopie po lewej; dalsza treść, „Przyjmuję pacjentów anglojęzycznych”) → minigaleria (cztery zdjęcia, D-237).
- Komputer (od 1024 px): blok 1 – tekst i zdjęcie w kolumnach 1,52 fr : 1 fr, odstęp 52 px; tekst bloku 1 wypełnia kolumnę (bez limitu 600 px, D-238). Blok 2 – tekst do 600 px (`--usluga-tekst`).
- Tablet (768–1023 px): blok 1 w jednej kolumnie; tekst na pełną szerokość (728 px przy 768 px).
- Telefon (poniżej 768 px): podpis, zdjęcie (do 480 px), tekst.
- Zdjęcia w treści: kadr 4 : 5, bez powiększania; kadr każdego zdjęcia – modyfikator `.o-mnie-zdjecie--<numer>` w `assets/css/o-mnie.css`: `--48` (położenie 50 % 30 %), `--29` (55 % 30 %); domyślnie 50 % 30 %.
- Lista usług (D-239): sześć kafelków – telefon 1 kolumna, od 600 px 2 kolumny; cała powierzchnia klikalna; minimalna wysokość 52 px; bez punktatorów; strzałka-szewron; najechanie i fokus wg D-239.

## 3. Minigaleria i lightbox (D-198, D-237)
- Siatka: telefon 1 kolumna; tablet (od 640 px) 2 kolumny; komputer (od 1024 px) jeden rząd czterech miniatur o szerokościach proporcjonalnych do proporcji zdjęć (58 : 35 : 66 : 67) i wspólnej wysokości; bez kadrowania miniatur.
- Ikona powiększenia, fokus i powiększanie wyłącznie zdjęć galerii – bez zmian (D-198).
- `assets/js/galeria.js`: natywny `<dialog>`; zdjęcie ≤ 200 % szerokości i wysokości wyświetlanej miniatury, w granicach ekranu; X, Escape, kliknięcie poza oknem; przyciski, ←/→, Home/End, gest; licznik, podpis; powrót fokusu. Etykiety – atrybuty `data-etykieta-*` listy galerii.
- Bez JavaScriptu – odnośnik do wariantu 960 px (największy ≤ 960 px).
- Szerokości `sizes` miniatur – tabela `GAL_SIZES` generatora (wg numeru zdjęcia; zdjęcia spoza tabeli – `S_GAL`).

## 4. Fotografie i dodawanie zdjęć (D-197, D-199, D-235)
- Oryginały (poza repozytorium): `kasiadent-zrodla-witryny/o-mnie-zdjecia/Kasia_28.11.2026-<numer>.jpg` – numery 48, 29, 58, 35, 66, 67. Stare fotografie 15114, 15121, 15123, 15125 pozostają bez zmian i nie są używane.
- Kopie WebP: `zoptymalizowane/<nazwa>-<szerokość>.webp`, jakość 80 % (D-235); szerokości (`srcset`): 48, 29, 58, 67 – 480, 720, 960, 1280; 35, 66 – 640, 960, 1280, 1600.
- Modyfikator kadru: numer z nazwy pliku (funkcja `numer()` w `buduj-o-mnie.py`).
- Nowe zdjęcie galerii: oryginał JPG → kopie WebP (jakość 80 %) → wiersz `![tekst alternatywny](<nazwa>.jpg)` pod `## Galeria` → w razie potrzeby wpis w tabeli `GAL_SIZES` → `python -I buduj-o-mnie.py --bez-zapisu` → pull request i akceptacja → kontrolowana aktualizacja (D-154). Przed publikacją – prawa i zgody (pkt 6).

## 5. Integracja i ochrona (D-200, D-241, D-242–D-249)
Strona: `kasiadent-zrodla-witryny/podstrony/o-mnie.html` (+ `assets/css/o-mnie.css`, `assets/js/galeria.js`); od 4.12.2026 – wariant B. Blokady w `narzedzia/uslugi.json` (stan 2026-12-04: 25 wpisów zgodnych z plikami): `podstrony-test/o-mnie.html` – suma zaktualizowana, poprzednia wersja w polu „poprzednie” z kopią w `narzedzia/kopie-przed-o-mnie-b/` (D-241); `podstrony-test/` i `podstrony/` – `assets/css/o-mnie.css` (D-242; korekta komentarza D-244) oraz `assets/js/galeria.js` (D-243, skrypt dedykowany O mnie); oficjalna strona `podstrony/o-mnie.html` (D-248). Kopie archiwalne poprzednich wersji: `narzedzia/kopie-przed-o-mnie-b/` i `narzedzia/kopie-przed-k1-k6/`. Korekta komentarza CSS zaakceptowana (D-249). Kopia `uslugi.json` sprzed zmiany: `narzedzia/kopie-przed-k7-k8/`. Odnośniki do O mnie z innych stron bez zmian (D-200). Wycofanie całości integracji – `przenies-o2.py --przywroc`; przywrócenie wersji sprzed wariantu B – z kopii archiwalnej w `narzedzia/kopie-przed-o-mnie-b/`.

## 6. Przed publikacją PL (D-201, D-236, D-246, D-247)
- Prawa do fotografii – potwierdzone przez właściciela (D-255, D-322).
- **Zgody na wizerunek:** zasada zaakceptowana (D-236); dokumentacja zgód dla wszystkich osób widocznych na zdjęciach **nie została formalnie potwierdzona – to warunek publikacji** (przy osobie małoletniej – zgoda opiekuna prawnego; RODO, tajemnica lekarska).
- Fotografie poza repozytorium do czasu potwierdzenia praw i zgód.
- Galeria i lightbox w testach poziomu C – rzeczywiste Safari (Option+Tab) i czytnik ekranu; w testach wdrożeniowych użyto Edge (Chromium); Chrome nie został wykryty w standardowej lokalizacji.
- `knowsLanguage` do potwierdzenia; pozostałe zadania przedpublikacyjne bez zmian.
- Ostrzeżenia akceptowane (D-198 pkt 4) bez zmian.
- **Testy niewykonane (D-247)** – do audytu przedpublikacyjnego (TE1, TE3, TE4 w `audyt-przedpublikacyjny-pl.md`): Chrome, Firefox, WebKit, Safari; urządzenia dotykowe; czytniki ekranu (VoiceOver, NVDA); walidator HTML; axe-core. Nie oznaczać jako zaliczone.
- **Lightbox – nieprzetestowane sposoby zamknięcia (D-247):** przycisk X i kliknięcie poza oknem. Zamknięcie klawiszem Escape przetestowano w Edge.
- **Przenośność generatora (D-246):** stała ścieżka `D:` i `normcase()` – osobne zadanie, pozycja WP11 w audycie.
