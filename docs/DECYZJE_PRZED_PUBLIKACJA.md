# Decyzje przed publikacją (stan: 2026-12-14)

Jedno miejsce na otwarte decyzje właściciela. Propozycje nie są zatwierdzonymi decyzjami; do `docs/DECISIONS.md` trafiają dopiero po Twojej odpowiedzi i poleceniu. Spraw rozstrzygniętych wcześniej nie pytamy ponownie.

## 1. Do podjęcia teraz

| Nr | Sprawa | Propozycja | Skutek |
|---|---|---|---|
| 1 | **Końcowa akceptacja tekstów EN** (`docs/EN_PAKIET_AKCEPTACJI.md`, warunkowo przyjęty 2026-12-08). Cennik EN zmienił się później zgodnie z D-306; polityka EN idzie osobno przez prawnika (D-300 D2). | „Akceptuję teksty EN i etykiety”. | Warunek publikacji (D-296). Bez nowego wydania, jeśli bez poprawek. |
| 2 | **Znieczulenie (50 zł) a usunięcie zęba mlecznego** (220 zł powierzchniowe, 260 zł nasiękowe). | Jeżeli w praktyce pacjent płaci 220 albo 260 zł łącznie: „ceny zawierają znieczulenie” – strona bez zmian (znieczulenie jest w nazwie pozycji). Jeżeli 50 zł się dolicza: zaproponujemy jedno zdanie objaśnienia do akceptacji. | Objaśnienie = nowe wydanie. Ewentualne uwagi prawnika (pytanie E3) osobno. |
| 3 | **Zdjęcie „Diagnostyka RTG”** (D-161, D-167: poprawność anatomiczna, akceptacja lekarza, hero i kafelek, PL i EN). | Lekarz przekazuje zanonimizowane prawdziwe punktowe RTG (bez danych i opisów na obrazie) z pisemną zgodą; wstawiamy je w ekran na obecnej fotografii. Wariant zapasowy: nowa fotografia (`docs/URUCHOMIENIE_PRODUKCJI.md` pkt 7). | Warunek publikacji. Materiał od pacjenta: podstawa prawna przed użyciem, oryginał poza repozytorium. |
| 4 | **DNS** | Delegować `kasiadent.pl` i `drkasiadent.pl` do Hostido (porównanie: `docs/URUCHOMIENIE_PRODUKCJI.md` pkt 3). | Sama zmiana serwerów nazw później, za osobną zgodą. D-261 bez zmian. |
| 5 | **Weryfikacja medyczna** artykułów bloga i treści EN – już wymagana (D-195); potrzebne tylko potwierdzenie wykonania. | Lekarz czyta 3 artykuły (PL i EN) i teksty usług EN; „zweryfikowane” albo lista poprawek. | Warunek publikacji. |
| 6 | **Dane `BlogPosting` i daty** – rozstrzygnięte (D-074, D-192): autor „dr KASIA DENT”, rzeczywiste daty w metadanych, niewidoczne na stronie. | Nic do decyzji. Przy budowie finalnego wydania podasz planowany dzień publikacji; przesunięcie terminu = nowa data i nowa suma wydania. | Generator jeszcze nie tworzy `BlogPosting` – dodamy w etapie C. Wymagane: tytuł, autor, `datePublished`. |
| 7 | **FAQ** – miejsce i forma są zatwierdzone (decyzje 23, 24; D-086), ale **treści FAQ nie ma**. D-195 wymaga rozstrzygnięcia przed publikacją. | Publikacja bez FAQ; pytania i odpowiedzi dopisujemy po uruchomieniu, po Twojej akceptacji treści. | Bez nowego wydania teraz. Alternatywa: dostarczasz i zatwierdzasz FAQ przed publikacją. |
| 8 | **Zdjęcia – publiczne wykorzystanie.** D-255 to Twoje oświadczenie złożone dla środowiska testowego; dokumentów nie weryfikowano (D-236, D-289 pkt 4). Zdjęcia strony „O mnie” nie są w wydaniu (D-303). | Po sprawdzeniu, że masz licencję autora i zgody osób widocznych: „potwierdzam prawa do publicznej publikacji zdjęć z wydania, także obrazu udostępniania”. | Warunek publikacji. Dokumenty zostają poza repozytorium. |
| 9 | **Zgoda na odczyt Hostido** (pkt 3). | Udzielić. | Niczego nie zmienia na serwerze; potwierdza ścieżki przed konfiguracją. |

Odpowiedź może być jedną wiadomością, np.: „1 akceptuję; 2 ceny zawierają znieczulenie; 3 dostarczę RTG; 4 tak; 7 bez FAQ; 9 zatwierdzam” – numery bez odpowiedzi pozostają otwarte.

## 2. Zależne od prawnika lub Hostido (teraz bez decyzji)

| Sprawa | Czeka na |
|---|---|
| ostateczne polityki prywatności PL i EN | prawnik A–D, Hostido |
| mapa: zgoda, informacja albo inne rozwiązanie | prawnik B |
| Gmail jako skrzynka odbiorcza | prawnik A |
| okresy przechowywania, kopie z bazą limitów, umowa powierzenia | Hostido 1–9, prawnik D |
| cennik (w tym „gratis dla stałych pacjentów”) | prawnik E |
| dane gabinetu przy ograniczeniu nazwiska (D-303) | prawnik C |
| zakres zgód na zdjęcia i oznaczanie obrazów przetworzonych | prawnik F |

**Materiały (sprawdzone 2026-12-14, niczego nie wysłano):**

- Hostido: `docs/HOSTIDO_ZAPYTANIE_KOPIE.md` – 9 pytań, gotowe; brakuje tylko Twojego podpisu.
- Prawnik: `docs/PYTANIA_DO_PRAWNIKA.md` (A–F) – gotowe. Załączniki 1–4 zebrane w `kasiadent-witryna/zalaczniki-prawnik-20261214/` (zrzuty z lokalnej kopii wydania w Firefoksie). Załącznik 5 (zdjęcia, zgody, licencje) przygotowujesz Ty. Folder zawiera dane administratora – nie dodawać do repozytorium.

## 3. Wniosek o zgodę na zakres „odczyt”

**Co zyskujemy:** faktyczne katalogi i domeny, PHP i rozszerzenia, cron, uprawnienia POSIX, miejsce na konfigurację i dane, istniejącą zawartość, stan początkowy.

**Przed sesją (Ty):** załadowany klucz SSH w agencie Windows (jak przy `/pre/`). Zalecane: dodaj w panelu domeny `kasiadent.pl` i `drkasiadent.pl`, **bez zmiany DNS** – wtedy jedna sesja wystarczy; bez tego katalog domeny będzie „BRAK” i tę część trzeba będzie powtórzyć.

**Treść zgody (wystarczy przesłać):**

> Zatwierdzam D-307: jednorazowy odczyt Hostido (zakres „odczyt”). Dopisz wpis do rejestru i wiersz do autoryzacja.txt na gałęzi, wykonaj rozpoznanie i lista, usuń wiersz, a sam wpis scal do main.

**Wpis do `docs/DECISIONS.md` (po zgodzie):**

```
### D-307 – Hostido produkcja: odczyt
- **Data:** <data zgody>
- **Obszar:** proces / hosting
- **Opis:** (1) Jednorazowa zgoda na jedną sesję odczytu konta Hostido: `rozpoznanie` i `lista` z `wydanie/prod/wdroz-prod.sh`. (2) Bez zapisu na serwerze. Zgoda nie obejmuje zakresów `serwer`, `wiadomosci`, `publikacja`, panelu, DNS ani poczty. (3) Po sesji wiersz `odczyt D-307` jest usuwany z `wydanie/prod/autoryzacja.txt`; kolejna sesja wymaga nowej zgody.
- **Uzasadnienie:** Ustalenie stanu początkowego przed konfiguracją produkcyjną.
- **Źródło:** rozmowa właściciela z <data zgody>
- **Status:** Zatwierdzona
```

**Przebieg sesji:**

| Nr | Czynność | Wynik |
|---|---|---|
| 1 | gałąź, wpis D-307, wiersz `odczyt D-307` | połączenie odblokowane tylko do odczytu |
| 2 | `wdroz-prod.sh rozpoznanie` | domeny i katalogi, uprawnienia, dowiązania, PHP i rozszerzenia, cron, obecność konfiguracji i bazy, zawartość `public_html` z odciskiem stanu |
| 3 | `wdroz-prod.sh lista` | zawartość `~/wydania` (kopie z `/pre/`) |
| 4 | zapis wyników do nowego folderu `kasiadent-witryna/odczyt-<data>/` | stan początkowy serwera (poza repozytorium) |
| 5 | usunięcie wiersza, PR z samym wpisem, scalenie | połączenie znów zablokowane |
| 6 | porównanie z założeniami | potwierdzone ścieżki `~/domains/kasiadent.pl`, `config/`, `dane/` albo lista poprawek przed etapem B |

`porownaj` i `status` nie mają jeszcze czego sprawdzać (aplikacja i strona nie są wgrane).
