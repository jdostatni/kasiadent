#!/usr/bin/env bash
# PUBLIKACJA strony PL + EN – uruchamia właściciel we własnym terminalu (PowerShell), po zatwierdzeniu wpisu
# „### D-NNN – Hostido produkcja: publikacja” w docs/DECISIONS.md (najnowszy taki wpis, z sumą SHA-256 wydania):
#   & 'C:\Program Files\Git\bin\bash.exe' C:\Kuguar\Strona\kasiadent\wydanie\prod\sesja-publikacja.sh KATALOG SUMA [przed-dns]
# Wycofanie (przywraca zapisaną kopię z ~/wydania): sesja-publikacja.sh wycofaj prod-poprzednie-…
# Skrypt sam odczytuje odcisk bieżącego public_html, publikuje (po wpisaniu PUBLIKUJ), porównuje pliki i usuwa autoryzację.
set -uo pipefail
cd "$(dirname "$0")"
W=${1:?katalog wydania}; S=${2:?suma manifestu zatwierdzonego wydania}; TRYB_DNS=${3:-}
[[ "$TRYB_DNS" =~ ^(przed-dns)?$ ]] || { echo "STOP: trzeci argument może być tylko „przed-dns”"; exit 2; }
[ -n "${KD_PROD_LOKALNIE:-}" ] || [ -t 0 ] || { echo "STOP: ten skrypt uruchamia właściciel we własnym terminalu"; exit 3; }
. ../pre/komplet.sh
REJESTR=../../docs/DECISIONS.md
[ -n "${KD_PROD_LOKALNIE:-}" ] && REJESTR=${KD_PROD_REJESTR:-$REJESTR}
D=""
if [ "$W" = wycofaj ]; then   # wycofanie: dowolna zatwierdzona zgoda na publikację (bez sumy)
  for n in $(sed -n 's/^### \(D-[0-9]*\) – Hostido produkcja: publikacja\r*$/\1/p' "$REJESTR"); do
    wpis_zatwierdzony "$REJESTR" "$n" 'Hostido produkcja: publikacja' && D=$n
  done
  [ -n "$D" ] || { echo "STOP: brak zatwierdzonej decyzji „Hostido produkcja: publikacja” – nic nie zrobiono"; exit 3; }
else
  D=$(zgoda_na_wydanie "$REJESTR" "$S") || { echo "STOP: najnowsza decyzja „Hostido produkcja: publikacja” nie zatwierdza wydania o sumie $S (wymagane: dokładny nagłówek, „Zatwierdzona”, ta sama suma SHA-256) – nic nie zrobiono"; exit 3; }
fi
echo "zgoda na publikację: $D"
[ -z "$(tr -d '\r' < autoryzacja.txt | grep -Ev '^[[:space:]]*(#|$)' || true)" ] || { echo "STOP: w autoryzacja.txt jest już aktywny wiersz – inna sesja nie została zamknięta"; exit 3; }
KOPIA=$(mktemp) && cp autoryzacja.txt "$KOPIA" || exit 1
zamknij() { cp "$KOPIA" autoryzacja.txt && echo "autoryzacja publikacji usunięta" || echo "ALARM: usuń ręcznie wiersz „publikacja $D” z wydanie/prod/autoryzacja.txt"; }
trap zamknij EXIT
trap 'exit 9' HUP INT TERM
echo "publikacja $D" >> autoryzacja.txt

DZIENNIK_DIR=${KD_DZIENNIK_SESJI:-../../../kasiadent-witryna}
DZIENNIK="$DZIENNIK_DIR/sesja-publikacja-$(date +%Y%m%d-%H%M%S).txt"
[ -d "$DZIENNIK_DIR" ] || DZIENNIK=/dev/null
if [ "$W" = wycofaj ]; then
  bash wdroz-prod.sh wycofaj "$S" | tee -a "$DZIENNIK"
  K=${PIPESTATUS[0]}
  [ "$K" = 0 ] || echo "Kod $K. Jeśli przywrócono stronę zastępczą, komunikat o braku /o-mnie jest oczekiwany – stan potwierdzi odczyt „rozpoznanie”."
  exit "$K"
fi
echo "== stan serwera przed publikacją"
ODCZYT=$(bash wdroz-prod.sh rozpoznanie) || { echo "$ODCZYT"; echo "STOP: nie udało się odczytać serwera – nic nie zmieniono"; exit 1; }
ODCISK=$(sed -n 's/^stan_public_html=\([0-9a-f]\{64\}\).*/\1/p' <<< "$ODCZYT")
printf '%s\n' "$ODCZYT" >> "$DZIENNIK"
[ -n "$ODCISK" ] || { echo "STOP: brak odcisku public_html – nic nie zmieniono"; exit 1; }
bash wdroz-prod.sh strona "$W" "$S" "$ODCISK" $TRYB_DNS | tee -a "$DZIENNIK"   # pytanie o PUBLIKUJ idzie na terminal
K=${PIPESTATUS[0]}
[ "$K" = 0 ] || { echo "PUBLIKACJA NIEUDANA (kod $K) – przeczytaj komunikat powyżej"; exit "$K"; }
echo "== porównanie plików na serwerze z wydaniem"
bash wdroz-prod.sh porownaj "$W" | tee -a "$DZIENNIK"
[ "${PIPESTATUS[0]}" = 0 ] || exit 1
echo "OPUBLIKOWANO. Dziennik: $DZIENNIK"
