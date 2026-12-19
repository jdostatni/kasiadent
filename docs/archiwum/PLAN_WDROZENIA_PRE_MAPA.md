# Wdrożenie mapy (wariant A) na `/pre/` – plan (2026-12-12)

**Status: wykonany na `/pre/` 2026-12-13 za zgodą właściciela (wyniki poniżej).** Kolejne uruchomienie wymaga osobnej zgody; ten dokument jej nie zastępuje. Nie obejmuje produkcji, `/test/`, poczty, DNS, aplikacji PHP ani crona.

## Zakres

`pre-mapa-20261213-a` (z `wykluczenie-20261213-mapa`): 115 plików, sitemap 32. Względem obecnego `/pre/` zmieniają się tylko `kontakt.html`, `en/contact.html` i `.htaccess` (CSP dla Kontaktu). Suma SHA-256 `manifest.sha256`: `cdabace0b72ce061557b9d25fe9cd9a57ad2ded0c1ca1538dbb4ac1af2792dfc`.

## Kolejność

Jak w `docs/archiwum/PLAN_WDROZENIA_PRE_WYKLUCZENIE.md` (pkt 3–5), z `$war = …/pre-mapa-20261213-a`:

1. `main` = `origin/main`, suma manifestu, `wykluczenie_nazwiska.py blokada "$war/pre"`, klucz SSH w agencie.
2. `rozpoznanie`, `diagnoza`, `lista`; odcisk `/test/`; `/pre/` bez hasła 401.
3. `bash wydanie/pre/wdroz-pre.sh strona $war`.
4. `kontrola-wykluczenia.py`, `kontrola-pre.py`, `kontrola-bez-hasla.py`, `diagnoza`.
5. Dodatkowo (z hasłem): na `/pre/kontakt` i `/pre/en/contact` widać mapę z wizytówką (kod plus, D-305), przycisk trasy strony otwiera trasę do dokładnego punktu; nagłówek CSP Kontaktu zawiera `frame-src https://www.google.com`, a innej strony `frame-src 'none'`. Na prawdziwym telefonie sprawdzić wizytówkę i przewijanie palcem po mapie. **LiteSpeed:** potwierdzić, że wyjątek w `FilesMatch` działa dla adresów bez `.html` – lokalnie sprawdzono na Apache.

## Awaria i wycofanie

- Mapa się nie wyświetla (CSP): strona działa, przycisk trasy działa; poprawić i wdrożyć ponownie albo wycofać.
- Wycofanie: `lista`, potem `wycofaj <pre-poprzednie-…>` z tego wdrożenia. Poprzednia wersja jest w trybie wykluczenia, więc blokada jej nie zatrzyma.
- Nie wycofywać do `pre-poprzednie-20261212-180909` (pełne strony O mnie – zablokowane).
- Błąd ochrony hasłem lub wyciek treści: `wylacz`.

## Uwaga o prywatności

`/pre/` jest za hasłem, więc z Google połączą się tylko osoby testujące. Publikacja publiczna czeka na ocenę prawną (`docs/archiwum/WARUNKI_PUBLIKACJI.md`).

## Wykonanie (2026-12-13, `main` = `ed05b81`)

Wdrożono `pre-mapa-20261213-a` (godz. 18:03). Poprzednie wydanie (tryb „wykluczenie”): `~/wydania/pre-poprzednie-20261213-180342`, poza katalogiem WWW. Wycofanie i wyłączenie awaryjne nie były potrzebne.

| Kontrola na Hostido (LiteSpeed) | Wynik |
|---|---|
| Przed wdrożeniem: `/pre/` a `pre-wn-20261212-a` | bajtowo zgodne (115 plików) |
| Po wdrożeniu: `/pre/` a manifest wydania | bajtowo zgodne (115 plików); zmienione tylko `kontakt.html`, `en/contact.html`, `.htaccess` |
| `kontrola-wykluczenia.py` | OK |
| `kontrola-pre.py` | 32/32 |
| `kontrola-bez-hasla.py` | 936 zapytań bez hasła, żadnej treści witryny |
| CSP | jedna polityka na stronę; Kontakt PL i EN `frame-src https://www.google.com`, 36 pozostałych `'none'` |
| Przeglądarka (Edge; komputer i emulacja telefonu, PL i EN) | 160 sprawdzeń bez błędu: mapa, wizytówka, trasa, konsola, przewijanie poziome, 38 stron, nawigacja |
| `/test/`, aplikacja PHP, konfiguracja, cron | identyczne przed i po; wysyłka nadal zablokowana |
| Baza limitów | 0 wpisów przed i po; zmienione tylko znaczniki czasu pracy crona |

`kontakt-wyslij.php` z hasłem nie wywoływano (dopisałby wiersz do dziennika). Obie strony 404 → 200 tuż po obsłużeniu 404 to znane odstępstwo D-299.

**Niewykonane:** test na prawdziwym telefonie, Safari, Firefox.
