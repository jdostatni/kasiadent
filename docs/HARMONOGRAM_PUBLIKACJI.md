# Harmonogram do publikacji (stan: 2026-12-14)

Plan roboczy. Nie zmienia zasad zgód ani decyzji. Nakład: **mały** = jedna czynność, **średni** = kilka czynności w jednym etapie, **duży** = osobny etap. Terminy odpowiedzi prawnika i Hostido nie są znane.

## 1. Co jest zrobione (nie powtarzamy)

| Obszar | Stan i dowód |
|---|---|
| Strona PL i EN, cennik od 01.12.2026, mapa, tryb „Wykluczenie nazwiska” | na chronionym `/pre/` (`docs/PLAN_WDROZENIA_PRE_CENNIK.md`) |
| Formularz i backend | testy lokalne i na `/pre/` (wysyłka zablokowana) |
| Cron i środowisko testowe | Z1–Z5 (`docs/PODSUMOWANIE_PRE_HOSTIDO.md`) |
| SEO techniczne, wydajność, obraz OG | zamknięte (D-286, D-289, D-295) |
| Narzędzia wdrożenia: strona, aplikacja, konfiguracja, cron, wycofanie (atrapa) | Pakiet A i etap B (`docs/WDROZENIE_PRODUKCYJNE.md`) |
| Testy WebKit wydania PL i EN | Pakiet A (pkt 5) |

## 2. Kolejność

1. **Pakiet A** – scalony (PR #70, #71). **Etap B** – narzędzia połączenia i aplikacji (ten PR).
2. **Odpowiedź Hostido i zamknięcie prawne.**
3. **Poczta, domena, konfiguracja produkcyjna.**
4. **Końcowy audyt produkcyjny.**
5. **Wspólna publikacja PL i EN.**
6. **Search Console, indeksowanie, monitoring.**

## 3. Zadania blokujące publikację

| Nr | Zadanie | Etap | Kto | Zależy od | Zgoda | Nakład | Gotowe, gdy |
|---|---|---|---|---|---|---|---|
| 1 | Scalić PR z narzędziami produkcyjnymi (etap B) | 1 | właściciel | przegląd | merge | mały | `main` zawiera narzędzia |
| 2 | Wysłać zapytanie do Hostido | 2 | właściciel | podpis | wysłanie | mały | jest odpowiedź na 9 pytań |
| 3 | Przekazać pytania prawnikowi | 2 | właściciel; załączniki Claude | — | wysłanie | mały | są odpowiedzi A–F |
| 4 | Akceptacja końcowa tekstów EN (`docs/EN_PAKIET_AKCEPTACJI.md`) | 2 | właściciel | — | decyzja | średni | wpis o akceptacji |
| 5 | Potwierdzić, czy 50 zł za znieczulenie dolicza się do 220 i 260 zł | 2 | właściciel | — | decyzja | mały | odpowiedź; ewentualne objaśnienie zatwierdzone |
| 6 | Wymiana zdjęcia „Diagnostyka RTG” (D-161, D-167) | 2 | Claude przygotowuje, właściciel i lekarz zatwierdzają | nowa fotografia | nowe zdjęcie i wydanie | średni | nowe zdjęcie w wydaniu, kontrola kadru i kontrastu |
| 7 | Sprawdzenie na prawdziwych urządzeniach (pkt 5) | 2 | właściciel (iPhone, Android) | hasło `/pre/` | — | średni | lista kontrolna odhaczona |
| 8 | Weryfikacja medyczna artykułów bloga i treści EN, daty publikacji (D-192, D-195) | 2 | lekarz | — | decyzja | średni | potwierdzenie właściciela |
| 9 | Zgody i licencje fotografii (D-255, D-236) | 2 | właściciel | pkt F prawnika | — | średni | dokumenty u właściciela, potwierdzenie |
| 10 | Ostateczne polityki PL i EN (z mapą i pocztą) | 2 | Claude, właściciel | 2, 3 | treść i wydanie | średni | zatwierdzony tekst w wydaniu |
| 11 | Mapa według odpowiedzi prawnika | 2 | Claude | 3 | wygląd/funkcja, jeśli zmiana | mały–średni | zgodne z odpowiedzią |
| 12 | Nowe wydanie i zatwierdzenie jego sumy | 2 | Claude, właściciel | 4–6, 10, 11 | suma manifestu | mały | suma w zgodzie na wdrożenie |
| 13 | Zgody na zakresy `odczyt`, `serwer`, `wiadomosci`, `publikacja` (wpisy w rejestrze i `autoryzacja.txt`) | 3 | właściciel | 1 | decyzja | mały | `rozpoznanie` działa |
| 14 | Domeny na koncie, DNS, certyfikaty | 3 | właściciel (panel, AfterMarket) | wybór drogi DNS | zmiany DNS | średni | HTTPS działa na obu domenach |
| 15 | Skrzynki, przekierowanie, DKIM/SPF, umowa powierzenia | 3 | właściciel, Claude | 3, 14 | poczta | średni | `dkim=pass`, `dmarc=pass` w Gmailu |
| 16 | Aplikacja, konfiguracja, baza, cron | 3 | Claude; hasło właściciel | 13–15 | Hostido | średni | `--status` poprawny po 24 h |
| 17 | Końcowy audyt produkcyjny | 4 | Claude | 12, 16 | wdrożenie | średni | `porownaj` i `kontrola-prod.py --php` bez błędów, wiadomość próbna |
| 18 | Publikacja PL i EN | 5 | właściciel | 1–17 | publikacja (D-296) | mały | strona publiczna pod `www.kasiadent.pl` |

Uwaga do pkt 17 i 18: narzędzie nie ma trybu ukrytego na domenie docelowej. Po wdrożeniu i przejściu DNS strona jest publiczna, więc zgoda na publikację musi poprzedzać wdrożenie produkcyjne.

## 4. Po publikacji, opcjonalne i odłożone

| Kategoria | Zadania |
|---|---|
| Po publikacji | Search Console i Bing, `sitemap.xml`; monitoring (`docs/MONITORING_PLAN.md`); powtórzenie kontroli 404 (D-299, D-301); kontrola crona po dobie |
| Opcjonalne | HSTS po sprawdzeniu HTTPS; zabezpieczenie globalnego limitu 100 wysyłek (D-263); zapasowy gradient dla Safari starszego niż 16.2 na stronach usług |
| Odłożone decyzją właściciela | GA4 (D-217), IQDental, galeria gabinetu (D-182), pełne strony „O mnie” (D-303), Z6 (porządki na serwerze testowym) |

## 5. Testy na urządzeniach i przeglądarkach

**Wykonane w Pakiecie A** (lokalna kopia wydania z `/pre/`): WebKit 27.2 dla Windows, 38 adresów na czterech szerokościach (1160 kontroli, 1 jednorazowa, niepotwierdzona w powtórzeniu: ładowanie mapy przy 768 px), formularz PL i EN 11/11.

**Firefox 157 (Playwright, 2026-12-14):** ten sam zestaw: 1159/1160 (jedyny zapis: przerwane pobranie czcionki z ramki mapy przy przejściu na następną stronę), formularz PL i EN 11/11.

**Ograniczenie:** testowa wersja WebKita nie rysuje osi grubości czcionki zmiennej (cały tekst wygląda na najcieńszy) i nie jest Safari na iPhonie. Instrukcja testu na telefonach: `docs/URUCHOMIENIE_PRODUKCJI.md` pkt 4.

**Lista dla prawdziwych urządzeń:**

- [ ] grubość i czytelność czcionek (iPhone);
- [ ] kontrast tytułu „Endodoncja mikroskopowa” w Safari (D-156);
- [ ] dolny pasek nie zasłania pól formularza w Kontakcie (D-182);
- [ ] klawiatura w Safari na komputerze Mac, jeśli jest dostępny (D-195);
- [ ] tabela cennika w czytniku ekranu (D-193);
- [ ] menu, przełącznik języka, mapa i pinezka, „Wyznacz trasę” (iPhone i Android);
- [ ] zatwierdzenie widoku telefonu i komputera w obu językach (D-120).

## 6. Sprzeczności i nieaktualne zapisy w starszych dokumentach

Historii decyzji nie zmieniamy; obowiązuje nowsze źródło.

| Zapis | Obecnie |
|---|---|
| `WARUNKI_PUBLIKACJI.md`: „Wybór dostawcy SMTP” | rozstrzygnięte: SMTP Hostido (D-214, D-261) |
| `WARUNKI_PUBLIKACJI.md`: „`KD_KORZEN` ustawiony (np. `SetEnv`)” | wymóg układu `/pre/`; w układzie produkcyjnym zbędny |
| `WARUNKI_PUBLIKACJI.md`: brak wymiany zdjęcia RTG i testów z D-156, D-182, D-193, D-195 | obowiązują; dopisane w pkt 9 tamtego pliku |
| D-169: najpierw publikacja PL, potem EN | zastąpione przez D-296 (PL i EN razem) |
| `EN_PAKIET_AKCEPTACJI.md`: scalenie i wdrożenie EN jako otwarte (E-3) | wykonane; otwarta tylko akceptacja tekstów |
| `backend/README.md`: wdrożenie nieprzygotowane, wysyłka niepodłączona | backend jest na `/pre/` z zablokowaną wysyłką; produkcja nie |
