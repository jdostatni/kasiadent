# Etap Hostido /pre/ – stan Z1–Z5 i podsumowanie (2026-12-07)

Środowisko przedprodukcyjne `https://host126812.xce.pl/pre/` (D-297): hasło Basic Auth, `noindex`, wymuszone HTTPS, tryb testowy z zablokowaną wysyłką poczty. Szczegóły testów: `docs/archiwum/AUDYT_PRE_BEZPIECZENSTWO.md`, pkt 8–11. Plan: `docs/archiwum/PLAN_PREPRODUKCJA_HOSTIDO.md`.

## Stan etapów

| Etap | Stan | Najważniejsze wyniki |
|---|---|---|
| Z1 – rozpoznanie | wykonany | PHP 8.3.37 z `pdo_sqlite`, `mbstring`, `openssl`; cron dostępny (PATH crona zaczyna się od PHP 7.4, więc wymagana ścieżka bezwzględna PHP 8.3); CageFS bez `/dev/fd` (poprawka PR #48) |
| Z2 – narzędzia | wykonany | `wydanie/pre/` (wdrażanie, wycofanie, kontrole), wariant budowany przez `wydanie/przedprodukcja.py`; PR #47 |
| Z3 – strona statyczna | wykonany | 401 bez hasła; HTTPS; noindex, nagłówki bezpieczeństwa, CSP; gzip/brotli; cache i 304; 301 dla `.html` i ukośnika; 404 ze stroną witryny (poprawka LiteSpeed, PR #49) |
| Z4 – PHP i formularz | wykonany | aplikacja poza `public_html` w zasięgu `open_basedir` (PR #49); formularz: 405/415/403/413/422, 503 „wysylka” bez wysłania wiadomości, 429 po limicie; przeglądarka desktop i mobile bez błędów CSP |
| Z5 – cron | wykonany | jeden wpis co minutę z PHP 8.3; po zatrzymaniu formularz 503 „awaria”, po wznowieniu działa; kontrola po dobie: 2026-12-08 |
| Z6 – porządek | **niezatwierdzony** | nie wykonano |

## Stan na serwerze
- `/pre/` = wariant `pre-20261207-d` (kod `main` 6ecfa67). Aplikacja: `~/domains/host126812.xce.pl/kasiadent-pre/` (700/600).
- Konfiguracja testowa: `srodowisko_test=true`, `wysylka_zablokowana=true`, `cron_wymagany=true`. Używane były tylko fikcyjne dane.
- Diagnostyka PHP wyłączona. Kopie, wycofane wersje i pozostałości prób są w `~/wydania` (nic nie usuwano).
- `/test/` bez zmian: odcisk przed i po wszystkich operacjach identyczny.
- Bez zmian: DNS, prawdziwa poczta, produkcyjna baza. Witryna nie jest publiczna.

## Decyzje i PR etapu
- D-296 (publikacja tylko PL + EN razem), D-297 (plan /pre/, zgody Z1–Z5), D-298 (plik haseł 644 + bcrypt), D-299 (zakończenie Z4–Z5, odstępstwo LiteSpeed dla `/404.html`).
- PR #47, #48, #49, #50 – scalone.

## Wnioski dla produkcji
- Aplikacja w `~/domains/<domena>/…`, poza `public_html` (inaczej `open_basedir` blokuje PHP).
- Cron z bezwzględną ścieżką `/opt/alt/php83/usr/bin/php`.
- Plik haseł (jeśli potrzebny) tylko 644 – LiteSpeed nie odczyta 600/640.
- `.htaccess` z `wydanie/optymalizuj.py` (reguły 404 dla LiteSpeed). LiteSpeed buforuje `.htaccess` ok. 60–80 s – kontrole po zmianie dopiero po tym czasie.
- Odstępstwo `/404.html` → sprawdzić na docelowej domenie (D-299, `docs/archiwum/WARUNKI_PUBLIKACJI.md`).

## Otwarte
- Kontrola crona po 24 h (2026-12-08): `status`, `diagnoza`, liczba wpisów crona, odcisk `/test/`; bez testów wymagających hasła.
- Warunki publikacji: `docs/archiwum/WARUNKI_PUBLIKACJI.md` (RODO, poczta, DNS, kopie, wersja EN).
