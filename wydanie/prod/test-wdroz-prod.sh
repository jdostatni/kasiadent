#!/usr/bin/env bash
# Próba lokalna projektu wdrożenia produkcyjnego na atrapie serwera. Nic poza nowym katalogiem roboczym nie jest zmieniane.
#   KD_PYTHON=… bash test-wdroz-prod.sh <wydanie-w-trybie> <pełne-wydanie> <NOWY-katalog-roboczy>
set -uo pipefail
cd "$(dirname "$0")"
WY=$1; PE=$2; R=$3
[ ! -e "$R" ] || { echo "katalog roboczy już istnieje"; exit 2; }
PY=${KD_PYTHON:?ścieżka Pythona}
mkdir -p "$R/home/domains/kasiadent.pl/public_html/.well-known"
R=$(cd "$R" && pwd -P); H="$R/home"; LIVE="$H/domains/kasiadent.pl/public_html"
echo "strona hostingu" > "$LIVE/index.html"; echo "token" > "$LIVE/.well-known/atrapa"
OK=0; BL=0
sprawdz() { if eval "$2"; then OK=$((OK + 1)); echo "  ok   $1"; else BL=$((BL + 1)); echo "  BŁĄD $1"; fi; }
stan() { (cd "$LIVE" && find . -type f | LC_ALL=C sort | xargs sha256sum | sha256sum); }

# serwer HTTP atrapy: adresy bez .html jak na Apache; plik „awaria” obok katalogu domowego wymusza 500
cat > "$R/serwer.py" <<'EOF'
import http.server, os, sys
baza, port = sys.argv[1], int(sys.argv[2])
class O(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=baza, **k)
    def do_GET(s):
        if os.path.exists(sys.argv[3]): s.send_response(500); s.end_headers(); return
        if not os.path.exists(s.translate_path(s.path)) and os.path.exists(s.translate_path(s.path + ".html")): s.path += ".html"
        super().do_GET()
    def log_message(s, *a): pass
http.server.ThreadingHTTPServer(("127.0.0.1", port), O).serve_forever()
EOF
"$PY" "$R/serwer.py" "$(cygpath -m "$LIVE" 2>/dev/null || echo "$LIVE")" 18411 "$(cygpath -m "$R" 2>/dev/null || echo "$R")/awaria" & S1=$!
trap 'kill $S1 2>/dev/null' EXIT
sleep 1
export KD_PROD_ADRES=http://127.0.0.1:18411
wdroz() { KD_PROD_LOKALNIE="$H" bash wdroz-prod.sh "$@" > "$R/log.txt" 2>&1; }
S0=$(stan)

env -u KD_PROD_LOKALNIE bash wdroz-prod.sh strona "$WY" > "$R/log.txt" 2>&1
sprawdz "bez atrapy: odmowa (kod 3), żadnego połączenia" '[ $? -eq 3 ]'
wdroz strona "$PE"
sprawdz "pełne wydanie zablokowane przed wysyłką" '[ $? -eq 2 ] && grep -q BLOKADA "$R/log.txt" && [ ! -e "$H/wydania" ] && [ "$(stan)" = "$S0" ]'
: > "$R/awaria"; wdroz strona "$WY"
sprawdz "pierwsze wdrożenie z awarią: strony hostingu nie wolno przywrócić → kod 4 i alarm" '[ $? -eq 4 ] && grep -q ALARM "$R/log.txt"'
mv "$R/awaria" "$R/awaria.1"
sleep 1; wdroz strona "$WY"
sprawdz "wydanie w trybie wdrożone i sprawdzone" '[ $? -eq 0 ] && grep -q blad-404 "$LIVE/o-mnie.html"'
sprawdz ".well-known zachowany w nowej wersji" '[ -f "$LIVE/.well-known/atrapa" ]'
S1STAN=$(stan)
: > "$R/awaria"; sleep 1; wdroz strona "$WY"
sprawdz "awaria kontroli po podmianie → przywrócona poprzednia zgodna wersja" '[ $? -eq 1 ] && grep -q "wycofanie do" "$R/log.txt" && [ "$(stan)" = "$S1STAN" ]'
mv "$R/awaria" "$R/awaria.2"
# pełna wersja podłożona na serwerze (z pominięciem skryptu): ani podmiana, ani wycofanie jej nie włączą
N=prod-nowe-20000101-000000-1
cp -r "$PE/public_html" "$H/wydania/$N"; tr -d '\r' < "$PE/manifest.sha256" | sed -E 's/^([0-9a-f]{64}) \*/\1  /' > "$H/wydania/$N.sha256"
for pol in "zamien $N" "zamien $N pelny" "przywroc $N" "przywroc $N pelny"; do
  cat ../pre/tryb.sh prod-serwer.sh | tr -d '\r' | HOME="$H" bash -s -- $pol > "$R/log.txt" 2>&1
  sprawdz "ręczne wywołanie serwera zablokowane: ${pol/$N/N}" '[ $? -eq 9 ] && grep -q BLOKADA "$R/log.txt" && [ "$(stan)" = "$S1STAN" ]'
done
wdroz wycofaj "$N"
sprawdz "rollback do pełnego wydania zablokowany" '[ $? -ne 0 ] && grep -q BLOKADA "$R/log.txt" && [ "$(stan)" = "$S1STAN" ]'
echo "pelny D-999" > "$R/tryb.txt"
KD_PROD_TRYB="$R/tryb.txt" wdroz strona "$PE"
sprawdz "tryb „pelny” bez decyzji → blokada" '[ $? -eq 2 ] && [ "$(stan)" = "$S1STAN" ]'
KD_PROD_TRYB="$R/brak.txt" wdroz strona "$PE"
sprawdz "brak pliku trybu → blokada" '[ $? -eq 2 ] && [ "$(stan)" = "$S1STAN" ]'
echo "### D-999 – Zakończenie trybu „Wykluczenie nazwiska”" > "$R/rejestr.md"
sleep 1; KD_PROD_TRYB="$R/tryb.txt" KD_PROD_REJESTR="$R/rejestr.md" wdroz strona "$PE"
sprawdz "po formalnej decyzji pełne wydanie przyjęte (odwracalność)" '[ $? -eq 0 ] && grep -q canonical "$LIVE/o-mnie.html"'
echo; echo "Zaliczone: $OK, niezaliczone: $BL"; [ "$BL" -eq 0 ]
