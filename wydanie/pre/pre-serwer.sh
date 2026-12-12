#!/usr/bin/env bash
# Operacje na serwerze dla środowiska /pre/. Uruchamia je wdroz-pre.sh:  ssh hostido bash -s -- POLECENIE [ARG…] < tryb.sh + pre-serwer.sh
#
# Zabezpieczenia:
#  - ścieżki wyznaczane od rzeczywistego $HOME (pwd -P); katalog domeny bez dowiązań symbolicznych; /pre/, aplikacja, ~/wydania,
#    config/, dane/ i plik haseł nie mogą być dowiązaniami; cel nigdy w /test/;
#  - odcisk /test/ (lista, rozmiary, czasy, uprawnienia) przed i po każdej operacji zmieniającej – różnica = alarm i kod 8;
#  - nowa wersja jest rozpakowywana i sprawdzana obok (sumy SHA-256, komplet plików, brak dowiązań i plików specjalnych, hasło,
#    noindex, KD_KORZEN, brak HSTS), a dopiero potem podmieniana przez rename na tym samym systemie plików; błąd = przywrócenie;
#  - tryb „Wykluczenie nazwiska” (D-303, tryb.sh): wersja z pełnymi stronami O mnie nie zostanie włączona ani przywrócona;
#    pełne strony przyjmuje tylko skrypt poprzedzony przez wdroz-pre.sh wierszem KD_TRYB_ZWERYFIKOWANY=pelny (po sprawdzeniu
#    rejestru decyzji); argument polecenia ani wywołanie ręczne blokady nie zdejmują;
#  - nic nie jest usuwane: zastępowane wersje i kopie trafiają do ~/wydania (0700);
#  - wyjście bez danych osobowych, haseł i kluczy.
set -euo pipefail
umask 077
export LC_ALL=C

H=$(cd "$HOME" && pwd -P)
DOMKAT="$H/domains/host126812.xce.pl"
DOM="$DOMKAT/public_html"
LIVE="$DOM/pre"
TEST="$DOM/test"
# Aplikacja poza public_html, ale w katalogu domeny: PHP strony (LiteSpeed) ma open_basedir ograniczony do katalogu domeny
# (rozpoznanie Hostido 2026-12-07); ~/kasiadent-pre byłby dla PHP niedostępny.
APP="$DOMKAT/kasiadent-pre"
W="$H/wydania"
HTP="$H/.htpasswd-kasiadent-pre"
CZAS=$(date +%Y%m%d-%H%M%S)
ELEMENTY_APLIKACJI="src bin vendor composer.json composer.lock"

stop() { echo "STOP: $*" >&2; exit 9; }
nazwa() { [[ "$1" =~ ^(pre|aplikacja)-[a-z]+-[0-9]{8}-[0-9]{6}$ ]] || stop "nieprawidłowa nazwa: $1"; }
plik_w() { [[ "$1" =~ ^[a-z0-9-]+\.(tgz|sha256|php)$ ]] || stop "nieprawidłowa nazwa pliku: $1"; [ -f "$W/$1" ] && [ ! -L "$W/$1" ] || stop "brak pliku: $1"; }
# ścieżka dla PHP (na Windows w próbie lokalnej: C:/…; na serwerze bez zmian)
dla_php() { if command -v cygpath >/dev/null 2>&1; then cygpath -m "$1"; else printf '%s' "$1"; fi; }
bez_danych() { sed -E 's/[^ @<>]+@[^ @<>]+/<email>/g; s/[0-9]{1,3}(\.[0-9]{1,3}){3}/<ip>/g; s/[0-9a-fA-F]{1,4}(:[0-9a-fA-F]{0,4}){3,7}/<ip>/g'; }

straznik() {
  [ -d "$DOM" ] || stop "brak katalogu domeny"
  [ "$(readlink -f "$DOM")" = "$DOM" ] || stop "ścieżka katalogu domeny zawiera dowiązanie symboliczne"
  local k
  for k in "$LIVE" "$APP" "$W" "$HTP" "$APP/config" "$APP/dane" "$APP/dane/dziennik"; do
    [ ! -L "$k" ] || stop "dowiązanie symboliczne: ${k#"$H"/}"
  done
  case "$LIVE/" in "$TEST"/*) stop "cel w /test/" ;; esac
  case "$APP/" in "$DOM"/*) stop "aplikacja w katalogu WWW" ;; esac
  case "$APP/" in "$DOMKAT"/*) ;; *) stop "aplikacja poza katalogiem domeny (open_basedir PHP)" ;; esac
  mkdir -p "$W"
  chmod 700 "$W"
  [ "$(stat -c %d "$W")" = "$(stat -c %d "$DOM")" ] || stop "~/wydania i katalog WWW na różnych systemach plików – zamiana nie byłaby atomowa"
}

odcisk_test() {
  if [ -e "$TEST" ]; then (cd "$TEST" && find . -printf '%p|%y|%s|%T@|%m\n' | sort | sha256sum | cut -c1-16); else echo brak; fi
}

# Ramka operacji zmieniającej: strażnik, odcisk /test/ przed i po.
T0=""
start() { straznik; T0=$(odcisk_test); trap koniec EXIT; }
koniec() {
  local kod=$?
  if [ -n "$T0" ] && [ "$(odcisk_test)" != "$T0" ]; then echo "ALARM: katalog /test/ zmienił się w trakcie operacji" >&2; kod=8; fi
  exit $kod
}

php_cli() {
  local p
  p=$(command -v "${1:-php}") || stop "brak PHP CLI: ${1:-php}"
  [[ "$p" == /* ]] || stop "PHP CLI musi mieć ścieżkę bezwzględną"
  "$p" -r 'exit(PHP_VERSION_ID >= 80300 && extension_loaded("pdo_sqlite") && extension_loaded("mbstring") && extension_loaded("openssl") ? 0 : 1);' \
    || stop "PHP CLI: wymagane PHP ≥ 8.3 z pdo_sqlite, mbstring, openssl"
  printf '%s' "$p"
}

# Rozpakowanie pakietu z ~/wydania obok wersji bieżącej i kontrola kompletności.
rozpakuj() {   # $1 nazwa katalogu, $2 archiwum, $3 sumy
  local D="$W/$1"
  [ ! -e "$D" ] || stop "katalog już istnieje: $1"
  mkdir -m 700 "$D"
  tar -xzf "$W/$2" -C "$D" --no-same-owner --no-same-permissions
  [ -z "$(find "$D" -type l -print -quit)" ] || stop "pakiet zawiera dowiązania symboliczne"
  [ -z "$(find "$D" ! -type f ! -type d -print -quit)" ] || stop "pakiet zawiera pliki specjalne"
  (cd "$D" && sha256sum -c --quiet "$W/$3") || stop "sumy kontrolne niezgodne"
  # bez podstawiania procesów <(…): na Hostido (CageFS) nie ma /dev/fd
  local pliki manifest
  pliki=$(cd "$D" && find . -type f | sed 's#^\./##' | sort)
  manifest=$(sed -E 's/^[0-9a-f]{64} [ *]//' "$W/$3" | sort)
  [ -n "$pliki" ] && [ "$pliki" = "$manifest" ] || stop "pakiet niekompletny lub z nadmiarowymi plikami"
}

sprawdz_strone() {   # wymagania bezpieczeństwa wariantu /pre/
  local D=$1 h="$1/.htaccess"
  [ -f "$h" ] || stop "brak .htaccess"
  [ "$(head -n 1 "$h")" = "AuthType Basic" ] || stop ".htaccess nie zaczyna się od uwierzytelniania"
  grep -Fxq "AuthUserFile \"$HTP\"" "$h" || stop "AuthUserFile nie wskazuje ~/.htpasswd-kasiadent-pre"
  grep -Fxq "Require valid-user" "$h" || stop "brak Require valid-user"
  grep -Fq 'X-Robots-Tag "noindex, nofollow"' "$h" || stop "brak noindex"
  grep -Fxq "SetEnv KD_KORZEN \"$APP\"" "$h" || stop "KD_KORZEN nie wskazuje katalogu aplikacji (~/domains/host126812.xce.pl/kasiadent-pre)"
  ! grep -qi 'Strict-Transport-Security' "$h" || stop "HSTS w .htaccess"
  [ -z "$(find "$D" -type l -print -quit)" ] || stop "dowiązania symboliczne w wariancie"
  [ -f "$HTP" ] && [ -s "$HTP" ] || stop "brak pliku haseł ~/.htpasswd-kasiadent-pre"
  [ -z "$(find "$HTP" -perm -o+w)" ] || stop "plik haseł zapisywalny dla innych"
}

sprawdz_tryb() {   # $1 katalog
  [ "${KD_TRYB_ZWERYFIKOWANY:-}" != pelny ] || return 0
  local b
  b=$(bledy_wykluczenia "$1")
  [ -z "$b" ] || stop "BLOKADA – obowiązuje tryb „Wykluczenie nazwiska” (D-303): $b"
}

uprawnienia_strony() { find "$1" -type d -exec chmod 755 {} +; find "$1" -type f -exec chmod 644 {} +; }

podmien_strone() {   # $1 katalog w ~/wydania do włączenia, $2 etykieta dla zastępowanej wersji; wypisuje zastąpioną (albo „brak”)
  local N=$1 P=brak
  if [ -e "$LIVE" ]; then P="pre-$2-$CZAS"; mv "$LIVE" "$W/$P"; fi
  if ! mv "$W/$N" "$LIVE"; then
    [ "$P" = brak ] || mv "$W/$P" "$LIVE"
    stop "zamiana nieudana – przywrócono poprzedni stan"
  fi
  echo "zastapiona=$P"
}

wczytaj_konfiguracje() {   # kontrola konfiguracji testowej przez backend; wypisuje tylko wartości logiczne
  "$1" -r '
    require $argv[1] . "/vendor/autoload.php";
    $k = KasiaDent\Kontakt\Konfiguracja::zPliku($argv[2]);
    $ok = $k->jestTest() && $k->smtp["zablokowana"] === true && str_ends_with($k->smtp["do"], ".invalid");
    echo "srodowisko_test=", var_export($k->jestTest(), true), " wysylka_zablokowana=", var_export($k->smtp["zablokowana"], true),
         " cron_wymagany=", var_export($k->limity["cron_wymagany"], true), "\n";
    exit($ok ? 0 : 1);' "$(dla_php "$APP")" "$(dla_php "$2")"
}

POL=${1:-}
shift || true
case "$POL" in
  odcisk-test)
    straznik; odcisk_test ;;

  strona-rozpakuj)   # N
    start; nazwa "$1"; plik_w "$1.tgz"; plik_w "$1.sha256"
    rozpakuj "$1" "$1.tgz" "$1.sha256"
    sprawdz_strone "$W/$1"
    sprawdz_tryb "$W/$1"
    uprawnienia_strony "$W/$1"
    echo "rozpakowano i sprawdzono: $(wc -l < "$W/$1.sha256") plików" ;;

  strona-zamien)   # N
    start; nazwa "$1"; [ -d "$W/$1" ] || stop "brak katalogu $1"
    sprawdz_strone "$W/$1"
    sprawdz_tryb "$W/$1"
    podmien_strone "$1" poprzednie ;;

  strona-przywroc)   # NAZWA z ~/wydania albo „brak” (wtedy /pre/ jest tylko wyłączane)
    start
    if [ "$1" = brak ]; then
      [ ! -e "$LIVE" ] || mv "$LIVE" "$W/pre-wycofane-$CZAS"
      echo "zastapiona=pre-wycofane-$CZAS (katalog /pre/ wyłączony)"
    else
      nazwa "$1"; [[ "$1" == pre-* ]] || stop "to nie jest wersja /pre/"; [ -d "$W/$1" ] || stop "brak $1"
      sprawdz_strone "$W/$1"
      sprawdz_tryb "$W/$1"
      podmien_strone "$1" wycofane
    fi ;;

  aplikacja)   # N PHP_CLI
    start; nazwa "$1"; plik_w "$1.tgz"; plik_w "$1.sha256"
    PHP=$(php_cli "${2:-}")
    rozpakuj "$1" "$1.tgz" "$1.sha256"
    D="$W/$1"
    LISTA=$(find "$D/src" "$D/bin" -name '*.php')   # bez <(…) – brak /dev/fd na serwerze
    [ -n "$LISTA" ] || stop "brak plików PHP aplikacji"
    while IFS= read -r f; do "$PHP" -l "$(dla_php "$f")" >/dev/null || stop "błąd składni PHP"; done <<< "$LISTA"
    find "$D" -type d -exec chmod 700 {} +; find "$D" -type f -exec chmod 600 {} +
    mkdir -p "$APP/config" "$APP/dane/dziennik"
    chmod 700 "$APP" "$APP/config" "$APP/dane" "$APP/dane/dziennik"
    B="$W/aplikacja-poprzednia-$CZAS"
    mkdir -m 700 "$B"
    stare=(); nowe=()
    cofnij() {
      local k
      for k in "${nowe[@]}"; do mv "$APP/$k" "$D/$k"; done
      for k in "${stare[@]}"; do mv "$B/$k" "$APP/$k"; done
    }
    for k in $ELEMENTY_APLIKACJI; do
      if [ -e "$APP/$k" ]; then mv "$APP/$k" "$B/" || { cofnij; stop "podmiana aplikacji – przywrócono poprzednią"; }; stare+=("$k"); fi
      mv "$D/$k" "$APP/" || { cofnij; stop "podmiana aplikacji – przywrócono poprzednią"; }; nowe+=("$k")
    done
    if ! "$PHP" -r 'require $argv[1] . "/vendor/autoload.php"; exit(class_exists("KasiaDent\\Kontakt\\TransportZablokowany") ? 0 : 1);' "$(dla_php "$APP")"; then
      cofnij; stop "aplikacja nie ładuje się – przywrócono poprzednią"
    fi
    echo "aplikacja podmieniona; poprzednia: ${B#"$H"/} (${#stare[@]} elementów)" ;;

  konfiguracja)   # WZOR(plik w ~/wydania) CRON(true|false) PHP_CLI HOST
    start; plik_w "$1"; [[ "$2" =~ ^(true|false)$ ]] || stop "cron: true|false"; [[ "$4" =~ ^[a-z0-9.-]+$ ]] || stop "host"
    PHP=$(php_cli "$3")
    [ -d "$APP/vendor" ] || stop "najpierw aplikacja"
    K="$APP/config/konfiguracja.php"; N="$APP/config/konfiguracja.nowa"
    [ ! -e "$K" ] && [ ! -e "$N" ] || stop "konfiguracja już istnieje – bez nadpisywania"
    sed -e "s#__KORZEN__#$(dla_php "$APP")#g" -e "s#__PUBLICZNY__#$(dla_php "$DOM")#" -e "s#__HOST__#$4#" -e "s#__CRON__#$2#" "$W/$1" > "$N"
    "$PHP" -r '$p = $argv[1]; $t = file_get_contents($p); $n = substr_count($t, "__KLUCZ__");
      file_put_contents($p, str_replace("__KLUCZ__", base64_encode(random_bytes(48)), $t)); exit($n === 1 ? 0 : 1);' "$(dla_php "$N")" \
      || { mv "$N" "$W/konfiguracja-odrzucona-$CZAS.php"; stop "wzór konfiguracji niepoprawny"; }
    chmod 600 "$N"
    wczytaj_konfiguracje "$PHP" "$N" || { mv "$N" "$W/konfiguracja-odrzucona-$CZAS.php"; stop "konfiguracja odrzucona przez backend lub wysyłka niezablokowana"; }
    mv "$N" "$K"
    echo "konfiguracja utworzona (0600; klucz wylosowany na serwerze, niewypisywany)" ;;

  cron-przelacz)   # true|false PHP_CLI
    start; [[ "$1" =~ ^(true|false)$ ]] || stop "true|false"
    PHP=$(php_cli "${2:-}")
    K="$APP/config/konfiguracja.php"; [ -f "$K" ] || stop "brak konfiguracji"
    cp -p "$K" "$W/konfiguracja-pre-$CZAS.php"
    sed -i -E "s/('cron_wymagany' => )(true|false),/\1$1,/" "$K"
    if ! wczytaj_konfiguracje "$PHP" "$K" | grep -q "cron_wymagany=$1"; then
      cp -p "$W/konfiguracja-pre-$CZAS.php" "$K"; stop "zmiana nieudana – przywrócono konfigurację"
    fi
    echo "cron_wymagany=$1 (kopia poprzedniej: ~/wydania/konfiguracja-pre-$CZAS.php)" ;;

  cron-wlacz)   # PHP_CLI
    start
    PHP=$(php_cli "${1:-}")
    [ -f "$APP/config/konfiguracja.php" ] || stop "najpierw konfiguracja"
    U="$APP/cron-pre.sh"
    cat > "$U" <<SKRYPT
#!/usr/bin/env bash
# Uruchamiacz crona /pre/ (generowany przez pre-serwer.sh). Kod wyjścia i komunikaty błędów – bez danych osobowych – trafiają
# do dane/cron-bledy.log z czasem UTC; plik powyżej 256 KB przechodzi w cron-bledy.log.1 (poprzedni .1 jest zastępowany).
cd "$APP" || exit 1
L=dane/cron-bledy.log
if [ -f "\$L" ] && [ "\$(stat -c %s "\$L")" -gt 262144 ]; then mv -f "\$L" "\$L.1"; fi
if command -v flock >/dev/null 2>&1; then BLOKADA=(flock -n -E 75 dane/cron.lock); else BLOKADA=(); fi
WYJ=\$( { "\${BLOKADA[@]}" "$PHP" bin/czyszczenie.php >/dev/null; } 2>&1 ); KOD=\$?
if [ "\$KOD" -ne 0 ] || [ -n "\$WYJ" ]; then
  printf '%s kod=%s %s\n' "\$(date -u +%Y-%m-%dT%H:%M:%SZ)" "\$KOD" "\$(printf '%s' "\$WYJ" | tr '\n' ' ' | cut -c1-300 \
    | sed -E 's/[^ @<>]+@[^ @<>]+/<email>/g; s/[0-9]{1,3}(\.[0-9]{1,3}){3}/<ip>/g')" >> "\$L"
fi
exit "\$KOD"
SKRYPT
    chmod 700 "$U"
    bash -n "$U" || stop "uruchamiacz crona: błąd składni"
    (crontab -l 2>/dev/null || true) > "$W/crontab-$CZAS.txt"
    if grep -q '# kasiadent-pre$' "$W/crontab-$CZAS.txt"; then echo "wpis crona już istnieje"
    else { cat "$W/crontab-$CZAS.txt"; echo "* * * * * /bin/bash \"$U\" # kasiadent-pre"; } | crontab -; echo "cron włączony (kopia crontaba: ~/wydania/crontab-$CZAS.txt)"; fi
    [ "$(crontab -l | grep -c '# kasiadent-pre$')" = 1 ] || stop "wpis crona niezgodny" ;;

  cron-wylacz)
    start
    (crontab -l 2>/dev/null || true) > "$W/crontab-$CZAS.txt"
    grep -v '# kasiadent-pre$' "$W/crontab-$CZAS.txt" | crontab -
    [ "$( (crontab -l 2>/dev/null || true) | grep -c '# kasiadent-pre$')" = 0 ] || stop "wpis crona nadal istnieje"
    echo "cron wyłączony (kopia crontaba: ~/wydania/crontab-$CZAS.txt)" ;;

  status)   # PHP_CLI
    straznik; PHP=$(php_cli "${1:-}")
    set +e; "$PHP" "$(dla_php "$APP/bin/czyszczenie.php")" --status 2>&1 | bez_danych; KOD=${PIPESTATUS[0]}; set -e
    echo "kod=$KOD"; exit "$KOD" ;;

  diagnoza)   # PHP_CLI – stan crona, konfiguracji i /pre/ bez danych osobowych
    straznik; PHP=$(php_cli "${1:-}")
    echo "== cron: wpisów kasiadent-pre: $( (crontab -l 2>/dev/null || true) | grep -c '# kasiadent-pre$'); uruchamiacz: $([ -x "$APP/cron-pre.sh" ] && echo jest || echo brak)"
    echo "== ostatnie błędy crona"; if [ -f "$APP/dane/cron-bledy.log" ]; then tail -n 20 "$APP/dane/cron-bledy.log" | bez_danych; else echo "(brak błędów)"; fi
    echo "== status czyszczenia"; "$PHP" "$(dla_php "$APP/bin/czyszczenie.php")" --status 2>&1 | bez_danych || true
    echo "== konfiguracja"; if [ -f "$APP/config/konfiguracja.php" ]; then wczytaj_konfiguracje "$PHP" "$APP/config/konfiguracja.php" || echo "konfiguracja NIEPOPRAWNA"; else echo brak; fi
    echo "== uprawnienia"; for k in "$APP" "$APP/config" "$APP/config/konfiguracja.php" "$APP/dane" "$APP/dane/limity.sqlite" "$HTP" "$W"; do
      [ -e "$k" ] && echo "$(stat -c %a "$k") ${k#"$H"/}"; done
    echo "== /pre/: $([ -d "$LIVE" ] && head -n 1 "$LIVE/.htaccess" || echo brak); odcisk /test/: $(odcisk_test)" ;;

  diagnostyka-wlacz)   # PLIK w ~/wydania
    start; plik_w "$1"; [ -d "$LIVE" ] || stop "brak /pre/"; sprawdz_strone "$LIVE"
    [ ! -e "$LIVE/kd-diagnostyka.php" ] || stop "diagnostyka już włączona"
    cp "$W/$1" "$LIVE/kd-diagnostyka.php"; chmod 644 "$LIVE/kd-diagnostyka.php"; echo "diagnostyka włączona (za hasłem /pre/)" ;;

  diagnostyka-wylacz)
    start
    if [ -e "$LIVE/kd-diagnostyka.php" ]; then mv "$LIVE/kd-diagnostyka.php" "$W/kd-diagnostyka-$CZAS.php"; echo "diagnostyka wyłączona"; else echo "diagnostyka nie była włączona"; fi ;;

  lista)
    straznik; ls -l "$W" ;;

  *)
    stop "nieznane polecenie: $POL" ;;
esac
