# Decyzje przed publikacją (stan: 2026-12-16)

Jedno miejsce na otwarte sprawy właściciela. Propozycje nie są zatwierdzonymi decyzjami; do `docs/DECISIONS.md` trafiają po Twojej odpowiedzi.

## 1. Rozstrzygnięte – nie wracamy do tego

- Umowa powierzenia, kopie, ModSecurity, zdjęcie RTG (D-307–D-310); ocena prawna Gmaila, mapy, danych identyfikacyjnych, formularza i polityki (D-312–D-315).
- Bez Google Analytics (D-217), bez pełnych stron „O mnie” (D-303), poczta wg D-261.
- Polityki PL i EN (D-319), teksty EN (D-320), weryfikacja medyczna (D-321), prawa do zdjęć (D-322), bez FAQ (D-323), CEIDG (D-324), cennik bez dodatkowej konsultacji prawnej (D-325), znieczulenie 50 zł dodatkowo (D-326) z zatwierdzonym dopiskiem (D-327).
- Narzędzia publikacji: PR #81 scalony za zgodą właściciela 2026-12-16 (`main` = `edc57fd`); bez publikacji i bez wysyłki.
- Limit formularza 8/24 h (D-329, wdrożony 2026-12-16); data artykułów = dzień uruchomienia (D-331); SMTP, baza i cron skonfigurowane (D-317).
- Izolacja PHP zgodna z zapleczem formularza (sonda D-318).

## 2. Otwarte

| Nr | Sprawa | Propozycja |
|---|---|---|
| 1 | **DKIM** – zgoda na zmianę rekordu `x._domainkey` w AfterMarket (D-334). Rekordy obu domen ustawione 18.12. | `docs/archiwum/INSTRUKCJA_WLASCICIELA.md`, „DKIM – naprawa”. |
| 2 | **Próba poczty** (wysyłka fikcyjnej wiadomości). | Po etapie 1 instrukcji; uruchomienie skryptu przez właściciela jest zgodą. |
| 3 | **Publikacja PL + EN** (D-296), potem przełączenie rekordów A. | Po udanej próbie poczty. |
