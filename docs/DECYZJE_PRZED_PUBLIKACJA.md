# Decyzje przed publikacją (stan: 2026-12-14)

Jedno miejsce na otwarte decyzje właściciela. Propozycje nie są zatwierdzonymi decyzjami; do `docs/DECISIONS.md` trafiają po Twojej odpowiedzi.

## 1. Rozstrzygnięte – nie wracamy do tego

- Umowa powierzenia, kopie, ModSecurity, zdjęcie RTG (D-307–D-310); bez zapytań do Hostido.
- Ocena prawna: bezpłatny Gmail, automatyczna mapa, dane identyfikacyjne, formularz i polityka – pozytywne odpowiedzi przekazane przez właściciela (D-312–D-315).
- Bez Google Analytics (D-217), bez pełnych stron „O mnie” (D-303), poczta wg D-261.
- `BlogPosting` (D-074, D-192): autor „dr KASIA DENT”, rzeczywista data publikacji, niewidoczne. Datę podasz dopiero przy wyborze terminu uruchomienia.

## 2. Do decyzji

| Nr | Sprawa | Propozycja |
|---|---|---|
| 1 | **Teksty polityk PL i EN** – `docs/POLITYKA_PRYWATNOSCI_PROPOZYCJA.md`, załączniki A i B. Obejmują też zdanie o serwerach w Polsce (publiczna informacja Hostido: Gdańsk; D-222 pkt 3) i dopisaną podstawę dla mapy w sekcji 3 (nie z odpowiedzi prawnej). | „Akceptuję teksty polityk PL i EN”. |
| 2 | **Teksty EN** strony (`docs/EN_PAKIET_AKCEPTACJI.md`; cennik EN zmieniony później wg D-306). | „Akceptuję teksty EN i etykiety”. |
| 3 | **Weryfikacja medyczna** artykułów bloga i tłumaczeń (D-195). | Potwierdzenie po przeczytaniu przez lekarza albo lista poprawek. |
| 4 | **Prawa do zdjęć** użytych na stronie, także RTG i obrazu udostępniania (D-255, D-289, D-310). | „Potwierdzam prawa do publicznej publikacji”. Dokumenty poza repozytorium. |
| 5 | **Znieczulenie 50 zł** przy usunięciu zęba mlecznego (220 i 260 zł). | Jeśli ceny je zawierają – strona bez zmian. Jeśli 50 zł się dolicza – jedno zdanie objaśnienia. |
| 6 | **FAQ** (decyzje 23, 24; D-086). | Start bez FAQ. |
| 7 | **CEIDG:** adres gabinetu w Redzie (warunek D-222, nadal obowiązuje). | Potwierdzić, że wpis go zawiera. |
| 8 | **Cennik:** D-188 przewiduje weryfikację prawną przed publikacją; nie było jej wśród czterech potwierdzonych kwestii. | Potwierdzić ocenę cennika albo zdjąć ten warunek nową decyzją. |
| 9 | **Zgody produkcyjne:** odczyt (D-311), potem serwer, DNS, poczta, wiadomości; osobno publikacja PL + EN (D-296). | Teraz tylko D-311 (pkt 3). DNS: delegacja do Hostido – w etapie B. |

## 3. Wniosek o zgodę na zakres „odczyt”

Co zrobić w panelu i co sprawdzi skrypt: `docs/URUCHOMIENIE_PRODUKCJI.md` pkt 7.

**Treść zgody (wystarczy przesłać):**

> Zatwierdzam D-311 – Hostido produkcja: odczyt. Jednorazowa zgoda na `rozpoznanie` i `lista`, bez zapisu na serwerze. Dopisz wpis do rejestru i wiersz `odczyt D-311` do autoryzacja.txt na gałęzi, wykonaj odczyt, usuń wiersz, a sam wpis scal do main.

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
