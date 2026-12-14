# Harmonogram do publikacji (stan: 2026-12-14)

Plan roboczy. Nie zmienia zasad zgód ani decyzji.

## 1. Co jest zrobione (nie powtarzamy)

| Obszar | Stan i dowód |
|---|---|
| Strona PL i EN, cennik od 01.12.2026, mapa, tryb „Wykluczenie nazwiska” | na chronionym `/pre/` (`docs/PLAN_WDROZENIA_PRE_CENNIK.md`) |
| Formularz i backend | testy lokalne i na `/pre/` (wysyłka zablokowana) |
| Cron i środowisko testowe | Z1–Z5 (`docs/PODSUMOWANIE_PRE_HOSTIDO.md`) |
| SEO techniczne, wydajność, obraz OG | zamknięte (D-286, D-289, D-295) |
| Narzędzia wdrożenia z blokadą połączenia (atrapa) | scalone: PR #70–#72 (`docs/WDROZENIE_PRODUKCYJNE.md`) |
| WebKit i Firefox 157, wydanie PL i EN | 1160 kontroli każdy, formularz 11/11 |

## 2. Pozostałe etapy

### A. Decyzje właściciela oraz odpowiedzi Hostido i prawnika

| Zadanie | Kto | Gotowe, gdy |
|---|---|---|
| Decyzje 1–9 (`docs/DECYZJE_PRZED_PUBLIKACJA.md`) | właściciel | odpowiedzi |
| Wysłanie pytań do Hostido i prawnika | właściciel | są odpowiedzi |
| Materiał RTG i weryfikacja medyczna | lekarz | plik z RTG, potwierdzenie |
| Test na prawdziwych urządzeniach na `/pre/` | właściciel | lista poniżej odhaczona |

Lista urządzeń (`docs/URUCHOMIENIE_PRODUKCJI.md` pkt 4; emulacja i testowy WebKit tego nie zastępują):

- [ ] grubość i czytelność czcionek (iPhone);
- [ ] kontrast tytułu „Endodoncja mikroskopowa” w Safari (D-156);
- [ ] dolny pasek nie zasłania pól formularza (D-182);
- [ ] klawiatura w Safari na komputerze Mac, jeśli dostępny (D-195);
- [ ] tabela cennika w czytniku ekranu (D-193);
- [ ] menu, przełącznik języka, mapa i pinezka, „Wyznacz trasę” (iPhone i Android);
- [ ] zatwierdzenie widoku telefonu i komputera w obu językach (D-120).

### B. Domena, DNS, certyfikat, poczta i serwer (po właściwych zgodach)

| Zadanie | Kto | Zgoda |
|---|---|---|
| Odczyt konta | Claude | `odczyt` (D-307) |
| Domeny w panelu, delegacja DNS, certyfikaty | właściciel | DNS |
| Skrzynki, przekierowanie, SPF/DKIM/DMARC, umowa powierzenia | właściciel | poczta |
| Kod formularza poza `public_html` | Claude | `serwer` |
| Konfiguracja SMTP (hasło wpisuje właściciel), baza, cron | właściciel, Claude | `wiadomosci` |

Gotowe, gdy HTTPS działa na obu domenach, `status` po dobie jest poprawny, a `public_html` nie zawiera jeszcze strony gabinetu.

### C. Aktualizacja wydania – tylko to, co niezbędne

| Zmiana | Warunek |
|---|---|
| fotografia RTG (D-161, D-167) | zatwierdzony materiał |
| polityki PL i EN, ewentualnie mapa | odpowiedzi prawnika i Twoja akceptacja treści |
| `BlogPosting` z datą publikacji (D-074, D-192) | planowany dzień publikacji |
| objaśnienie znieczulenia lub poprawki medyczne | tylko jeśli wynikną z decyzji 2 i 5 |

Testy: kontrole wydania i zakres zmian; poziom C przed publikacją (D-168, D-195) z wykorzystaniem aktualnych wcześniejszych wyników. Gotowe, gdy zatwierdzisz sumę manifestu nowego wydania.

### D. Jedna publikacja PL i EN oraz kontrola na domenie

Sesja wg `docs/URUCHOMIENIE_PRODUKCJI.md` pkt 2: `strona` (właściciel, zakres `publikacja`), `porownaj`, `kontrola-prod.py --php`, kontrola 404 (D-299, D-301), jedna wiadomość PL i jedna EN, telefony na domenie. Narzędzie nie ma trybu ukrytego, więc zgoda na publikację (D-296) poprzedza wgranie strony.

### E. Indeksowanie i monitoring

Search Console i Bing (`sitemap.xml`), `status` po 24 h, przegląd wg `docs/MONITORING_PLAN.md`.

## 3. Poza ścieżką publikacji

HSTS po sprawdzeniu HTTPS; zabezpieczenie globalnego limitu 100 wysyłek (D-263); zapasowy gradient dla Safari starszego niż 16.2; GA4 (D-217), IQDental, galeria gabinetu (D-182), pełne strony „O mnie” (D-303), Z6.

## 4. Sprzeczności i nieaktualne zapisy w starszych dokumentach

Historii decyzji nie zmieniamy; obowiązuje nowsze źródło.

| Zapis | Obecnie |
|---|---|
| `WARUNKI_PUBLIKACJI.md`: „Wybór dostawcy SMTP” | rozstrzygnięte: SMTP Hostido (D-214, D-261) |
| `WARUNKI_PUBLIKACJI.md`: „`KD_KORZEN` ustawiony (np. `SetEnv`)” | wymóg układu `/pre/`; w układzie produkcyjnym zbędny |
| D-169: najpierw publikacja PL, potem EN | zastąpione przez D-296 (PL i EN razem) |
| `EN_PAKIET_AKCEPTACJI.md`: scalenie i wdrożenie EN jako otwarte (E-3) | wykonane; otwarta tylko akceptacja tekstów |
| `backend/README.md`: wdrożenie nieprzygotowane, wysyłka niepodłączona | backend jest na `/pre/` z zablokowaną wysyłką; produkcja nie |
