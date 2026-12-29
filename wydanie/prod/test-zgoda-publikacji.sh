#!/usr/bin/env bash
# Testy wyboru zgody na publikację (zgoda_na_wydanie w ../pre/komplet.sh). Bez sieci i bez serwera.
set -u
cd "$(dirname "$0")"; . ../pre/komplet.sh
R=$(mktemp); OK=0; BL=0
A=$(printf 'a%.0s' {1..64}); B=$(printf 'b%.0s' {1..64})
wpis() { printf '### %s – Hostido produkcja: publikacja%s\n- manifest `%s`\n- **Status:** %s\n\n' "$1" "${4:-}" "$2" "${3:-Zatwierdzona}"; }
spr() {   # $1 opis, $2 oczekiwany D-NNN (puste = odmowa), $3 suma
  local w; w=$(zgoda_na_wydanie "$R" "$3") || w=""
  if [ "$w" = "$2" ]; then OK=$((OK+1)); else BL=$((BL+1)); echo "BŁĄD: $1 (otrzymano „$w”)"; fi
}
wpis D-1 "$A" > "$R"
spr "zatwierdzona, właściwa suma" D-1 "$A"
spr "suma wielkimi literami" D-1 "$(tr a A <<< "$A")"
spr "inna suma" "" "$B"
spr "pusta suma" "" ""
{ wpis D-1 "$A"; wpis D-2 "$B"; } > "$R"
spr "najnowsza wygrywa" D-2 "$B"
spr "starsza zgoda nie wystarcza" "" "$A"
{ wpis D-1 "$A"; wpis D-2 "$B" Zatwierdzona " biogramu"; } > "$R"
spr "dopisek w nagłówku: bez cofania do starszej (sprawa D-359)" "" "$A"
spr "dopisek w nagłówku: odmowa także dla nowej sumy" "" "$B"
{ wpis D-1 "$A"; wpis D-2 "$B" Propozycja; } > "$R"
spr "najnowsza niezatwierdzona" "" "$B"
spr "niezatwierdzona nie otwiera starszej" "" "$A"
printf '### D-3 – Hostido produkcja: publikacja\n- %s\n- %s\n- **Status:** Zatwierdzona\n' "$A" "$B" > "$R"
spr "dwie różne sumy we wpisie" "" "$A"
printf '### D-3 – Hostido produkcja: publikacja\n- **Status:** Zatwierdzona\n' > "$R"
spr "wpis bez sumy" "" "$A"
{ wpis D-1 "$A"; printf '### D-2 – Inna sprawa\n- %s\n' "$B"; } | sed 's/$/\r/' > "$R"
spr "CRLF i późniejszy niezwiązany wpis" D-1 "$A"
: > "$R"; spr "pusty rejestr" "" "$A"
echo "Zaliczone: $OK, niezaliczone: $BL"; [ "$BL" -eq 0 ]
