# Wdrożenie mapy (wariant A) na `/pre/` – plan (2026-12-12)

**Status: przygotowany, niewykonany.** Wymaga scalenia PR i osobnej zgody właściciela. Nie obejmuje produkcji, `/test/`, poczty, DNS, aplikacji PHP ani crona.

## Zakres

`pre-mapa-20261212-b` (z `wykluczenie-20261212-mapa-b`): 115 plików, sitemap 32. Względem obecnego `/pre/` zmieniają się tylko `kontakt.html`, `en/contact.html` i `.htaccess` (CSP dla Kontaktu). Suma SHA-256 `manifest.sha256`: `7f911d65db344272b0361439fefdee9ec0e95e91f231b79ceeb256f98846d070`.

## Kolejność

Jak w `docs/PLAN_WDROZENIA_PRE_WYKLUCZENIE.md` (pkt 3–5), z `$war = …/pre-mapa-20261212-b`:

1. `main` = `origin/main`, suma manifestu, `wykluczenie_nazwiska.py blokada "$war/pre"`, klucz SSH w agencie.
2. `rozpoznanie`, `diagnoza`, `lista`; odcisk `/test/`; `/pre/` bez hasła 401.
3. `bash wydanie/pre/wdroz-pre.sh strona $war`.
4. `kontrola-wykluczenia.py`, `kontrola-pre.py`, `kontrola-bez-hasla.py`, `diagnoza`.
5. Dodatkowo (z hasłem): na `/pre/kontakt` i `/pre/en/contact` widać mapę, przycisk trasy otwiera trasę do punktu, nagłówek CSP zawiera `frame-src https://www.google.com`; na innej stronie `frame-src 'none'`. **LiteSpeed:** potwierdzić, że wyjątek w `FilesMatch` działa dla adresów bez `.html` – lokalnie sprawdzono na Apache.

## Awaria i wycofanie

- Mapa się nie wyświetla (CSP): strona działa, przycisk trasy działa; poprawić i wdrożyć ponownie albo wycofać.
- Wycofanie: `lista`, potem `wycofaj <pre-poprzednie-…>` z tego wdrożenia. Poprzednia wersja jest w trybie wykluczenia, więc blokada jej nie zatrzyma.
- Nie wycofywać do `pre-poprzednie-20261212-180909` (pełne strony O mnie – zablokowane).
- Błąd ochrony hasłem lub wyciek treści: `wylacz`.

## Uwaga o prywatności

`/pre/` jest za hasłem, więc z Google połączą się tylko osoby testujące. Publikacja publiczna czeka na ocenę prawną (`docs/WARUNKI_PUBLIKACJI.md`).
