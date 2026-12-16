# Decyzje przed publikacją (stan: 2026-12-16)

Jedno miejsce na otwarte sprawy właściciela. Propozycje nie są zatwierdzonymi decyzjami; do `docs/DECISIONS.md` trafiają po Twojej odpowiedzi.

## 1. Rozstrzygnięte – nie wracamy do tego

- Umowa powierzenia, kopie, ModSecurity, zdjęcie RTG (D-307–D-310); ocena prawna Gmaila, mapy, danych identyfikacyjnych, formularza i polityki (D-312–D-315).
- Bez Google Analytics (D-217), bez pełnych stron „O mnie” (D-303), poczta wg D-261.
- Polityki PL i EN (D-319), teksty EN (D-320), weryfikacja medyczna (D-321), prawa do zdjęć (D-322), bez FAQ (D-323), CEIDG (D-324), cennik bez dodatkowej konsultacji prawnej (D-325), znieczulenie 50 zł dodatkowo (D-326).
- Izolacja PHP zgodna z zapleczem formularza (sonda D-318).

## 2. Otwarte

| Nr | Sprawa | Propozycja |
|---|---|---|
| 1 | **Brzmienie objaśnienia znieczulenia** w cenniku PL i EN (D-326). | „Akceptuję zdanie o znieczuleniu” – tekst w `docs/CENNIK_2026-12.md`. |
| 2 | **Limit formularza** wobec limitu Hostido 20 wiadomości dziennie dla konta. Dziś 100/24 h (D-263). | 8 wysyłek na 24 h; zatwierdzenie po pomiarze licznika przy próbie poczty (po przełączeniu DNS). Do tego czasu formularz nie jest publiczny. |
| 3 | **`datePublished` artykułów bloga** (D-074, D-192). | Data podana przy wyborze terminu publikacji. |
| 4 | **Zgody produkcyjne:** sesja SMTP, SQLite i cron (D-317, uruchamia właściciel); wyłączenie DNSSEC; zmiana serwerów nazw; publikacja PL + EN (D-296). | Każda osobno, w tej kolejności. |
