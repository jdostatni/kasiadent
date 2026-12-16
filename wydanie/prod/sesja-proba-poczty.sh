#!/usr/bin/env bash
# Próba poczty i zabezpieczeń formularza na produkcji – uruchamia właściciel we własnym terminalu (PowerShell):
#   & 'C:\Program Files\Git\bin\bash.exe' C:\Kuguar\Strona\kasiadent\wydanie\prod\sesja-proba-poczty.sh pl
# Argument: pl albo en. Wysyła JEDNĄ fikcyjną wiadomość (po wpisaniu WYSLIJ). Wiersz „wiadomosci D-317” istnieje tylko na czas działania.
set -uo pipefail
cd "$(dirname "$0")"
J=${1:-pl}
[[ "$J" =~ ^(pl|en)$ ]] || { echo "STOP: język pl albo en"; exit 2; }
[ -n "${KD_PROD_LOKALNIE:-}" ] || [ -t 0 ] || { echo "STOP: ten skrypt uruchamia właściciel we własnym terminalu"; exit 3; }
AKTYWNE=$(tr -d '\r' < autoryzacja.txt | grep -Ev '^[[:space:]]*(#|$)' || true)
[ -z "$AKTYWNE" ] || [ "$AKTYWNE" = "wiadomosci D-317" ] || { echo "STOP: w autoryzacja.txt jest już aktywny wiersz – inna sesja nie została zamknięta"; exit 3; }
KOPIA=$(mktemp) && grep -v '^wiadomosci D-317' autoryzacja.txt > "$KOPIA" || exit 1
zamknij() { cp "$KOPIA" autoryzacja.txt && echo "autoryzacja „wiadomosci” usunięta" || echo "ALARM: usuń ręcznie wiersz „wiadomosci D-317” z wydanie/prod/autoryzacja.txt"; }
trap zamknij EXIT
trap 'exit 9' HUP INT TERM
echo "wiadomosci D-317" >> autoryzacja.txt

DZIENNIK_DIR=${KD_DZIENNIK_SESJI:-../../../kasiadent-witryna}
DZIENNIK="$DZIENNIK_DIR/sesja-proba-poczty-$(date +%Y%m%d-%H%M%S).txt"
[ -d "$DZIENNIK_DIR" ] || DZIENNIK=/dev/null
echo "== zabezpieczenia formularza (nic nie wysyła)"
bash wdroz-prod.sh formularz-odrzucenia 2>&1 | tee -a "$DZIENNIK"
[ "${PIPESTATUS[0]}" = 0 ] || { echo "STOP: kontrola zabezpieczeń nieudana – wiadomości nie wysłano"; exit 1; }
echo
echo "Zapisz teraz w DirectAdmin licznik wysłanych dziś wiadomości, potem potwierdź wysyłkę."
bash wdroz-prod.sh formularz-proba "$J" | tee -a "$DZIENNIK"   # pytanie o WYSLIJ idzie prosto na terminal
[ "${PIPESTATUS[0]}" = 0 ] || { echo "STOP: wiadomości nie wysłano"; exit 1; }
echo
echo "Za 2–3 minuty: odczytaj licznik w DirectAdmin i sprawdź w Gmailu „Pokaż oryginał” (SPF, DKIM, DMARC)."
