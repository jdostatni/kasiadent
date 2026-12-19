# Harmonogram do publikacji (stan: 2026-12-14)

Plan roboczy. Nie zmienia zasad zgód ani decyzji. Otwarte decyzje: `docs/archiwum/DECYZJE_PRZED_PUBLIKACJA.md`.

## 1. Co jest zrobione (nie powtarzamy)

| Obszar | Stan i dowód |
|---|---|
| Strona PL i EN, cennik od 01.12.2026, mapa, tryb „Wykluczenie nazwiska” | na chronionym `/pre/` (`docs/archiwum/PLAN_WDROZENIA_PRE_CENNIK.md`) |
| Formularz i backend | testy lokalne i na `/pre/` (wysyłka zablokowana) |
| Cron i środowisko testowe | Z1–Z5 (`docs/archiwum/PODSUMOWANIE_PRE_HOSTIDO.md`) |
| SEO techniczne, wydajność, obraz OG | zamknięte (D-286, D-289, D-295) |
| Narzędzia wdrożenia z blokadą połączenia (atrapa) | scalone (`docs/archiwum/WDROZENIE_PRODUKCYJNE.md`) |
| WebKit i Firefox 157, wydanie PL i EN | 1160 kontroli każdy, formularz 11/11 |
| Umowa powierzenia, kopie, logi, zdjęcie RTG | D-307–D-310 |
| Ocena prawna: Gmail, mapa, dane identyfikacyjne, formularz i polityka | D-312–D-315 (przekazane przez właściciela) |

## 2. Etapy

### A. Odczyt Hostido i domeny na koncie

| Zadanie | Kto | Zgoda |
|---|---|---|
| dodanie `kasiadent.pl` i wskaźnika `drkasiadent.pl`, bez zmiany DNS | właściciel | własna czynność w panelu |
| `rozpoznanie` i `lista`, zapis stanu początkowego | Claude | `odczyt` (D-311) |

Gotowe, gdy znamy ścieżki, PHP, cron, uprawnienia i zawartość konta.

### B. DNS, SSL, poczta, aplikacja i cron

| Zadanie | Kto | Zgoda |
|---|---|---|
| delegacja DNS, certyfikaty | właściciel | DNS |
| skrzynki, przekierowanie, SPF/DKIM/DMARC | właściciel | poczta |
| kod formularza poza `public_html` – **wykonane 2026-12-14** | Claude | `serwer` (D-316) |
| konfiguracja SMTP (hasło wpisuje właściciel), baza, cron | właściciel, Claude | `wiadomosci` |

Gotowe, gdy HTTPS działa na obu domenach, `status` po dobie jest poprawny, a `public_html` nie zawiera jeszcze strony gabinetu.

### C. Ostateczne treści i jedno wydanie PL + EN

| Zmiana (tylko wymagane) | Warunek |
|---|---|
| finalne polityki PL i EN | akceptacja właściciela |
| `BlogPosting` z datą publikacji | planowany dzień publikacji |
| poprawki z zatwierdzonych decyzji (np. znieczulenie, weryfikacja medyczna) | tylko jeśli wystąpią |

Zdjęcie RTG bez zmian (D-310). Testy w zakresie zmian, z wykorzystaniem wcześniejszych wyników (D-168). Gotowe, gdy zatwierdzisz sumę manifestu wydania.

### D. Jedna kontrolowana publikacja z testami

Sesja wg `docs/archiwum/URUCHOMIENIE_PRODUKCJI.md` pkt 2. Narzędzie nie ma trybu ukrytego, więc zgoda na publikację (D-296) poprzedza wgranie strony.

Na prawdziwych urządzeniach – przed publikacją na `/pre/` (wymóg D-156, D-182, D-195), po publikacji krótko na domenie:

- [ ] grubość i czytelność czcionek (iPhone);
- [ ] kontrast tytułu „Endodoncja mikroskopowa” w Safari (D-156);
- [ ] dolny pasek nie zasłania pól formularza (D-182);
- [ ] klawiatura w Safari na komputerze Mac, jeśli dostępny (D-195);
- [ ] tabela cennika w czytniku ekranu (D-193);
- [ ] menu, przełącznik języka, mapa i pinezka, „Wyznacz trasę” (iPhone i Android);
- [ ] widok telefonu i komputera w obu językach (D-120).

Na domenie: `porownaj`, `kontrola-prod.py --php`, kontrola 404 (D-299, D-301), jedna wiadomość PL i jedna EN.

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
