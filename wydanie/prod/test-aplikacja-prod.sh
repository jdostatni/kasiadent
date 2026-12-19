#!/usr/bin/env bash
# Próba lokalna: blokada połączenia oraz polecenia aplikacji, konfiguracji i crona (atrapa serwera, dane fikcyjne).
#   KD_PHP=/c/…/php.exe bash test-aplikacja-prod.sh <wydanie-w-trybie> <NOWY-katalog-roboczy>
# Skrypty są kopiowane do katalogu roboczego (tam też własny rejestr zgód), więc repozytorium nie jest zmieniane.
# Nie ma połączenia z żadnym serwerem: zamiast ssh działa atrapa, crontab to plik, wiadomości nie są wysyłane.
set -uo pipefail
cd "$(dirname "$0")"
WY=$(cd "$1" && pwd); R=$2
[ ! -e "$R" ] || { echo "katalog roboczy już istnieje"; exit 2; }
PHP=${KD_PHP:?ścieżka PHP (posix)}
mkdir -p "$R/bin" "$R/home/domains/kasiadent.pl/public_html" "$R/repo/wydanie/prod" "$R/repo/wydanie/pre" "$R/repo/docs" "$R/repo/backend"
R=$(cd "$R" && pwd -P); H="$R/home"; D="$H/domains/kasiadent.pl"; PR="$R/repo/wydanie/prod"; W="$H/wydania"
cp wdroz-prod.sh sesja-wiadomosci.sh sesja-proba-poczty.sh prod-serwer.sh autoryzacja.txt konfiguracja-prod.wzor.php ustaw-konfiguracje.php "$PR/"
cp ../pre/tryb.sh "$R/repo/wydanie/pre/"; cp ../tryb-wydania.txt "$R/repo/wydanie/"
cp -r ../../backend/{src,bin,vendor,composer.json,composer.lock} "$R/repo/backend/"
echo "# rejestr próbny" > "$R/repo/docs/DECISIONS.md"
echo "strona hostingu" > "$D/public_html/index.html"

cat > "$R/bin/crontab" <<'EOF'
#!/usr/bin/env bash
F="$HOME/.crontab"
case "${1:-}" in -l) [ -f "$F" ] || exit 1; cat "$F" ;; -) cat > "$F" ;; *) exit 2 ;; esac
EOF
cat > "$R/bin/ssh-atrapa" <<EOF
#!/usr/bin/env bash
echo "\$*" >> "$R/ssh.log"
while [ \$# -gt 0 ]; do case "\$1" in -o) shift 2 ;; hostido) shift; break ;; *) exit 99 ;; esac; done
HOME="$H" PATH="$R/bin:\$PATH" bash -c "\$*"
EOF
chmod +x "$R/bin/crontab" "$R/bin/ssh-atrapa"
sed -i "s#^  SSH=/c/Windows/System32/OpenSSH/ssh.exe\$#  SSH=$R/bin/ssh-atrapa#" "$PR/wdroz-prod.sh"
grep -q "SSH=$R/bin/ssh-atrapa" "$PR/wdroz-prod.sh" || { echo "nie podstawiono atrapy ssh – przerywam"; exit 2; }

OK=0; BL=0; K=0
sprawdz() { if eval "$2"; then OK=$((OK + 1)); echo "  ok   $1"; else BL=$((BL + 1)); echo "  BŁĄD $1 (kod=$K)"; sed -n '1,8p' "$R/log.txt" | sed 's/^/         /'; fi; }
prawdziwy() { env -u KD_PROD_LOKALNIE -u KD_PHP_CLI bash "$PR/wdroz-prod.sh" "$@" < /dev/null > "$R/log.txt" 2>&1; K=$?; }
wdroz() { KD_PROD_LOKALNIE="$H" KD_PHP_CLI="$PHP" bash "$PR/wdroz-prod.sh" "$@" > "$R/log.txt" 2>&1 < /dev/null; K=$?; }
HASLO='Fikcyjne "haslo" z $znakami \ i '"'"'apostrofem'"'"' zażółć'
konfiguruj() {   # $1 hasło, $2 powtórzenie, $3 host SMTP
  printf '%s\n%s\n' "$1" "$2" | KD_PROD_LOKALNIE="$H" KD_PHP_CLI="$PHP" bash "$PR/wdroz-prod.sh" \
    konfiguracja "${3:-smtp.atrapa.test}" 465 ssl formularz@kasiadent.pl formularz@kasiadent.pl > "$R/log.txt" 2>&1; K=$?
}
odcisk_katalogu() { (cd "$1" 2>/dev/null && find . -type f | LC_ALL=C sort | xargs -r sha256sum | sha256sum) || echo brak; }
S_WWW=$(odcisk_katalogu "$D/public_html")
bez_ssh() { [ ! -e "$R/ssh.log" ]; }

echo "== blokada połączenia (tryb prawdziwy, atrapa ssh)"
for p in rozpoznanie porownaj-aplikacja smtp-sprawdz sekrety dkim kopie dziennik-www http-z-serwera formularz-odrzucenia formularz-proba sonda-php status aplikacja "konfiguracja smtp.atrapa.test 465 ssl a@b.pl a@b.pl" cron-wlacz "strona $WY" "wycofaj prod-poprzednie-x"; do
  prawdziwy $p
  sprawdz "bez zgód zablokowane: ${p%% *}" '[ $K -eq 3 ] && grep -q ZABLOKOWANE "$R/log.txt" && bez_ssh'
done
echo "odczyt D-998" >> "$PR/autoryzacja.txt"
prawdziwy rozpoznanie
sprawdz "zgoda bez wpisu w rejestrze decyzji: zablokowane" '[ $K -eq 3 ] && bez_ssh'
wpis() { printf '### %s – Hostido produkcja: %s\n- **Status:** %s\n' "$1" "$2" "${3:-Zatwierdzona}"; }
rejestr() { { echo "# rejestr próbny"; wpis "$@"; } > "$R/repo/docs/DECISIONS.md"; }
rejestr D-998 serwer
prawdziwy rozpoznanie
sprawdz "wpis o innym zakresie niż w pliku zgód: zablokowane" '[ $K -eq 3 ] && bez_ssh'
for s in Uchylona "Zastąpiona przez D-999" Propozycja ""; do
  rejestr D-998 odczyt "${s:- }"; prawdziwy rozpoznanie
  sprawdz "wpis bez statusu „Zatwierdzona” (${s:-pusty}): zablokowane" '[ $K -eq 3 ] && bez_ssh'
done
rejestr D-998 odczyt; wpis D-998 odczyt >> "$R/repo/docs/DECISIONS.md"; prawdziwy rozpoznanie
sprawdz "dwa wpisy o tym samym numerze: zablokowane" '[ $K -eq 3 ] && bez_ssh'
rejestr D-998 odczyt
env -u KD_PROD_LOKALNIE KD_PHP_CLI=/usr/bin/rm bash "$PR/wdroz-prod.sh" rozpoznanie < /dev/null > "$R/log.txt" 2>&1; K=$?
sprawdz "obcy program w KD_PHP_CLI: odmowa przed połączeniem" '[ $K -eq 2 ] && bez_ssh'
PRZED=$(cd "$H" && find . | LC_ALL=C sort)
prawdziwy rozpoznanie
sprawdz "zgoda na odczyt: rozpoznanie przez ssh, z odciskiem public_html" '[ $K -eq 0 ] && grep -Eq "^stan_public_html=[0-9a-f]{64}" "$R/log.txt" && grep -q "^  kasiadent.pl (uprawnienia" "$R/log.txt" && grep -q "innych zadań=0" "$R/log.txt" && [ -s "$R/ssh.log" ]'
sprawdz "rozpoznanie niczego nie zapisuje na serwerze" '[ "$(cd "$H" && find . | LC_ALL=C sort)" = "$PRZED" ]'
sprawdz "połączenie tylko przez alias hostido w trybie BatchMode" '[ -z "$(grep -v "^-o BatchMode=yes -o ConnectTimeout=30 hostido " "$R/ssh.log" | grep "^-o")" ]'
L1=$(wc -l < "$R/ssh.log")
for p in aplikacja cron-wlacz sonda-php "strona $WY"; do
  prawdziwy $p
  sprawdz "sama zgoda na odczyt nie pozwala na: ${p%% *}" '[ $K -eq 3 ] && [ "$(wc -l < "$R/ssh.log")" = "$L1" ]'
done
wpis D-995 serwer >> "$R/repo/docs/DECISIONS.md"; echo "serwer D-995" >> "$PR/autoryzacja.txt"; prawdziwy sonda-php
sprawdz "zgoda „serwer” nie pozwala na sondę" '[ $K -eq 3 ] && [ "$(wc -l < "$R/ssh.log")" = "$L1" ]'
wpis D-994 sonda >> "$R/repo/docs/DECISIONS.md"; echo "sonda D-994" >> "$PR/autoryzacja.txt"; prawdziwy sonda-php
sprawdz "zgoda „sonda” łączy (na pustej atrapie odmowa już na serwerze)" '[ $K -eq 9 ] && [ "$(wc -l < "$R/ssh.log")" -gt "$L1" ]'
L1=$(wc -l < "$R/ssh.log")
{ wpis D-997 wiadomosci; wpis D-996 publikacja; } >> "$R/repo/docs/DECISIONS.md"
printf 'wiadomosci D-997\npublikacja D-996\n' >> "$PR/autoryzacja.txt"
prawdziwy konfiguracja smtp.atrapa.test 465 ssl formularz@kasiadent.pl formularz@kasiadent.pl
sprawdz "hasło wpisuje tylko człowiek w terminalu (bez terminala: odmowa przed połączeniem)" '[ $K -eq 3 ] && grep -q terminalu "$R/log.txt" && [ "$(wc -l < "$R/ssh.log")" = "$L1" ]'
prawdziwy strona "$WY" "$(sha256sum "$WY/manifest.sha256" | cut -c1-64)" "$(printf '%064d' 1)"
sprawdz "publikacja wymaga terminala właściciela (bez terminala: odmowa przed połączeniem)" '[ $K -eq 3 ] && grep -q terminalu "$R/log.txt" && [ "$(wc -l < "$R/ssh.log")" = "$L1" ]'

prawdziwy formularz-proba
sprawdz "próbną wiadomość wysyła tylko właściciel w terminalu" '[ $K -eq 3 ] && grep -q terminalu "$R/log.txt" && [ "$(wc -l < "$R/ssh.log")" = "$L1" ]'
prawdziwy wycofaj prod-poprzednie-20260101-000000-1
sprawdz "wycofanie wymaga terminala właściciela (bez terminala: odmowa przed połączeniem)" '[ $K -eq 3 ] && grep -q terminalu "$R/log.txt" && [ "$(wc -l < "$R/ssh.log")" = "$L1" ]'

echo "== aplikacja"
konfiguruj "$HASLO" "$HASLO"
sprawdz "konfiguracja przed aplikacją: odmowa, niczego nie utworzono" '[ $K -eq 9 ] && [ ! -e "$D/config" ]'
mkdir "$D/bin"; echo cudze > "$D/bin/plik"
wdroz aplikacja
sprawdz "cudzy katalog o nazwie elementu aplikacji: odmowa bez zmian" '[ $K -ne 0 ] && grep -q "nie założył" "$R/log.txt" && [ "$(cat "$D/bin/plik")" = cudze ] && [ ! -e "$D/src" ]'
mv "$D/bin" "$R/cudze-bin"
sleep 1; wdroz aplikacja
sprawdz "pierwsza instalacja: komplet elementów poza public_html" '[ $K -eq 0 ] && [ -f "$D/vendor/autoload.php" ] && [ -f "$D/src/Endpoint.php" ] && [ -f "$D/bin/czyszczenie.php" ] && [ -f "$D/composer.lock" ] && [ -f "$D/.kasiadent-aplikacja" ]'
sprawdz "public_html bez zmian" '[ "$(odcisk_katalogu "$D/public_html")" = "$S_WWW" ]'

sleep 1; wdroz porownaj-aplikacja
sprawdz "porownaj-aplikacja: zgodne sumy po instalacji" '[ $K -eq 0 ] && grep -q "^ZGODNE: aplikacja" "$R/log.txt" && grep -q "^uprawnienia_odbiegajace=" "$R/log.txt"'
printf '\n// obca zmiana\n' >> "$D/src/Aplikacja.php"; wdroz porownaj-aplikacja
sprawdz "porownaj-aplikacja wykrywa zmieniony plik na serwerze" '[ $K -eq 1 ] && grep -q "RÓŻNICE" "$R/log.txt"'
sleep 1; wdroz aplikacja
wdroz rozpoznanie
I1=$(grep -E '^(stan_inne_domeny|cron_inne)=' "$R/log.txt")
sprawdz "rozpoznanie: odciski innych domen i cudzych wpisów crona" '[ $K -eq 0 ] && [ "$(grep -Ec "^(stan_inne_domeny|cron_inne)=[0-9a-f]{64}" "$R/log.txt")" = 2 ]'

wdroz tls-sprawdz 127.0.0.1 smtp.atrapa.test:465
sprawdz "tls-sprawdz bez serwera: komunikat o braku połączenia" '[ $K -eq 0 ] && grep -q "smtp.atrapa.test:465  BRAK POŁĄCZENIA TLS" "$R/log.txt"'

PRZED=$(odcisk_katalogu "$H"); wdroz php-web
sprawdz "php-web: tylko odczyt" '[ $K -eq 0 ] && grep -q "^== private_html: brak" "$R/log.txt" && [ "$(odcisk_katalogu "$H")" = "$PRZED" ]'

echo "== konfiguracja i hasło"
konfiguruj "$HASLO" "inne"
sprawdz "różne hasła: brak konfiguracji" '[ $K -eq 2 ] && [ ! -e "$D/config/konfiguracja.php" ]'
sleep 1; konfiguruj "$HASLO" "$HASLO" localhost
sprawdz "host SMTP localhost odrzucony przez reguły produkcji, hasło nigdzie nie zapisane" '[ $K -ne 0 ] && [ ! -e "$D/config/konfiguracja.php" ] && ! grep -rqF "apostrofem" "$H"'
sleep 1; konfiguruj "$HASLO" "$HASLO"
sprawdz "konfiguracja utworzona po odrzuconej próbie" '[ $K -eq 0 ] && [ -f "$D/config/konfiguracja.php" ] && [ ! -e "$D/config/konfiguracja.nowa" ]'
sprawdz "hasło zapisane dokładnie (znaki specjalne) i nie wypisane" '[ "$("$PHP" -r "\$k = require \$argv[1]; echo \$k[\"smtp\"][\"haslo\"];" "$(cygpath -m "$D/config/konfiguracja.php")")" = "$HASLO" ] && ! grep -qF "apostrofem" "$R/log.txt"'
sprawdz "hasło tylko w config/konfiguracja.php" '[ "$(grep -rlF "apostrofem" "$H")" = "$D/config/konfiguracja.php" ]'
sleep 1; konfiguruj "$HASLO" "$HASLO"
sprawdz "ponowna konfiguracja: bez nadpisywania" '[ $K -eq 9 ] && grep -q "już istnieje" "$R/log.txt"'

echo "== baza i cron"
printf '# cudzy wpis\n0 3 * * * /bin/true\n* * * * * /bin/bash /x/cron-pre.sh # kasiadent-pre\n' > "$H/.crontab"; cp "$H/.crontab" "$R/crontab-przed"
PRZED=$(odcisk_katalogu "$H"); wdroz status
sprawdz "status przy niezainicjowanej bazie niczego nie zapisuje" '[ $K -eq 0 ] && grep -q "magazyn_niezainicjowany" "$R/log.txt" && [ "$(odcisk_katalogu "$H")" = "$PRZED" ]'
wdroz cron-wlacz
sprawdz "cron przed inicjalizacją bazy: odmowa" '[ $K -eq 9 ] && cmp -s "$H/.crontab" "$R/crontab-przed"'
sleep 1; wdroz inicjuj
sprawdz "inicjalizacja bazy" '[ $K -eq 0 ] && grep -q magazyn_zainicjowany "$R/log.txt" && [ -s "$D/dane/limity.sqlite" ]'
sleep 1; wdroz inicjuj
sprawdz "druga inicjalizacja odrzucona" '[ $K -eq 9 ] && grep -q juz_zainicjowana "$R/log.txt"'
wdroz smtp-sprawdz
sprawdz "smtp-sprawdz bez serwera: komunikat o niepowodzeniu, bez hasła i adresów" '[ $K -ne 0 ] && grep -q "SMTP: NIEUDANE" "$R/log.txt" && ! grep -qF apostrofem "$R/log.txt" && ! grep -q "@" "$R/log.txt"'
sleep 1; wdroz cron-wlacz
sprawdz "cron włączony, inne wpisy bez zmian" '[ $K -eq 0 ] && [ "$(grep -c "# kasiadent-prod$" "$H/.crontab")" = 1 ] && [ "$(grep -v "# kasiadent-prod$" "$H/.crontab")" = "$(cat "$R/crontab-przed")" ]'
sleep 1; wdroz cron-wlacz
sprawdz "ponowne włączenie nie dubluje wpisu" '[ $K -eq 0 ] && [ "$(grep -c "# kasiadent-prod$" "$H/.crontab")" = 1 ]'
PATH="$R/bin:$PATH" bash "$D/cron-prod.sh" > "$R/log.txt" 2>&1; K=$?
sprawdz "uruchamiacz crona działa (kod 0, bez błędów)" '[ $K -eq 0 ] && [ ! -s "$D/dane/cron-bledy.log" ]'
wdroz status
sprawdz "status: produkcja, odbiorca wg D-261, brak plików prywatnych w public_html" '[ $K -eq 0 ] && grep -q "srodowisko=produkcja" "$R/log.txt" && grep -q "odbiorca_wg_D261=true" "$R/log.txt" && grep -q "pliki prywatne w public_html: 0" "$R/log.txt"'
sprawdz "status bez adresów i haseł" '! grep -q "@" "$R/log.txt" && ! grep -qF apostrofem "$R/log.txt"'
echo tajne > "$D/public_html/composer.json"; wdroz status
sprawdz "status wykrywa plik prywatny w public_html" 'grep -q "pliki prywatne w public_html: 1" "$R/log.txt"'
mv "$D/public_html/composer.json" "$R/odlozony-composer"

echo "== formularz bez wysyłania (PHP wbudowany na atrapie, konfiguracja z narzędzia)"
cp "$WY/public_html/kontakt-wyslij.php" "$WY/public_html/kontakt-znacznik.php" "$D/public_html/"
"$PHP" -d display_errors=0 -S 127.0.0.1:18433 -t "$(cygpath -m "$D/public_html")" > "$R/php-serwer.log" 2>&1 & SP=$!
trap 'kill $SP 2>/dev/null' EXIT
sleep 2
kod() { curl -sS -o "$R/log.txt" -w '%{http_code}' --max-time 20 "$1"; }
K=$(kod http://127.0.0.1:18433/kontakt-znacznik.php)
sprawdz "znacznik: 200 i JSON (konfiguracja wczytana przez PHP WWW)" '[ "$K" = 200 ] && grep -q "\"znacznik\"" "$R/log.txt"'
K=$(kod http://127.0.0.1:18433/kontakt-wyslij.php)
sprawdz "wysyłka GET: 405 (baza i konfiguracja poprawne, nic nie wysłano)" '[ "$K" = 405 ]'
printf "<?php return ['smtp' => ['haslo' => 'TajneTajne77']];\n" > "$H/wydania/konfiguracja-wycofana-20260101-000000-1.php"
printf "<?php return ['smtp' => ['haslo' => __HASLO__,]];\n" > "$H/wydania/konfiguracja-wzor-20260101-000000-1.php"
sleep 1; wdroz sekrety
sprawdz "sekrety: pliki z hasłem wskazane, wzór rozpoznany, żadnej wartości w wyjściu" '[ $K -eq 0 ] && grep -q "ZAWIERA HASŁO.*konfiguracja-wycofana-20260101" "$R/log.txt" && grep -q "bez hasła.*konfiguracja-wzor-20260101" "$R/log.txt" && ! grep -q TajneTajne77 "$R/log.txt"'
sleep 1; wdroz formularz-odrzucenia
sprawdz "formularz-odrzucenia: pięć złych żądań odrzuconych, nic nie wysłano" '[ $K -eq 0 ] && [ "$(grep -c "^ok " "$R/log.txt")" = 5 ] && grep -q "nic nie wysłano" "$R/log.txt"'
sleep 1; wdroz formularz-proba en
sprawdz "formularz-proba na atrapie: próba SMTP (serwer nieistniejący) kończy się błędem wysyłki, bez danych w wyjściu" '[ $K -ne 0 ] && grep -q "HTTP 503 wysylka" "$R/log.txt" && ! grep -q "@" "$R/log.txt" && ! grep -Fq Fikcyjne "$R/log.txt"'
cp "$PR/autoryzacja.txt" "$R/autoryzacja-przed-proba"; grep -v "^[a-z]" "$R/autoryzacja-przed-proba" > "$PR/autoryzacja.txt"
cp "$PR/autoryzacja.txt" "$R/autoryzacja-czysta-proba"
KD_PROD_LOKALNIE="$H" KD_PHP_CLI="$PHP" KD_DZIENNIK_SESJI="$R/dzienniki" bash "$PR/sesja-proba-poczty.sh" pl > "$R/log.txt" 2>&1 < /dev/null; K=$?
sprawdz "sesja próby poczty: nieudana wysyłka zgłoszona, autoryzacja usunięta" '[ $K -eq 1 ] && grep -q "nie wysłano" "$R/log.txt" && cmp -s "$PR/autoryzacja.txt" "$R/autoryzacja-czysta-proba"'
cp "$R/autoryzacja-przed-proba" "$PR/autoryzacja.txt"
S_SONDA=$(odcisk_katalogu "$D/public_html"); sleep 1
echo "<?php" > "$D/public_html/kd-sonda-pozostalosc.php"; wdroz sonda-php
sprawdz "sonda-php: kod, konfiguracja i SQLite poza public_html dostępne, bez klucza 404" '[ $K -eq 0 ] && grep -q "^kod_aplikacji_wczytany=1" "$R/log.txt" && grep -q "^konfiguracja_poza_public_html=1" "$R/log.txt" && grep -q "^sqlite_poza_public_html=1" "$R/log.txt" && grep -q "^bez_klucza=HTTP 404" "$R/log.txt"'
sprawdz "sonda-php: pozostałość i plik sondy wyniesione, public_html bajtowo jak przed" 'grep -q "^sondy_osierocone=1" "$R/log.txt" && grep -q "bajtowo_bez_zmian=tak pliki_sondy_w_public_html=0" "$R/log.txt" && [ -z "$(ls "$D/public_html" | grep kd-sonda)" ] && [ -z "$(ls "$D" | grep kd-sonda)" ] && [ "$(odcisk_katalogu "$D/public_html")" = "$S_SONDA" ]'
sprawdz "sonda-php: bez haseł, klucza i ścieżki katalogu domowego w odpowiedzi" '! grep -Fq "$H" "$R/log.txt" && ! grep -Fq Fikcyjne "$R/log.txt" && ! grep -qi "x-kd-sonda" "$R/log.txt"'
sleep 1; KD_SONDA_PORT=18499 wdroz sonda-php
sprawdz "sonda-php bez odpowiedzi serwera: błąd, mimo to nic nie zostaje" '[ $K -eq 9 ] && [ -z "$(ls "$D/public_html" | grep kd-sonda)" ] && [ -z "$(ls "$D" | grep kd-sonda)" ] && [ "$(odcisk_katalogu "$D/public_html")" = "$S_SONDA" ]'
printf 'RewriteCond %%{HTTP_HOST} !^www\\.kasiadent\\.pl$\n' > "$D/public_html/.htaccess"; sleep 1; wdroz sonda-php
sprawdz "sonda-php po publikacji: odmowa bez zapisu" '[ $K -eq 9 ] && grep -q "tylko przed publikacją" "$R/log.txt" && [ -z "$(ls "$D/public_html" | grep kd-sonda)" ]'
mv "$D/public_html/.htaccess" "$R/odlozony-htaccess"
sleep 1; wdroz konfiguracja-wycofaj
P=$(sed -n 's/.*(formularz odpowiada 503): //p' "$R/log.txt")
K=$(kod http://127.0.0.1:18433/kontakt-wyslij.php)
sprawdz "po konfiguracja-wycofaj formularz zamknięty (503)" '[ "$K" = 503 ] && [ -n "$P" ]'
sleep 1; wdroz konfiguracja-przywroc "$P"
K2=$K; K=$(kod http://127.0.0.1:18433/kontakt-wyslij.php)
sprawdz "konfiguracja-przywroc: formularz znów działa (405)" '[ "$K" = 405 ]'
kill $SP 2>/dev/null

echo "== sesja właściciela (sesja-wiadomosci.sh)"
grep -Ev '^[[:space:]]*(#|$)' "$PR/autoryzacja.txt" > "$R/zgody-przed-sesja" || true
cp "$PR/autoryzacja.txt" "$R/autoryzacja-kopia"; grep -E '^[[:space:]]*#' "$R/autoryzacja-kopia" > "$PR/autoryzacja.txt"
cp "$PR/autoryzacja.txt" "$R/autoryzacja-czysta"; mkdir -p "$R/dzienniki"
sesja() { env -u KD_PROD_LOKALNIE KD_PROD_LOKALNIE="$H" KD_PHP_CLI="$PHP" KD_CZEKAJ=0 KD_DZIENNIK_SESJI="$R/dzienniki" bash "$PR/sesja-wiadomosci.sh" smtp.atrapa.test > "$R/log.txt" 2>&1 < /dev/null; K=$?; }
sleep 1; sesja
sprawdz "sesja przy niedziałającym SMTP: konfiguracja wycofana, wiersz zgody usunięty" '[ $K -eq 1 ] && grep -q "konfigurację wycofano" "$R/log.txt" && [ ! -e "$D/config/konfiguracja.php" ] && cmp -s "$PR/autoryzacja.txt" "$R/autoryzacja-czysta"'
sprawdz "dziennik sesji bez hasła" '! grep -rqF apostrofem "$R/dzienniki"'
echo "odczyt D-998" >> "$PR/autoryzacja.txt"; sleep 1; sesja
sprawdz "sesja przy otwartej innej zgodzie: odmowa bez zmian" '[ $K -eq 3 ] && grep -q "aktywny wiersz" "$R/log.txt" && grep -q "^odczyt D-998" "$PR/autoryzacja.txt"'
cp "$R/autoryzacja-czysta" "$PR/autoryzacja.txt"; echo "wiadomosci D-317" >> "$PR/autoryzacja.txt"; sleep 1; sesja
sprawdz "sesja po przerwanej sesji: pozostały wiersz usunięty, po sesji plik czysty" '[ $K -eq 1 ] && grep -q "pozostały po przerwanej sesji" "$R/log.txt" && cmp -s "$PR/autoryzacja.txt" "$R/autoryzacja-czysta"'
cp "$R/autoryzacja-kopia" "$PR/autoryzacja.txt"
sleep 1; wdroz konfiguracja-przywroc "$(ls "$W" | sed -n 's/^\(konfiguracja-wycofana-[0-9-]*\)\.php$/\1/p' | tail -1)"

echo "== kopie, aktualizacja i przywracanie aplikacji"
sleep 1; wdroz kopia
KOP=$(sed -n 's/^kopia: \(kopia-[0-9-]*\).*/\1/p' "$R/log.txt")
sprawdz "kopia konfiguracji i crontaba (bez bazy limitów)" '[ $K -eq 0 ] && cmp -s "$W/$KOP/konfiguracja.php" "$D/config/konfiguracja.php" && [ -s "$W/$KOP/crontab.txt" ] && [ -z "$(find "$W/$KOP" -name "*.sqlite*")" ]'
sleep 1; wdroz konfiguracja-przywroc "$KOP"
sprawdz "przywrócenie przy istniejącej konfiguracji: odmowa" '[ $K -eq 9 ]'
S_APP=$(odcisk_katalogu "$D/src"); S_KONF=$(sha256sum "$D/config/konfiguracja.php"); S_WWW=$(odcisk_katalogu "$D/public_html")
printf '\n// wersja druga\n' >> "$R/repo/backend/src/Aplikacja.php"
sleep 1; wdroz aplikacja
P=$(sed -n 's/.*poprzednia: \(aplikacja-poprzednia-[0-9-]*\).*/\1/p' "$R/log.txt")
sprawdz "aktualizacja aplikacji: nowa wersja, config, dane i public_html bez zmian" '[ $K -eq 0 ] && grep -q "wersja druga" "$D/src/Aplikacja.php" && [ "$(sha256sum "$D/config/konfiguracja.php")" = "$S_KONF" ] && [ -s "$D/dane/limity.sqlite" ] && [ "$(odcisk_katalogu "$D/public_html")" = "$S_WWW" ]'
sleep 1; wdroz aplikacja-przywroc "$P"
sprawdz "aplikacja-przywroc: poprzedni kod" '[ $K -eq 0 ] && [ "$(odcisk_katalogu "$D/src")" = "$S_APP" ]'
printf '<?php syntax error(' > "$R/repo/backend/src/Zepsuty.php"
sleep 1; wdroz aplikacja
sprawdz "błąd składni PHP w pakiecie: odmowa, działa poprzednia wersja" '[ $K -eq 9 ] && grep -q "składni" "$R/log.txt" && [ "$(odcisk_katalogu "$D/src")" = "$S_APP" ]'
mv "$R/repo/backend/src/Zepsuty.php" "$R/zepsuty.php"
sed -i 's/7\.4\.1/7.0.0/' "$R/repo/backend/composer.lock"
sleep 1; wdroz aplikacja
sprawdz "vendor niezgodny z composer.lock: odmowa" '[ $K -eq 9 ] && grep -q "composer.lock" "$R/log.txt" && [ "$(odcisk_katalogu "$D/src")" = "$S_APP" ]'

sleep 1; wdroz cron-wylacz
sprawdz "cron wyłączony, pozostałe wpisy bez zmian" '[ $K -eq 0 ] && cmp -s "$H/.crontab" "$R/crontab-przed"'
echo; echo "Zaliczone: $OK, niezaliczone: $BL"; [ "$BL" -eq 0 ]
