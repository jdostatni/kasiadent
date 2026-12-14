#!/usr/bin/env bash
# Próba lokalna wdrożenia /pre/ bez SSH: prawdziwe polecenia wdroz-pre.sh i pre-serwer.sh w atrapie katalogu domowego,
# z atrapą crontab i lokalnym serwerem HTTP (401 / 200), z wstrzykiwanymi awariami.
#   bash test-wdroz-pre.sh <wydanie-w-obowiązującym-trybie>/public_html <NOWY-katalog-roboczy>
# Wymaga: PHP CLI (KD_PHP_CLI), Python (KD_PYTHON). Nic poza katalogiem roboczym nie jest zmieniane.
set -uo pipefail
cd "$(dirname "$0")"
WE=$1
R=$2
[ ! -e "$R" ] || { echo "katalog roboczy już istnieje"; exit 2; }
PY=${KD_PYTHON:?ścieżka Pythona}
export KD_PHP_CLI=${KD_PHP_CLI:?ścieżka PHP CLI}
mkdir -p "$R/bin" "$R/home/domains/host126812.xce.pl/public_html/test/assets"
R=$(cd "$R" && pwd -P)
H="$R/home"
DOM="$H/domains/host126812.xce.pl/public_html"
export KD_PRE_LOKALNIE="$H"
OK=0; BL=0
sprawdz() { if eval "$2"; then OK=$((OK + 1)); echo "  ok   $1"; else BL=$((BL + 1)); echo "  BŁĄD $1"; fi; }
odcisk() { (cd "$DOM/test" && find . -printf '%p|%y|%s|%T@|%m\n' | LC_ALL=C sort | sha256sum | cut -c1-16); }
liczba_w() { find "$H/wydania" -mindepth 1 -maxdepth 1 | wc -l; }

# atrapa: /test/, plik haseł, crontab
printf 'AuthType Basic\nRequire valid-user\n' > "$DOM/test/.htaccess"
echo "<p>test</p>" > "$DOM/test/index.html"; echo "x" > "$DOM/test/assets/a.css"
printf 'kasiadent:$apr1$atrapa$0000000000000000000000\n' > "$H/.htpasswd-kasiadent-pre"
cat > "$R/bin/crontab" <<'EOF'
#!/usr/bin/env bash
F="$HOME/../crontab.txt"
case "${1:-}" in -l) [ -f "$F" ] && cat "$F" || { echo "no crontab" >&2; exit 1; } ;; -) cat > "$F" ;; *) exit 2 ;; esac
EOF
chmod +x "$R/bin/crontab"
echo "0 3 * * * /bin/true # inny wpis właściciela" > "$R/crontab.txt"
cat > "$R/serwer.py" <<'EOF'
import http.server, sys
kod = int(sys.argv[2])
class O(http.server.BaseHTTPRequestHandler):
    def do_GET(s): s.send_response(kod); s.end_headers()
    def log_message(s, *a): pass
http.server.HTTPServer(("127.0.0.1", int(sys.argv[1])), O).serve_forever()
EOF
"$PY" "$R/serwer.py" 18401 401 & S1=$!
"$PY" "$R/serwer.py" 18402 200 & S2=$!
trap 'kill $S1 $S2 2>/dev/null' EXIT
sleep 1
export KD_PRE_ADRES=http://127.0.0.1:18401/

# warianty: poprawny, bez hasła, uszkodzony
# ścieżki serwerowe (atrapa) muszą trafić do .htaccess w postaci POSIX – bez konwersji argumentów Git Bash
wariant() { MSYS_NO_PATHCONV=1 "$PY" ../przedprodukcja.py "$(cygpath -m "$WE")" "$(cygpath -m "$1")" --htpasswd "$H/.htpasswd-kasiadent-pre" --korzen "$2" \
  || { echo "nie powstał wariant $1"; exit 2; }; }
wariant "$R/wariant" "$H/domains/host126812.xce.pl/kasiadent-pre" >/dev/null
wariant "$R/wariant-obcy-korzen" /home/inny/kasiadent-pre >/dev/null
cp -r "$R/wariant" "$R/wariant-bez-hasla"
sed -i '1,4d' "$R/wariant-bez-hasla/pre/.htaccess"
(cd "$R/wariant-bez-hasla/pre" && find . -type f | sed 's#^\./##' | LC_ALL=C sort | while read -r f; do sha256sum "$f"; done | sed -E 's/^([0-9a-f]{64}) \*/\1  /') > "$R/wariant-bez-hasla/manifest.sha256"
cp -r "$R/wariant" "$R/wariant-uszkodzony"
echo "zmiana" >> "$R/wariant-uszkodzony/pre/index.html"
T0=$(odcisk)

echo "== strona"
bash wdroz-pre.sh strona "$R/wariant" --bez-php > "$R/log-1.txt" 2>&1
sprawdz "wdrożenie bez PHP: /pre/ z hasłem, bez plików PHP" '[ $? -eq 0 ] && head -1 "$DOM/pre/.htaccess" | grep -qx "AuthType Basic" && [ -z "$(find "$DOM/pre" -name "*.php")" ]'
bash wdroz-pre.sh strona "$R/wariant" > "$R/log-2.txt" 2>&1
sprawdz "wdrożenie z PHP: poprzednia wersja przeniesiona do ~/wydania" '[ $? -eq 0 ] && [ -f "$DOM/pre/kontakt-wyslij.php" ] && ls "$H/wydania" | grep -q "^pre-poprzednie-"'
STAN=$(cd "$DOM/pre" && find . -type f | LC_ALL=C sort | xargs sha256sum | sha256sum)
N0=$(liczba_w)
KD_PRE_ADRES=http://127.0.0.1:18402/ bash wdroz-pre.sh strona "$R/wariant" --bez-php > "$R/log-3.txt" 2>&1
sprawdz "brak 401 po podmianie → automatyczne wycofanie do poprzedniej wersji" '[ $? -ne 0 ] && grep -q AWARIA "$R/log-3.txt" && [ "$(cd "$DOM/pre" && find . -type f | LC_ALL=C sort | xargs sha256sum | sha256sum)" = "$STAN" ]'
sprawdz "odrzucona wersja zachowana w ~/wydania (nic nie usunięto)" '[ $(liczba_w) -gt $N0 ] && ls "$H/wydania" | grep -q "^pre-wycofane-"'
bash wdroz-pre.sh strona "$R/wariant-uszkodzony" > "$R/log-4.txt" 2>&1
sprawdz "wariant niezgodny z manifestem odrzucony przed wysyłką" '[ $? -ne 0 ] && grep -q "niezgodny z manifestem" "$R/log-4.txt"'
bash wdroz-pre.sh strona "$R/wariant-bez-hasla" > "$R/log-5.txt" 2>&1
sprawdz "wariant bez hasła odrzucony na serwerze; /pre/ bez zmian" '[ $? -ne 0 ] && grep -q "uwierzytelniania" "$R/log-5.txt" && [ "$(cd "$DOM/pre" && find . -type f | LC_ALL=C sort | xargs sha256sum | sha256sum)" = "$STAN" ]'
bash wdroz-pre.sh strona "$R/wariant-obcy-korzen" > "$R/log-6.txt" 2>&1
sprawdz "KD_KORZEN wskazujący inny katalog odrzucony" '[ $? -ne 0 ] && grep -q "KD_KORZEN" "$R/log-6.txt"'
mv "$H/.htpasswd-kasiadent-pre" "$R/htpasswd.odlozony"
bash wdroz-pre.sh strona "$R/wariant" > "$R/log-7.txt" 2>&1
sprawdz "brak pliku haseł blokuje wdrożenie" '[ $? -ne 0 ] && grep -q "brak pliku haseł" "$R/log-7.txt"'
mv "$R/htpasswd.odlozony" "$H/.htpasswd-kasiadent-pre"
bash wdroz-pre.sh wycofaj "../test" > "$R/log-8.txt" 2>&1
sprawdz "wycofanie: niedozwolona nazwa odrzucona" '[ $? -ne 0 ]'
P=$(ls "$H/wydania" | grep "^pre-poprzednie-" | head -1)
bash wdroz-pre.sh wycofaj "$P" > "$R/log-9.txt" 2>&1
sprawdz "wycofanie do wersji z ~/wydania (bez PHP) z kontrolą 401" '[ $? -eq 0 ] && [ -z "$(find "$DOM/pre" -name "*.php")" ]'
bash wdroz-pre.sh strona "$R/wariant" > "$R/log-10.txt" 2>&1

echo "== blokada trybu „Wykluczenie nazwiska” (D-303)"
stan() { (cd "$DOM/pre" && find . -type f | LC_ALL=C sort | xargs sha256sum | sha256sum); }
# pełna strona O mnie (atrapa) w wariancie z poprawnym manifestem – jak świadomie zbudowany pełny wariant
cp -r "$R/wariant" "$R/wariant-pelny"
printf '<link rel="canonical" href="https://www.kasiadent.pl/o-mnie">\n' > "$R/wariant-pelny/pre/o-mnie.html"
(cd "$R/wariant-pelny/pre" && find . -type f | sed 's#^\./##' | LC_ALL=C sort | while read -r f; do sha256sum "$f"; done | sed -E 's/^([0-9a-f]{64}) \*/\1  /') > "$R/wariant-pelny/manifest.sha256"
STAN=$(stan); N0=$(liczba_w)
bash wdroz-pre.sh strona "$R/wariant-pelny" > "$R/log-12.txt" 2>&1
sprawdz "pełna strona O mnie zablokowana przed wysyłką; nic nie trafia na serwer" '[ $? -ne 0 ] && grep -q "BLOKADA" "$R/log-12.txt" && [ $(liczba_w) = $N0 ] && [ "$(stan)" = "$STAN" ]'
cp -r "$R/wariant-pelny/pre" "$H/wydania/pre-nowe-20000102-000000"
for pol in "strona-zamien pre-nowe-20000102-000000" "strona-zamien pre-nowe-20000102-000000 wykluczenie" "strona-zamien pre-nowe-20000102-000000 inny" "strona-zamien pre-nowe-20000102-000000 pelny" "strona-przywroc pre-nowe-20000102-000000 pelny" "strona-przywroc pre-nowe-20000102-000000"; do
  cat tryb.sh pre-serwer.sh | HOME="$H" bash -s -- $pol > "$R/log-13.txt" 2>&1
  sprawdz "serwer blokuje z pominięciem kontroli lokalnej: ${pol#* } (${pol%% *})" '[ $? -eq 9 ] && grep -q "BLOKADA" "$R/log-13.txt" && [ "$(stan)" = "$STAN" ]'
done
HOME="$H" bash -s -- strona-zamien pre-nowe-20000102-000000 < pre-serwer.sh > "$R/log-14.txt" 2>&1
sprawdz "sam pre-serwer.sh bez tryb.sh: brak podmiany" '[ $? -ne 0 ] && [ "$(stan)" = "$STAN" ]'
bash wdroz-pre.sh wycofaj pre-nowe-20000102-000000 > "$R/log-15.txt" 2>&1
sprawdz "wycofanie do wersji z pełną stroną O mnie zablokowane" '[ $? -ne 0 ] && grep -q "BLOKADA" "$R/log-15.txt" && [ "$(stan)" = "$STAN" ]'
printf 'pelny D-999\000\377 uszkodzony\n' > "$R/tryb-uszkodzony.txt"
for f in tryb-brak-pliku.txt tryb-uszkodzony.txt; do
  KD_PRE_TRYB="$R/$f" bash wdroz-pre.sh strona "$R/wariant-pelny" > "$R/log-16a.txt" 2>&1
  sprawdz "plik trybu: $f → blokada" '[ $? -ne 0 ] && grep -q "BLOKADA" "$R/log-16a.txt" && [ "$(stan)" = "$STAN" ]'
done
echo "pelny D-999" > "$R/tryb-bez-decyzji.txt"
KD_PRE_TRYB="$R/tryb-bez-decyzji.txt" bash wdroz-pre.sh strona "$R/wariant-pelny" > "$R/log-16.txt" 2>&1
sprawdz "„pelny” bez wpisu w rejestrze decyzji nie zdejmuje blokady" '[ $? -ne 0 ] && grep -q "BLOKADA" "$R/log-16.txt" && [ "$(stan)" = "$STAN" ]'
printf '%s\n' "### D-999 – Zakończenie trybu „Wykluczenie nazwiska”" "- **Status:** Zatwierdzona" > "$R/rejestr.md"
KD_PRE_TRYB="$R/tryb-bez-decyzji.txt" KD_PRE_REJESTR="$R/rejestr.md" bash wdroz-pre.sh strona "$R/wariant-pelny" > "$R/log-17.txt" 2>&1
sprawdz "„pelny” z wpisem w rejestrze: pełna strona przyjęta (powrót działa)" '[ $? -eq 0 ] && grep -q canonical "$DOM/pre/o-mnie.html"'
# na serwerze jest teraz pełna wersja: nowe wydanie w trybie wykluczenia z awarią hasła nie może do niej wrócić
KD_PRE_ADRES=http://127.0.0.1:18402/ bash wdroz-pre.sh strona "$R/wariant" > "$R/log-18.txt" 2>&1
sprawdz "awaria hasła, a poprzednia wersja pełna → /pre/ wyłączone zamiast przywrócenia" '[ $? -ne 0 ] && grep -q BLOKADA "$R/log-18.txt" && [ ! -e "$DOM/pre" ]'
bash wdroz-pre.sh strona "$R/wariant" > "$R/log-19.txt" 2>&1
sprawdz "ponowne wdrożenie po wyłączeniu" '[ $? -eq 0 ] && grep -q "blad-404" "$DOM/pre/o-mnie.html"'
STAN=$(stan)
KD_PRE_PRZERWA=0 KD_PRE_ADRES=http://127.0.0.1:18409/ bash wdroz-pre.sh strona "$R/wariant" > "$R/log-19a.txt" 2>&1
sprawdz "brak odpowiedzi serwera (po trzech próbach) → wycofanie do zgodnej wersji" '[ $? -ne 0 ] && grep -q "HTTP 000" "$R/log-19a.txt" && [ "$(stan)" = "$STAN" ]'
bash wdroz-pre.sh wylacz > "$R/log-19b.txt" 2>&1
sprawdz "awaryjne wyłączenie: /pre/ przeniesione do ~/wydania" '[ $? -eq 0 ] && [ ! -e "$DOM/pre" ] && ls "$H/wydania" | grep -q "^pre-wycofane-"'
bash wdroz-pre.sh strona "$R/wariant" > "$R/log-19c.txt" 2>&1
sprawdz "po wyłączeniu ponowne wdrożenie przywraca /pre/" '[ $? -eq 0 ] && grep -q "blad-404" "$DOM/pre/o-mnie.html"'

# dowiązanie symboliczne zamiast /pre/ (tylko gdy system pozwala utworzyć prawdziwe dowiązanie)
mv "$DOM/pre" "$H/wydania/pre-odlozone-20000101-000000"
MSYS=winsymlinks:nativestrict ln -s "$DOM/test" "$DOM/pre" 2>/dev/null
if [ -L "$DOM/pre" ]; then
  bash wdroz-pre.sh strona "$R/wariant" > "$R/log-11.txt" 2>&1
  sprawdz "/pre/ jako dowiązanie symboliczne → stop" '[ $? -ne 0 ] && grep -q "dowiązanie symboliczne" "$R/log-11.txt"'
  mv "$DOM/pre" "$H/wydania/dowiazanie-testowe"
else
  echo "  pomin dowiązanie symboliczne (system nie tworzy prawdziwych dowiązań)"; [ ! -e "$DOM/pre" ] || mv "$DOM/pre" "$H/wydania/kopia-zamiast-dowiazania"
fi
mv "$H/wydania/pre-odlozone-20000101-000000" "$DOM/pre"

echo "== aplikacja i konfiguracja"
bash wdroz-pre.sh aplikacja > "$R/log-20.txt" 2>&1
sprawdz "aplikacja wgrana poza katalogiem WWW" '[ $? -eq 0 ] && [ -f "$H/domains/host126812.xce.pl/kasiadent-pre/src/TransportZablokowany.php" ] && [ -d "$H/domains/host126812.xce.pl/kasiadent-pre/dane/dziennik" ]'
bash wdroz-pre.sh aplikacja > "$R/log-21.txt" 2>&1
sprawdz "ponowne wgranie: poprzednia aplikacja w ~/wydania" '[ $? -eq 0 ] && [ -d "$(ls -d "$H"/wydania/aplikacja-poprzednia-* | tail -1)/src" ]'
bash wdroz-pre.sh konfiguracja > "$R/log-22.txt" 2>&1
sprawdz "konfiguracja: test, wysyłka zablokowana, klucz niewypisany" '[ $? -eq 0 ] && grep -q "wysylka_zablokowana=true" "$R/log-22.txt" && ! grep -q "__KLUCZ__" "$H/domains/host126812.xce.pl/kasiadent-pre/config/konfiguracja.php" && ! grep -qE "[A-Za-z0-9+/]{60,}" "$R/log-22.txt"'
bash wdroz-pre.sh konfiguracja > "$R/log-23.txt" 2>&1
sprawdz "konfiguracja nie jest nadpisywana" '[ $? -ne 0 ] && grep -q "bez nadpisywania" "$R/log-23.txt"'

echo "== cron"
bash wdroz-pre.sh cron-wlacz > "$R/log-30.txt" 2>&1
sprawdz "cron włączony, inne wpisy zachowane" '[ $? -eq 0 ] && grep -q "# kasiadent-pre$" "$R/crontab.txt" && grep -q "inny wpis" "$R/crontab.txt"'
bash wdroz-pre.sh cron-wlacz > "$R/log-31.txt" 2>&1
sprawdz "ponowne włączenie nie dubluje wpisu" '[ $(grep -c "# kasiadent-pre$" "$R/crontab.txt") = 1 ]'
HOME="$H" bash "$H/domains/host126812.xce.pl/kasiadent-pre/cron-pre.sh"; KOD1=$?
LINIE=$(wc -l < "$H/domains/host126812.xce.pl/kasiadent-pre/dane/cron-bledy.log" 2>/dev/null || echo 0)
HOME="$H" bash "$H/domains/host126812.xce.pl/kasiadent-pre/cron-pre.sh"; KOD=$?
sprawdz "uruchamiacz crona: pierwsze uruchomienie tworzy testową bazę (kod 0), kolejne bez wpisu" '[ $KOD1 -eq 0 ] && [ $KOD -eq 0 ] && [ -f "$H/domains/host126812.xce.pl/kasiadent-pre/dane/limity.sqlite" ] && [ "$(wc -l < "$H/domains/host126812.xce.pl/kasiadent-pre/dane/cron-bledy.log")" = "$LINIE" ]'
mv "$H/domains/host126812.xce.pl/kasiadent-pre/config/konfiguracja.php" "$R/konfiguracja.odlozona"
HOME="$H" bash "$H/domains/host126812.xce.pl/kasiadent-pre/cron-pre.sh"; KOD=$?
sprawdz "awaria crona zapisana z czasem i kodem, bez danych osobowych" '[ $KOD -ne 0 ] && grep -qE "^[0-9T:-]+Z kod=[1-9]" "$H/domains/host126812.xce.pl/kasiadent-pre/dane/cron-bledy.log" && ! grep -qE "@|example" "$H/domains/host126812.xce.pl/kasiadent-pre/dane/cron-bledy.log"'
mv "$R/konfiguracja.odlozona" "$H/domains/host126812.xce.pl/kasiadent-pre/config/konfiguracja.php"
bash wdroz-pre.sh cron-przelacz true > "$R/log-32.txt" 2>&1
sprawdz "cron_wymagany=true, kopia konfiguracji w ~/wydania" '[ $? -eq 0 ] && grep -q "cron_wymagany=true" "$R/log-32.txt" && ls "$H/wydania" | grep -q "^konfiguracja-pre-"'
bash wdroz-pre.sh diagnoza > "$R/log-33.txt" 2>&1
sprawdz "diagnoza: wpis crona, ostatni błąd, konfiguracja; bez adresów e-mail i kluczy" '[ $? -eq 0 ] && grep -q "wpisów kasiadent-pre: 1" "$R/log-33.txt" && grep -q "kod=" "$R/log-33.txt" && ! grep -qE "@|example\.invalid|[A-Za-z0-9+/]{60,}" "$R/log-33.txt"'
bash wdroz-pre.sh status > "$R/log-34.txt" 2>&1
sprawdz "status czyszczenia (kod 0)" '[ $? -eq 0 ] && grep -q "kod=0" "$R/log-34.txt"'
bash wdroz-pre.sh cron-wylacz > "$R/log-35.txt" 2>&1
sprawdz "cron wyłączony, wpis właściciela zachowany" '[ $? -eq 0 ] && ! grep -q "kasiadent-pre" "$R/crontab.txt" && grep -q "inny wpis" "$R/crontab.txt"'

echo "== diagnostyka PHP"
bash wdroz-pre.sh diagnostyka-wlacz > "$R/log-40.txt" 2>&1
sprawdz "kd-diagnostyka.php włączony w /pre/" '[ $? -eq 0 ] && [ -f "$DOM/pre/kd-diagnostyka.php" ]'
bash wdroz-pre.sh diagnostyka-wylacz > "$R/log-41.txt" 2>&1
sprawdz "kd-diagnostyka.php przeniesiony do ~/wydania" '[ $? -eq 0 ] && [ ! -e "$DOM/pre/kd-diagnostyka.php" ] && ls "$H/wydania" | grep -q "^kd-diagnostyka-"'

echo "== ochrona /test/"
sprawdz "katalog /test/ bez zmian po wszystkich operacjach" '[ "$(odcisk)" = "$T0" ]'
echo
echo "Zaliczone: $OK, niezaliczone: $BL"
[ "$BL" -eq 0 ]
