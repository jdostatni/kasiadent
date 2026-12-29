#!/usr/bin/env bash
# Próba lokalna projektu wdrożenia produkcyjnego na atrapie serwera. Nic poza nowym katalogiem roboczym nie jest zmieniane.
#   KD_PYTHON=… bash test-wdroz-prod.sh <pełne-wydanie> <wydanie-bez-pełnych-O-mnie> <NOWY-katalog-roboczy>
# Awarie wstrzykiwane są funkcjami powłoki (mv, tar) dziedziczonymi przez część serwerową. Sprawdzany jest stan plików, nie tylko komunikaty.
set -uo pipefail
cd "$(dirname "$0")"
WY=$(cd "$1" && pwd); PE=$(cd "$2" && pwd); R=$3
[ ! -e "$R" ] || { echo "katalog roboczy już istnieje"; exit 2; }
PY=${KD_PYTHON:?ścieżka Pythona}
mkdir -p "$R/home/domains/kasiadent.pl/public_html/.well-known"
R=$(cd "$R" && pwd -P); H="$R/home"; LIVE="$H/domains/kasiadent.pl/public_html"; W="$H/wydania"
echo "strona hostingu" > "$LIVE/index.html"; echo "token" > "$LIVE/.well-known/atrapa"
OK=0; BL=0
sprawdz() { if eval "$2"; then OK=$((OK + 1)); echo "  ok   $1"; else BL=$((BL + 1)); echo "  BŁĄD $1 (kod=$K)"; sed -n '1,6p' "$R/log.txt" | sed 's/^/         /'; fi; }
stan() { (cd "$LIVE" 2>/dev/null && find . -type f | LC_ALL=C sort | xargs sha256sum | sha256sum) || echo brak-public_html; }
suma() { sha256sum "$1/manifest.sha256" | cut -c1-64; }
manifest() { (cd "$1/public_html" && find . -type f | sed 's#^\./##' | LC_ALL=C sort | tr '\n' '\0' | xargs -0 sha256sum | sed 's/ \*/  /') > "$1/manifest.sha256"; }
kopia() { mkdir -p "$R/zle/$1"; cp -r "$WY/public_html" "$WY/manifest.sha256" "$R/zle/$1/"; echo "$R/zle/$1"; }

# serwer HTTP atrapy: adresy bez .html jak na Apache; plik „awaria” obok katalogu domowego wymusza 500
cat > "$R/serwer.py" <<'EOF'
import http.server, os, sys
baza, port = sys.argv[1], int(sys.argv[2])
class O(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=baza, **k)
    def do_GET(s):
        if os.path.exists(sys.argv[3]): s.send_response(500); s.end_headers(); return
        if not os.path.exists(s.translate_path(s.path)) and os.path.exists(s.translate_path(s.path + ".html")):
            stare = os.path.join(os.path.dirname(sys.argv[3]), "opoznienie")   # tyle żądań serwer stosuje jeszcze stare reguły
            n = int(open(stare).read()) if os.path.exists(stare) else 0
            if n > 0:
                open(stare, "w").write(str(n - 1)); s.send_response(404); s.end_headers(); return
            s.path += ".html"
        super().do_GET()
    def log_message(s, *a): pass
http.server.ThreadingHTTPServer(("127.0.0.1", port), O).serve_forever()
EOF
"$PY" "$R/serwer.py" "$(cygpath -m "$LIVE" 2>/dev/null || echo "$LIVE")" 18411 "$(cygpath -m "$R" 2>/dev/null || echo "$R")/awaria" & S1=$!
trap 'kill $S1 2>/dev/null' EXIT
sleep 1
export KD_PROD_ADRES=http://127.0.0.1:18411
K=0
wdroz() { KD_PROD_LOKALNIE="$H" bash wdroz-prod.sh "$@" > "$R/log.txt" 2>&1; K=$?; }
odcisk() { local o; o=$(cat ../pre/komplet.sh prod-serwer.sh | tr -d '\r' | HOME="$H" bash -s -- stan 2>/dev/null); [[ "$o" =~ ^[0-9a-f]{64}$ ]] || o=$(printf '%064d' 0); echo "$o"; }
wyd() { wdroz strona "$1" "$(suma "$1")" "$(odcisk)"; }
S0=$(stan)

echo "== odmowy przed wysyłką"
env -u KD_PROD_LOKALNIE bash wdroz-prod.sh strona "$WY" "$(suma "$WY")" "$(printf '%064d' 1)" < /dev/null > "$R/log.txt" 2>&1; K=$?
sprawdz "bez atrapy: odmowa (kod 3), żadnego połączenia" '[ $K -eq 3 ]'
wyd "$PE"
sprawdz "wydanie bez pełnych stron O mnie zablokowane przed wysyłką" '[ $K -eq 2 ] && grep -q BLOKADA "$R/log.txt" && [ ! -e "$W" ] && [ "$(stan)" = "$S0" ]'
wdroz strona "$WY"
sprawdz "bez sumy zatwierdzonego manifestu: odmowa" '[ $K -eq 2 ] && [ ! -e "$W" ] && [ "$(stan)" = "$S0" ]'
wdroz strona "$WY" "$(suma "$PE")"
sprawdz "niezatwierdzone wydanie (inna suma manifestu): odmowa" '[ $K -eq 2 ] && [ ! -e "$W" ] && [ "$(stan)" = "$S0" ]'
KD_PROD_ADRES=http://127.0.0.1:1 wyd "$WY"
sprawdz "adres kontroli nie odpowiada (DNS, certyfikat, serwer): odmowa przed wysyłką" '[ $K -eq 2 ] && grep -q "nie odpowiada" "$R/log.txt" && [ ! -e "$W" ] && [ "$(stan)" = "$S0" ]'
KD_PROD_IP=10.255.255.1 wyd "$WY"
sprawdz "adres wskazuje inny serwer (DNS nieprzełączony): odmowa przed wysyłką" '[ $K -eq 2 ] && grep -q "inny serwer" "$R/log.txt" && [ ! -e "$W" ] && [ "$(stan)" = "$S0" ]'
wdroz strona "$WY" "$(suma "$WY")" "$(odcisk)" cokolwiek
sprawdz "nieznany parametr publikacji: odmowa" '[ $K -eq 2 ] && [ ! -e "$W" ] && [ "$(stan)" = "$S0" ]'
Z=$(kopia manifest); echo "to nie jest wiersz sumy" >> "$Z/manifest.sha256"; wyd "$Z"
sprawdz "nieprawidłowy manifest: odmowa" '[ $K -eq 2 ] && [ "$(stan)" = "$S0" ]'
Z=$(kopia brak); mv "$Z/public_html/cennik.html" "$R/zle/odlozony-cennik"; wyd "$Z"
sprawdz "brakujący plik: odmowa" '[ $K -eq 2 ] && [ "$(stan)" = "$S0" ]'
Z=$(kopia nadmiar); echo obcy > "$Z/public_html/obcy.php"; wyd "$Z"
sprawdz "nadmiarowy plik: odmowa" '[ $K -eq 2 ] && [ "$(stan)" = "$S0" ]'
Z=$(kopia nadmiar2); echo obcy > "$Z/public_html/obcy.php"; sed -n '1p' "$Z/manifest.sha256" >> "$Z/manifest.sha256"; wyd "$Z"
sprawdz "nadmiarowy plik przy zgodnej liczbie wierszy (powtórzony wiersz): odmowa" '[ $K -eq 2 ] && [ "$(stan)" = "$S0" ]'
Z=$(kopia zmiana); echo x >> "$Z/public_html/cennik.html"; wyd "$Z"
sprawdz "zmieniony plik: odmowa" '[ $K -eq 2 ] && [ "$(stan)" = "$S0" ]'

wdroz strona "$WY" "$(suma "$WY")"
sprawdz "bez odcisku bieżącego public_html (rozpoznanie): odmowa" '[ $K -eq 2 ] && grep -q odcisk "$R/log.txt" && [ ! -e "$W" ] && [ "$(stan)" = "$S0" ]'

echo "== ścieżki i dostęp"
H0=$H; H="$R/home-bez-domeny"; mkdir -p "$H"; wyd "$WY"; H=$H0
sprawdz "brak katalogu domeny: odmowa z jasnym powodem, nic nie utworzono na WWW" '[ $K -ne 0 ] && grep -q "brak katalogu domeny" "$R/log.txt" && [ ! -e "$R/home-bez-domeny/domains" ]'
H="$R/home-bez-dostepu"; mkdir -p "$H/domains/kasiadent.pl/public_html"; echo hosting > "$H/domains/kasiadent.pl/public_html/index.html"; echo plik > "$H/wydania"; wyd "$WY"; H=$H0
sprawdz "brak dostępu do katalogu wydań: błąd, strona bez zmian" '[ $K -ne 0 ] && [ "$(cat "$R/home-bez-dostepu/domains/kasiadent.pl/public_html/index.html")" = hosting ]'

echo "== wdrożenie, awarie, przerwania"
: > "$R/awaria"; wyd "$WY"
sprawdz "pierwsze wdrożenie z awarią kontroli: strony zastępczej nie przywracamy → kod 4, alarm, powód i kod HTTP" '[ $K -eq 4 ] && grep -q ALARM "$R/log.txt" && grep -q "strona zastępcza" "$R/log.txt" && grep -q "kod 500" "$R/log.txt"'
sprawdz "po nieudanej kontroli zostaje całe nowe wydanie, kopia strony zastępczej zachowana" '(cd "$LIVE" && tr -d "\r" < "$WY/manifest.sha256" | sha256sum -c --quiet -) && grep -qx "strona hostingu" "$W"/prod-poprzednie-*/index.html'
mv "$R/awaria" "$R/awaria.1"
Z0=$(cd "$W" && ls -d prod-poprzednie-* | grep -v '\.sha256$' | head -1); S6=$(stan); sleep 1; wdroz wycofaj "$Z0"
sprawdz "ręczne wycofanie do strony zastępczej: odmowa, strona bez zmian" '[ $K -ne 0 ] && grep -q "strona zastępcza" "$R/log.txt" && [ "$(stan)" = "$S6" ]'
echo 3 > "$R/opoznienie"; sleep 1; wyd "$WY"
sprawdz "serwer przez chwilę stosuje stare reguły: kontrola ponawia i publikacja się udaje" '[ $K -eq 0 ] && grep -q "kod 404" "$R/log.txt" && ! grep -q AWARIA "$R/log.txt"'
echo 3 > "$R/opoznienie"; sleep 1; KD_PROD_ADRES=http://www.kasiadent.pl:18411 wdroz strona "$WY" "$(suma "$WY")" "$(odcisk)" przed-dns
sprawdz "to samo w trybie „przed-dns”" '[ $K -eq 0 ] && grep -q "kod 404" "$R/log.txt" && ! grep -q AWARIA "$R/log.txt"'
sleep 1; wyd "$WY"
sprawdz "poprawne wdrożenie zatwierdzonego wydania" '[ $K -eq 0 ] && grep -q o-mnie-zdjecia "$LIVE/o-mnie.html" && (cd "$LIVE" && tr -d "\r" < "$WY/manifest.sha256" | sha256sum -c --quiet -)'
sprawdz ".well-known zachowany w nowej wersji" '[ -f "$LIVE/.well-known/atrapa" ]'
S1STAN=$(stan)
wdroz porownaj "$WY"
sprawdz "porównanie stanu produkcji z wydaniem: zgodny" '[ $K -eq 0 ] && [ "$(stan)" = "$S1STAN" ]'
sleep 1; (tar() { case "${1:-}" in -xzf) return 2 ;; *) command tar "$@" ;; esac; }; export -f tar; KD_PROD_LOKALNIE="$H" bash wdroz-prod.sh strona "$WY" "$(suma "$WY")" "$(odcisk)") > "$R/log.txt" 2>&1; K=$?
sprawdz "przerwane przesyłanie: błąd, strona bez zmian" '[ $K -ne 0 ] && [ "$(stan)" = "$S1STAN" ]'
sleep 1; (mv() { case "${1:-}" in */prod-nowe-*) return 1 ;; *) command mv "$@" ;; esac; }; export -f mv; KD_PROD_LOKALNIE="$H" bash wdroz-prod.sh strona "$WY" "$(suma "$WY")" "$(odcisk)") > "$R/log.txt" 2>&1; K=$?
sprawdz "nieudana zamiana katalogów: przywrócona poprzednia wersja" '[ $K -ne 0 ] && [ "$(stan)" = "$S1STAN" ]'
sleep 1; (mv() { case "${1:-}" in */prod-nowe-*) kill -TERM $$; sleep 2; return 1 ;; *) command mv "$@" ;; esac; }; export -f mv; KD_PROD_LOKALNIE="$H" bash wdroz-prod.sh strona "$WY" "$(suma "$WY")" "$(odcisk)") > "$R/log.txt" 2>&1; K=$?
sprawdz "przerwanie sygnałem w trakcie zamiany: przywrócona poprzednia wersja" '[ $K -ne 0 ] && [ "$(stan)" = "$S1STAN" ]'
sleep 1; (mv() { case "${1:-}" in */prod-nowe-*) kill -KILL $$; sleep 2 ;; *) command mv "$@" ;; esac; }; export -f mv; KD_PROD_LOKALNIE="$H" bash wdroz-prod.sh strona "$WY" "$(suma "$WY")" "$(odcisk)") > "$R/log.txt" 2>&1; K=$?
sprawdz "twarde przerwanie (kill -9) w trakcie zamiany: strona zniknęła, kopia istnieje" '[ $K -ne 0 ] && [ ! -e "$LIVE" ] && ls -d "$W"/prod-poprzednie-* >/dev/null'
kopia_na_serwerze() { (cd "$W" && ls -d prod-"$1"-* | grep -v '\.sha256$' | tail -1); }
P=$(kopia_na_serwerze poprzednie)
sleep 1; wyd "$WY"
sprawdz "ponowne wdrożenie po twardym przerwaniu: odmowa ze wskazaniem wycofania" '[ $K -ne 0 ] && grep -q "wycofaj" "$R/log.txt" && [ ! -e "$LIVE" ]'
sleep 1; wdroz wycofaj "$P"
sprawdz "po przerwaniu: wycofanie przywraca stronę z .well-known" '[ $K -eq 0 ] && [ "$(stan)" = "$S1STAN" ] && [ -f "$LIVE/.well-known/atrapa" ]'
sleep 1; wyd "$WY"
sprawdz "po przywróceniu można wdrożyć ponownie" '[ $K -eq 0 ] && [ "$(stan)" = "$S1STAN" ]'
: > "$R/awaria"; sleep 1; wyd "$WY"
sprawdz "awaria kontroli po podmianie → przywrócona poprzednia zgodna wersja" '[ $K -eq 1 ] && grep -q "wycofanie do" "$R/log.txt" && [ "$(stan)" = "$S1STAN" ]'
mv "$R/awaria" "$R/awaria.2"

O=$(odcisk); echo "zmiana na serwerze" > "$LIVE/dopisany-recznie.txt"; S3=$(stan); sleep 1; wdroz strona "$WY" "$(suma "$WY")" "$O"
sprawdz "public_html zmieniony po rozpoznaniu: odmowa na serwerze, nic nie podmieniono" '[ $K -eq 9 ] && grep -q "od rozpoznania" "$R/log.txt" && [ "$(stan)" = "$S3" ]'
mv "$LIVE/dopisany-recznie.txt" "$R/zle/dopisany-recznie.txt"

echo "== kontrola bezpieczeństwa na serwerze"
Z=$(kopia hsts); printf 'Header always set Strict-Transport-Security "max-age=1"\n' >> "$Z/public_html/.htaccess"; manifest "$Z"; sleep 1; wyd "$Z"
sprawdz "HSTS w .htaccess: blokada na serwerze" '[ $K -ne 0 ] && grep -q "HSTS" "$R/log.txt" && [ "$(stan)" = "$S1STAN" ]'
Z=$(kopia haslo); printf 'AuthType Basic\n' >> "$Z/public_html/.htaccess"; manifest "$Z"; sleep 1; wyd "$Z"
sprawdz "wariant środowiska testowego (AuthType): blokada na serwerze" '[ $K -ne 0 ] && [ "$(stan)" = "$S1STAN" ]'

echo "== wycofanie"
Z=$(kopia druga); echo "<!-- druga -->" >> "$Z/public_html/cennik.html"; manifest "$Z"; sleep 1; wyd "$Z"
sprawdz "wdrożenie kolejnego wydania" '[ $K -eq 0 ] && grep -q "<!-- druga -->" "$LIVE/cennik.html"'
S2STAN=$(stan); P=$(sed -n 's/.*poprzednia: //p' "$R/log.txt")
sleep 1; wdroz wycofaj "$P"
sprawdz "wycofanie do poprzedniego wydania: pliki identyczne jak przed wdrożeniem" '[ $K -eq 0 ] && [ "$(stan)" = "$S1STAN" ]'
sleep 1; KD_PROD_ADRES=http://www.kasiadent.pl:18411 wdroz strona "$Z" "$(suma "$Z")" "$(odcisk)" przed-dns
sprawdz "publikacja „przed-dns”: kontrola pod adresem serwera, choć nazwa wskazuje jeszcze gdzie indziej" '[ $K -eq 0 ] && [ "$(stan)" = "$S2STAN" ]'
P3=$(sed -n 's/.*poprzednia: //p' "$R/log.txt"); sleep 1; wdroz wycofaj "$P3"
sprawdz "wycofanie po publikacji „przed-dns”" '[ $K -eq 0 ] && [ "$(stan)" = "$S1STAN" ]'
P2=$(kopia_na_serwerze wycofane)
echo naruszenie >> "$W/$P2/index.html"; sleep 1; wdroz wycofaj "$P2"
sprawdz "naruszona kopia zapasowa: wycofanie odmawia, strona bez zmian" '[ $K -ne 0 ] && grep -q "sumy" "$R/log.txt" && [ "$(stan)" = "$S1STAN" ]'
sleep 1; wyd "$Z"; P=$(sed -n 's/.*poprzednia: //p' "$R/log.txt")
sleep 1; (mv() { case "${2:-}" in */public_html) return 1 ;; *) command mv "$@" ;; esac; }; export -f mv; KD_PROD_LOKALNIE="$H" bash wdroz-prod.sh wycofaj "$P") > "$R/log.txt" 2>&1; K=$?
sprawdz "błąd podczas przywracania (nie da się odtworzyć katalogu): alarm z nazwą kopii" '[ $K -ne 0 ] && grep -q "ALARM" "$R/log.txt" && grep -q "prod-wycofane-" "$R/log.txt"'
sleep 1; wdroz wycofaj "$P"
sprawdz "ponowienie wycofania po błędzie przywraca stronę" '[ $K -eq 0 ] && [ "$(stan)" = "$S1STAN" ]'
echo zmiana >> "$LIVE/cennik.html"; echo obcy > "$LIVE/obcy.txt"; mv "$LIVE/404.html" "$R/zle/odlozone-404"; wdroz porownaj "$WY"
sprawdz "porównanie wykrywa plik zmieniony, nadmiarowy i brakujący" '[ $K -ne 0 ] && grep -q cennik.html "$R/log.txt" && grep -q obcy.txt "$R/log.txt" && grep -q 404.html "$R/log.txt"'

echo "== strażnik stron O mnie (D-351) na serwerze"
S1STAN=$(stan)
N=prod-nowe-20000101-000000-1
cp -r "$PE/public_html" "$W/$N"; tr -d '\r' < "$PE/manifest.sha256" | sed -E 's/^([0-9a-f]{64}) \*/\1  /' > "$W/$N.sha256"
cat ../pre/komplet.sh prod-serwer.sh | tr -d '\r' | HOME="$H" bash -s -- zamien $N > "$R/log.txt" 2>&1; K=$?
sprawdz "ręczne włączenie niepełnego wydania zablokowane" '[ $K -eq 9 ] && grep -q BLOKADA "$R/log.txt" && [ "$(stan)" = "$S1STAN" ]'
N2=prod-nowe-20000101-000000-2
cp -r "$WY/public_html" "$W/$N2"; mv "$W/$N2/en" "$R/en-odlozone-prod"
(cd "$W/$N2" && find . -type f | sed 's#^\./##' | LC_ALL=C sort | while read -r f; do sha256sum "$f"; done | sed -E 's/^([0-9a-f]{64}) \*/\1  /') > "$W/$N2.sha256"
cat ../pre/komplet.sh prod-serwer.sh | tr -d '\r' | HOME="$H" bash -s -- zamien $N2 > "$R/log.txt" 2>&1; K=$?
sprawdz "wydanie bez całego katalogu en zablokowane na serwerze" '[ $K -eq 9 ] && grep -q "brak en/about.html" "$R/log.txt" && [ "$(stan)" = "$S1STAN" ]'
sleep 1; wdroz wycofaj "$N"
sprawdz "wycofanie do wcześniejszej wersji ze stronami tymczasowymi dozwolone, z ostrzeżeniem" '[ $K -eq 0 ] && grep -q UWAGA "$R/log.txt" && grep -q blad-404 "$LIVE/o-mnie.html"'
sleep 1; wyd "$WY"
sprawdz "po wycofaniu pełne wydanie publikuje się ponownie" '[ $K -eq 0 ] && (cd "$LIVE" && tr -d "\r" < "$WY/manifest.sha256" | sha256sum -c --quiet -)'
echo "== sesja publikacji właściciela"
mkdir -p "$R/sesja/prod" "$R/sesja/pre" "$R/sesja-dzienniki"
cp wdroz-prod.sh prod-serwer.sh sesja-publikacja.sh autoryzacja.txt "$R/sesja/prod/"; cp ../pre/komplet.sh "$R/sesja/pre/"
cp "$R/sesja/prod/autoryzacja.txt" "$R/sesja-autoryzacja-przed"
sesja() { KD_PROD_LOKALNIE="$H" KD_PROD_REJESTR="$1" KD_DZIENNIK_SESJI="$R/sesja-dzienniki" bash "$R/sesja/prod/sesja-publikacja.sh" "$WY" "$(suma "$WY")" > "$R/log.txt" 2>&1 < /dev/null; K=$?; }
printf '%s\n' "### D-998 – Hostido produkcja: publikacja" "- **Status:** Propozycja" > "$R/rejestr-bez-zgody.md"
printf '%s\n' "### D-998 – Hostido produkcja: publikacja" "- manifest $(suma "$WY")" "- **Status:** Zatwierdzona" > "$R/rejestr-ze-zgoda.md"
printf '%s\n' "### D-998 – Hostido produkcja: publikacja" "- manifest $(printf '0%.0s' {1..64})" "- **Status:** Zatwierdzona" > "$R/rejestr-inna-suma.md"
S4=$(stan); sleep 1; sesja "$R/rejestr-bez-zgody.md"
sprawdz "sesja publikacji bez zatwierdzonej decyzji: odmowa" '[ $K -eq 3 ] && [ "$(stan)" = "$S4" ]'
sleep 1; sesja "$R/rejestr-inna-suma.md"
sprawdz "sesja publikacji: zgoda na inną sumę – odmowa" '[ $K -eq 3 ] && [ "$(stan)" = "$S4" ]'
KD_PROD_LOKALNIE="$H" KD_PROD_REJESTR="$R/rejestr-inna-suma.md" bash "$R/sesja/prod/wdroz-prod.sh" strona "$WY" "$(suma "$WY")" "$(printf '0%.0s' {1..64})" > "$R/log.txt" 2>&1 < /dev/null; K=$?
sprawdz "wdroz-prod bez sesji: zgoda na inną sumę – odmowa" '[ $K -eq 3 ] && [ "$(stan)" = "$S4" ]'
sleep 1; sesja "$R/rejestr-ze-zgoda.md"
sprawdz "sesja publikacji: odcisk z serwera, publikacja, porównanie, autoryzacja usunięta" '[ $K -eq 0 ] && grep -q OPUBLIKOWANO "$R/log.txt" && grep -q ZGODNE "$R/log.txt" && cmp -s "$R/sesja/prod/autoryzacja.txt" "$R/sesja-autoryzacja-przed"'
sleep 1; sesja "$R/rejestr-ze-zgoda.md"   # druga publikacja: poprzednią wersją jest pełne wydanie
P=$(sed -n 's/.*poprzednia: \(prod-poprzednie-[0-9-]*\).*/\1/p' "$R/log.txt" | head -1); S5=$(stan); sleep 1
KD_PROD_LOKALNIE="$H" KD_PROD_REJESTR="$R/rejestr-ze-zgoda.md" KD_DZIENNIK_SESJI="$R/sesja-dzienniki" bash "$R/sesja/prod/sesja-publikacja.sh" wycofaj "$P" > "$R/log.txt" 2>&1 < /dev/null; K=$?
sprawdz "sesja publikacji: wycofanie przywraca poprzednie wydanie i usuwa autoryzację" '[ $K -eq 0 ] && [ -n "$P" ] && [ "$(stan)" = "$S5" ] && cmp -s "$R/sesja/prod/autoryzacja.txt" "$R/sesja-autoryzacja-przed"'
echo; echo "Zaliczone: $OK, niezaliczone: $BL"; [ "$BL" -eq 0 ]
