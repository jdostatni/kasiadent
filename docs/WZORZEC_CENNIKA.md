# Wzorzec zakładki Cennik PL

Dokument uzupełnia decyzje D-183–D-188 w `docs/DECISIONS.md` (przy rozbieżności obowiązuje rejestr). Źródło treści i cen: `content/cennik_pl.md`. Status (29.11.2026): **prototyp zaakceptowany i zintegrowany** (C1–C4); strona **nie jest gotowa do publikacji** (pkt 6).

## 1. Treść i struktura (D-183, D-184)
- Jedno źródło: `content/cennik_pl.md` – metadane (front matter), H1 „Cennik”, wiersz nawigacji kategorii `[Nazwa](#kotwica) · …`, kategorie `## Nazwa` z tabelą `| Usługa | Cena |` (cena wyrównana do prawej), na końcu zatwierdzone zdania o leczeniu prywatnym i płatnościach (z Kontaktu) oraz uwaga o orientacyjnym charakterze cen z odnośnikiem „Umów konsultację” i telefonem.
- Stan: 7 kategorii zgodnych z nazwami usług, 37 pozycji (aktualizacja z 29.12.2026: usunięcie zęba mlecznego 270/300 zł bez dopłaty; dopiski i przypis o znieczuleniu z D-327 usunięte na polecenie właściciela; pozycja „Znieczulenie miejscowe” ukryta). Zapis cen: kwota „2 400 zł”, przedział „250–350 zł”, „Wycena indywidualna” (z opcjonalnym nawiasem), cena z warunkiem „100 zł / …”, „ok. 2 200 zł” i „od 350 zł” (EN: „approx.”, „from”). Bez daty obowiązywania (chyba że wymaga jej weryfikacja prawna).
- Nazwa kategorii musi odpowiadać nazwie usługi w konfiguracji generatora (odnośnik do podstrony usługi); kotwice – małe litery ASCII.

## 2. Wygląd – projekt C2 (D-185)
Nagłówek z aktywną zakładką Cennik → granatowy baner H1 bez fotografii (jak „Usługi” i Kontakt) → okruszki „Start › Cennik” → nawigacja 7 kategorii (przyciski-odnośniki, obszar dotyku ≥ 44 px, zawijanie; etykieta dla czytników „Kategorie cennika”) → kategorie oddzielone linią (≥ 1024 px: nazwa kategorii po lewej, ceny po prawej – siatka podstron usług 30 : 70; poniżej – jedna kolumna) → blok informacji końcowych (tło #DCE7F7, odnośniki w granacie) → wspólna stopka i dolny pasek.
- Nazwa kategorii – odnośnik do podstrony usługi (podkreślenie stale widoczne).
- Wiersz: nazwa zabiegu po lewej (zawija się, wyrównanie do góry), cena po prawej (600, granat; kwoty bez łamania; ceny opisowe zawijane w kolumnie ceny, maks. 15 em, na telefonie 10,5 em); separatory 1 px; ostatni wiersz kategorii bez linii.
- Tabela z nagłówkami kolumn „Usługa | Cena” niewidocznymi wizualnie (czytniki ekranu); nazwy zabiegów jako nagłówki wierszy; zakresy liczbowe w nazwach bez łamania.
- Bez zdjęć, ilustracji, kart, ikon, wyszukiwarki, zwijanych kategorii, przyklejonej nawigacji i dodatkowego bloku CTA. Strona działa bez JavaScriptu.

## 3. Generowanie (D-186)
- `kasiadent-podstrony-raport/narzedzia/buduj-cennik.py` (lokalnie, poza repozytorium): funkcje generatora Usług (`generuj.py`) bez zmiany jego kodu – elementy wspólne z prototypu D, ścieżki, zapowiedzi etapów, twarde spacje, metadane, blokady; **cała treść generowana z Markdown** (bez osobnego szablonu); odnośniki kategorii z `uslugi.json`; arkusz `assets/css/cennik.css`.
- Kontrole skryptu: struktura źródła i zapis cen, zgodność HTML ze źródłem (pozycje, ceny, kategorie, H1, informacje końcowe, metadane), cele kotwic, zasoby; zapis wyłącznie do katalogu roboczego; blokada przed nadpisaniem.
- Źródło: `content/cennik_pl.md` z repozytorium (gdy zawiera metadane); lokalna kopia robocza używana wyłącznie do czasu scalenia zmian w repozytorium.

## 4. Aktualizacja cen (D-186, D-091, D-154)
1. Zmiana w `content/cennik_pl.md` (cena, pozycja, kolejność) – bez edycji HTML.
2. `python -I buduj-cennik.py --zmiany --bez-zapisu` – zestawienie zmian (cena stara → nowa, pozycje nowe i usunięte) i kontrola formatu.
3. Pull request w GitHub i akceptacja właściciela (D-091).
4. Kontrolowana aktualizacja zablokowanej strony (D-154): nowa wersja w katalogu roboczym, nowa suma blokady, kopia archiwalna poprzedniej wersji, kopiowanie do katalogu docelowego z manifestem i możliwością wycofania.
5. Zmiana cen PL – ta sama zmiana w `content/cennik_en.md`; kwoty PL i EN zgodne.

Od 2026-12-13 (D-306) kroki 2 i 4 dla obu języków wykonuje `aktualizuj-cennik.py` (lokalnie, obok `buduj-cennik.py`):

- `python -I aktualizuj-cennik.py` – próba: buduje PL i EN w nowym katalogu, pokazuje zmiany, sprawdza zgodność kwot; zatwierdzonych stron nie rusza;
- `python -I aktualizuj-cennik.py --wykonaj --opis "D-xxx"` – po akceptacji: kopie archiwalne, nowa suma blokady, podmiana stron, manifest;
- `python -I aktualizuj-cennik.py --przywroc <manifest>` – wycofanie.

Narzędzie zatrzymuje się, gdy PL i EN różnią się kwotami albo gdy zmiana wychodzi poza wiersze cennika (np. nowa kategoria lub zmieniony tekst końcowy) – wtedy potrzebny jest osobny przegląd.

## 5. Integracja i ochrona (D-187)
Cennik w `kasiadent-zrodla-witryny/podstrony/cennik.html` (+ `assets/css/cennik.css`); 31 aktywnych odnośników (strona główna 4, „Usługi” 3, siedem usług 21, Kontakt 3); blokada `cennik.html` w `uslugi.json`; wycofanie całości – `przenies-c3.py --przywroc`.

## 6. Przed publikacją PL (D-188)
Weryfikacja prawna Cennika (informacja bez cech reklamy, „gratis dla stałych pacjentów”, regulamin organizacyjny i wysokość opłat, uwidacznianie cen i obniżki, ceny brutto, charakter cennika; ewentualna data obowiązywania – tylko jeżeli wymagana); Cennik w końcowych testach poziomu C (D-168); pozostałe obowiązkowe zadania przedpublikacyjne bez zmian (m.in. D-156, D-161, D-167, D-182). Wersja EN – korekty treści i metadanych `content/cennik_en.md`, zgodność kwot z PL.
