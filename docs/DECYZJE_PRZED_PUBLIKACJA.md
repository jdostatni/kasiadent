# Decyzje przed publikacją (stan: 2026-12-14)

Jedno miejsce na otwarte decyzje właściciela. Propozycje nie są zatwierdzonymi decyzjami; do `docs/DECISIONS.md` trafiają po Twojej odpowiedzi.

## 1. Rozstrzygnięte – nie wracamy do tego

- Hosting NVME 2 i umowa powierzenia nr 407/2026 (D-307).
- Standardowe kopie zapasowe, bez zapytania do Hostido (D-308).
- ModSecurity włączone, bez zmian logów (D-309).
- Obecne zdjęcie „Diagnostyka RTG” zostaje (D-310); potrzebne są tylko prawa do jego publicznego użycia.
- Bez Google Analytics (D-217), bez pełnych stron „O mnie” (D-303), poczta wg D-261.
- Dane `BlogPosting` (D-074, D-192): autor „dr KASIA DENT”, rzeczywiste daty, niewidoczne na stronie. Przy budowie finalnego wydania podasz tylko planowany dzień publikacji.

## 2. Do decyzji

| Nr | Sprawa | Propozycja |
|---|---|---|
| 1 | **Końcowa akceptacja tekstów EN** (`docs/EN_PAKIET_AKCEPTACJI.md`; cennik EN zmieniony później wg D-306). Polityka EN osobno (poz. 7). | „Akceptuję teksty EN i etykiety”. |
| 2 | **Znieczulenie 50 zł a usunięcie zęba mlecznego** (220 i 260 zł). | Jeśli pacjent płaci łącznie 220 albo 260 zł: „ceny zawierają znieczulenie” – strona bez zmian. Jeśli 50 zł się dolicza: zaproponujemy jedno zdanie objaśnienia. |
| 3 | **FAQ** – miejsce i forma zatwierdzone (decyzje 23, 24; D-086), treści brak; D-195 wymaga rozstrzygnięcia. | Start bez FAQ; pytania dopisujemy po uruchomieniu, po Twojej akceptacji treści. |
| 4 | **DNS** | Delegować obie domeny do Hostido (`docs/URUCHOMIENIE_PRODUKCJI.md` pkt 3). Zmiana dopiero w etapie B, za osobną zgodą. |
| 5 | **Weryfikacja medyczna** bloga i treści EN – już wymagana (D-195). | Potwierdzenie po przeczytaniu przez lekarza albo lista poprawek. |
| 6 | **Prawa do fotografii** użytych na stronie, także zdjęcia RTG i obrazu udostępniania (D-236, D-255, D-289, D-310). | Po sprawdzeniu licencji i zgód: „potwierdzam prawa do publicznej publikacji”. Dokumenty poza repozytorium. |
| 7 | **Polityki prywatności PL i EN** – projekt w `docs/POLITYKA_PRYWATNOSCI_PROPOZYCJA.md`. | Przeczytać, przekazać prawnikowi z trzema pytaniami, zatwierdzić po odpowiedzi. |
| 8 | **Warunki z D-222:** adres gabinetu w CEIDG; lokalizacja serwerów. | Potwierdzić, że CEIDG zawiera adres w Redzie. Lokalizację uznać za potwierdzoną publiczną informacją Hostido (serwerownia w Gdańsku). |
| 9 | **Cennik:** D-188 przewiduje weryfikację prawną przed publikacją; nie ma jej w trzech pytaniach do prawnika. | Zadać przy tej samej okazji pytanie E1 (czy cennik nie jest reklamą) albo świadomie zdjąć ten warunek. |
| 10 | **Odczyt konta Hostido** (pkt 4). | Udzielić zgody D-311. |

## 3. Ocena prawna przed publikacją

Trzy pytania (Gmail, mapa Google, polityki PL i EN z danymi o zdrowiu i rozbieżnością w umowie) są na początku `docs/PYTANIA_DO_PRAWNIKA.md`. Pozostałe zagadnienia to załącznik referencyjny. Niczego nie wysłano.

## 4. Wniosek o zgodę na zakres „odczyt”

Co zrobić w panelu i co sprawdzi skrypt: `docs/URUCHOMIENIE_PRODUKCJI.md` pkt 7.

**Treść zgody (wystarczy przesłać):**

> Zatwierdzam D-311: jednorazowy odczyt Hostido (zakres „odczyt”). Dopisz wpis do rejestru i wiersz do autoryzacja.txt na gałęzi, wykonaj rozpoznanie i lista, usuń wiersz, a sam wpis scal do main.

**Wpis do `docs/DECISIONS.md` (po zgodzie):**

```
### D-311 – Hostido produkcja: odczyt
- **Data:** <data zgody>
- **Obszar:** proces / hosting
- **Opis:** (1) Jednorazowa zgoda na jedną sesję odczytu konta Hostido: `rozpoznanie` i `lista` z `wydanie/prod/wdroz-prod.sh`. (2) Bez zapisu na serwerze. Zgoda nie obejmuje zakresów `serwer`, `wiadomosci`, `publikacja`, panelu, DNS ani poczty. (3) Po sesji wiersz `odczyt D-311` jest usuwany z `wydanie/prod/autoryzacja.txt`; kolejna sesja wymaga nowej zgody.
- **Uzasadnienie:** Ustalenie stanu początkowego przed konfiguracją produkcyjną.
- **Źródło:** rozmowa właściciela z <data zgody>
- **Status:** Zatwierdzona
```

**Przebieg sesji:** gałąź z wpisem i wierszem → `rozpoznanie` → `lista` → zapis wyników do nowego folderu `kasiadent-witryna/odczyt-<data>/` (poza repozytorium) → usunięcie wiersza → PR z samym wpisem i scalenie → lista potwierdzonych ścieżek albo poprawek przed etapem B.
