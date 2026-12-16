#!/usr/bin/env bash
# Sesja „wiadomości” (D-317) – uruchamia WŁAŚCICIEL we własnym terminalu, po utworzeniu skrzynki nadawcy w panelu:
#   & 'C:\Program Files\Git\bin\bash.exe' wydanie/prod/sesja-wiadomosci.sh
# Kolejno: konfiguracja (hasło SMTP wpisywane w ukrytym polu), próba logowania SMTP bez wysyłania, baza, cron, status.
# Wiersz „wiadomosci D-317” istnieje w autoryzacja.txt tylko na czas działania skryptu (usuwany także po błędzie).
# Można uruchomić ponownie: gotowe kroki są pomijane, błędne hasło wycofuje konfigurację. Hasło nie trafia do dziennika.
# Argument (opcjonalny): host SMTP; domyślnie nazwa serwera konta, zgodna z jego certyfikatem.
set -uo pipefail
cd "$(dirname "$0")"
HOST=${1:-host126812.xce.pl}
NADAWCA=formularz@kasiadent.pl
[ -n "${KD_PROD_LOKALNIE:-}" ] || [ -t 0 ] || { echo "STOP: ten skrypt uruchamia właściciel we własnym terminalu"; exit 3; }
AKTYWNE=$(tr -d '\r' < autoryzacja.txt | grep -Ev '^[[:space:]]*(#|$)' || true)
[ -z "$AKTYWNE" ] || [ "$AKTYWNE" = "wiadomosci D-317" ] || { echo "STOP: w autoryzacja.txt jest już aktywny wiersz – inna sesja nie została zamknięta"; exit 3; }

KOPIA=$(mktemp) && cp autoryzacja.txt "$KOPIA" || exit 1
if [ -n "$AKTYWNE" ]; then   # sam nasz wiersz = pozostałość po przerwanej sesji (np. zamknięte okno, sprzątanie się nie wykonało)
  grep -v '^wiadomosci D-317' autoryzacja.txt > "$KOPIA"
  cp "$KOPIA" autoryzacja.txt || exit 1
  echo "usunięto wiersz pozostały po przerwanej sesji"
fi
zamknij() { cp "$KOPIA" autoryzacja.txt && echo "autoryzacja „wiadomosci” usunięta" || echo "ALARM: usuń ręcznie wiersz „wiadomosci D-317” z wydanie/prod/autoryzacja.txt"; }
trap zamknij EXIT
trap 'exit 9' HUP INT TERM
echo "wiadomosci D-317" >> autoryzacja.txt

DZIENNIK_DIR=${KD_DZIENNIK_SESJI:-../../../kasiadent-witryna}
DZIENNIK="$DZIENNIK_DIR/sesja-wiadomosci-$(date +%Y%m%d-%H%M%S).txt"
[ -d "$DZIENNIK_DIR" ] || DZIENNIK=/dev/null
krok() { echo; echo "== $1"; }
wdroz() { bash wdroz-prod.sh "$@" 2>&1 | tee -a "$DZIENNIK"; return "${PIPESTATUS[0]}"; }

krok "stan przed sesją"
STAN=$(wdroz status) || { printf '%s\n' "$STAN"; echo "STOP: status niedostępny (klucz SSH w agencie? sesja serwera wykonana?)"; exit 1; }
printf '%s\n' "$STAN"

krok "konfiguracja SMTP"
if grep -q '^srodowisko=produkcja' <<< "$STAN"; then echo "konfiguracja już istnieje – pomijam"
else bash wdroz-prod.sh konfiguracja "$HOST" 465 ssl "$NADAWCA" "$NADAWCA" || { echo "STOP: konfiguracji nie utworzono"; exit 1; }; fi

krok "logowanie SMTP (bez wysyłania)"
if ! wdroz smtp-sprawdz; then
  wdroz konfiguracja-wycofaj
  echo "STOP: logowanie SMTP nieudane – konfigurację wycofano. Sprawdź skrzynkę $NADAWCA i hasło w panelu i uruchom skrypt ponownie."
  exit 1
fi

krok "baza limitów"
STAN=$(wdroz status) || exit 1
if grep -q 'magazyn_niezainicjowany' <<< "$STAN"; then wdroz inicjuj || exit 1; else echo "baza już istnieje – pomijam"; fi

krok "cron"
wdroz cron-wlacz || exit 1
echo "czekam 90 s na pierwsze uruchomienie crona…"
sleep "${KD_CZEKAJ:-90}"

krok "stan po sesji"
wdroz status || exit 1
echo; echo "GOTOWE. Publiczna strona i DNS bez zmian. Zapis: $DZIENNIK"
