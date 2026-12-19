#!/usr/bin/env bash
# Środowisko przedprodukcyjne /pre/ na Hostido (docs/archiwum/PLAN_PREPRODUKCJA_HOSTIDO.md). Git Bash; klucz SSH w agencie (ładuje właściciel).
#   bash wdroz-pre.sh rozpoznanie                 odczyt konfiguracji serwera (bez zapisu)
#   bash wdroz-pre.sh strona KATALOG [--bez-php]  wariant z przedprodukcja.py: pakiet obok, kontrola, podmiana, kontrola 401 (błąd = wycofanie)
#   bash wdroz-pre.sh aplikacja                   kod backendu do ~/domains/host126812.xce.pl/kasiadent-pre (config/ i dane/ zostają; błąd = przywrócenie)
#   bash wdroz-pre.sh konfiguracja [cron]         konfiguracja testowa z zablokowaną wysyłką (klucz losowany na serwerze); bez nadpisywania
#   bash wdroz-pre.sh cron-wlacz | cron-wylacz | cron-przelacz true|false
#   bash wdroz-pre.sh status | diagnoza           stan czyszczenia / crona, konfiguracji i uprawnień (bez danych osobowych)
#   bash wdroz-pre.sh diagnostyka-wlacz | diagnostyka-wylacz   tymczasowy kd-diagnostyka.php (PHP, KD_KORZEN, LiteSpeed)
#   bash wdroz-pre.sh lista | wycofaj NAZWA       wersje w ~/wydania / przywrócenie wersji /pre/
#   bash wdroz-pre.sh wylacz                      awaryjne wyłączenie /pre/ (przeniesienie do ~/wydania; /test/ i aplikacja bez zmian)
# Logika serwera: pre-serwer.sh (strażnicy ścieżek, ochrona /test/, podmiana z przywróceniem). Niczego nie usuwa.
# Blokada (D-303): w trybie „Wykluczenie nazwiska” (../tryb-wydania.txt) pełne strony O mnie są odrzucane przed wysyłką (tryb.sh),
# a na serwerze przed podmianą i przed wycofaniem. Gdy automatyczne wycofanie jest zablokowane, /pre/ zostaje wyłączone.
# Zmienne: KD_PHP_CLI (PHP CLI na serwerze, domyślnie „php”), KD_PRE_ADRES (adres kontroli 401).
# Próba lokalna (test-wdroz-pre.sh): KD_PRE_LOKALNIE=<katalog-domowy-atrapa> – polecenia bez SSH, w atrapie katalogu domowego;
# tylko wtedy działają KD_PRE_TRYB i KD_PRE_REJESTR (inny plik trybu i rejestr decyzji).
set -euo pipefail
cd "$(dirname "$0")"
. ./tryb.sh
PLIK_TRYBU=../tryb-wydania.txt; REJESTR=../../docs/DECISIONS.md
SSH=/c/Windows/System32/OpenSSH/ssh.exe
[ -x "$SSH" ] || SSH=ssh
if [ -n "${KD_PRE_LOKALNIE:-}" ]; then
  PLIK_TRYBU=${KD_PRE_TRYB:-$PLIK_TRYBU}; REJESTR=${KD_PRE_REJESTR:-$REJESTR}
  zdalnie() { HOME="$KD_PRE_LOKALNIE" PATH="$KD_PRE_LOKALNIE/../bin:$PATH" bash -c "$*"; }
else
  zdalnie() { "$SSH" -o BatchMode=yes -o ConnectTimeout=30 hostido "$@"; }
fi
TRYB=$(tryb_wydania "$PLIK_TRYBU" "$REJESTR")
ADRES=${KD_PRE_ADRES:-https://host126812.xce.pl/pre/}
PHP_CLI=${KD_PHP_CLI:-php}
HOST=host126812.xce.pl
BACKEND=../../backend
CZAS=$(date +%Y%m%d-%H%M%S)

argument() { [[ "$1" =~ ^[A-Za-z0-9._/-]+$ ]] || { echo "niedozwolony argument: $1"; exit 2; }; }
serwer() {   # końce wierszy CRLF (checkout z core.autocrlf) usuwane przed wysłaniem – inaczej bash na serwerze przerwie
  local a; for a in "$@"; do argument "$a"; done
  # tryb trafia na serwer jako wiersz skryptu, nie jako argument – ręczne wywołanie pre-serwer.sh nie może go podać
  { echo "KD_TRYB_ZWERYFIKOWANY=$TRYB"; cat tryb.sh pre-serwer.sh; } | tr -d '\r' | zdalnie "bash -s -- $*"
}
wyslij_plik() {   # stdin -> ~/wydania/$1 (0600)
  [[ "$1" =~ ^[a-z0-9-]+\.(tgz|sha256|php)$ ]] || exit 2
  zdalnie "umask 077; test ! -L \"\$HOME/wydania\" && mkdir -p \"\$HOME/wydania\" && chmod 700 \"\$HOME/wydania\" && test ! -e \"\$HOME/wydania/$1\" && cat > \"\$HOME/wydania/$1\""
}
kontrola_401() {   # brak odpowiedzi (000) powtarzany trzykrotnie – pojedynczy błąd sieci nie wyłącza /pre/; każdy inny kod od razu
  local k i
  for i in 1 2 3; do
    k=$(curl -sS -o /dev/null -w '%{http_code}' --max-time 30 "$ADRES" 2>/dev/null || true)
    [ "$k" = 000 ] && [ "$i" != 3 ] || break
    sleep "${KD_PRE_PRZERWA:-5}"
  done
  printf '%s' "$k"
}
sumy() { sed -E 's/^([0-9a-f]{64}) \*/\1  /'; }   # sha256sum w Git Bash zapisuje „hash *plik”
bez_dowiazan() { [ -z "$(find "$@" -type l -print -quit)" ] || { echo "STOP: dowiązania symboliczne w $*"; exit 2; }; }

case "${1:-}" in
  rozpoznanie)
    zdalnie 'set +e; echo "== powłoka: $SHELL"; echo "== php (cli)"; command -v php; php -v | head -1
      php -m | grep -iE "^(pdo_sqlite|sqlite3|mbstring|openssl|ctype|filter|hash)$" | tr "\n" " "; echo
      echo "== inne php"; ls -d /opt/alt/php8*/usr/bin/php /usr/local/bin/php8* /usr/bin/php8* 2>/dev/null | tr "\n" " "; echo
      echo "== ini cli"; php -r "echo \"open_basedir=\", ini_get(\"open_basedir\") === \"\" ? \"nie\" : \"tak\", \" disable_functions=\", ini_get(\"disable_functions\"), PHP_EOL;"
      echo "== narzędzia"; for n in flock crontab sha256sum tar readlink stat; do printf "%s=%s " $n "$(command -v $n >/dev/null && echo tak || echo NIE)"; done; echo
      echo "== cron (liczba wpisów)"; crontab -l 2>/dev/null | grep -vc "^#"
      echo "== katalogi"; ls -ld "$HOME" "$HOME/domains/host126812.xce.pl/public_html" "$HOME/domains/host126812.xce.pl/public_html/"* "$HOME/wydania" "$HOME/domains/host126812.xce.pl/kasiadent-pre" 2>&1 | cut -c1-120
      echo "== dowiązania na ścieżce"; readlink -f "$HOME/domains/host126812.xce.pl/public_html"
      echo "== plik haseł /pre/"; test -s "$HOME/.htpasswd-kasiadent-pre" && echo jest || echo brak
      echo "== miejsce"; df -h "$HOME" 2>/dev/null | tail -1; echo "== umask"; umask' ;;

  strona)
    W=${2:?podaj katalog wariantu z przedprodukcja.py}
    [ -f "$W/manifest.sha256" ] && [ -f "$W/pre/.htaccess" ] || { echo "to nie jest wariant /pre/: $W"; exit 2; }
    bez_dowiazan "$W/pre"
    (cd "$W/pre" && sha256sum -c --quiet ../manifest.sha256) || { echo "STOP: wariant niezgodny z manifestem"; exit 2; }
    if [ "$TRYB" != pelny ]; then
      B=$(bledy_wykluczenia "$W/pre")
      [ -z "$B" ] || { echo "STOP: BLOKADA – obowiązuje tryb „Wykluczenie nazwiska” (D-303):"; echo "$B"; exit 2; }
    fi
    WYKL=(); FILTR='^$'
    if [ "${3:-}" = --bez-php ]; then WYKL=(--exclude='*.php'); FILTR='  [^ ]*\.php$'; fi
    N="pre-nowe-$CZAS"
    tar -czf - -C "$W/pre" "${WYKL[@]}" . | wyslij_plik "$N.tgz"
    grep -v "$FILTR" "$W/manifest.sha256" | sumy | wyslij_plik "$N.sha256"
    serwer strona-rozpakuj "$N"
    WYNIK=$(serwer strona-zamien "$N"); echo "$WYNIK"
    P=${WYNIK##*zastapiona=}
    KOD=$(kontrola_401)
    if [ "$KOD" != 401 ]; then
      echo "AWARIA: bez hasła HTTP $KOD (oczekiwano 401) – wycofanie do: $P"
      if ! serwer strona-przywroc "$P"; then
        echo "poprzedniej wersji nie można przywrócić – wyłączam /pre/"
        serwer strona-przywroc brak
      fi
      exit 1
    fi
    echo "wdrożone do /pre/; bez hasła: 401" ;;

  wycofaj)
    P=${2:?podaj nazwę katalogu pre-… z ~/wydania}
    [[ "$P" =~ ^pre-[a-z]+-[0-9]{8}-[0-9]{6}$ ]] || { echo "nieprawidłowa nazwa"; exit 2; }
    serwer strona-przywroc "$P"
    KOD=$(kontrola_401)
    [ "$KOD" = 401 ] || { echo "UWAGA: bez hasła HTTP $KOD (oczekiwano 401)"; exit 1; }
    echo "bez hasła: 401" ;;

  wylacz)
    serwer strona-przywroc brak ;;

  aplikacja)
    ELEM=(src bin vendor composer.json composer.lock)
    for k in "${ELEM[@]}"; do [ -e "$BACKEND/$k" ] || { echo "brak $BACKEND/$k"; exit 2; }; done
    (cd "$BACKEND" && bez_dowiazan "${ELEM[@]}")
    N="aplikacja-nowa-$CZAS"
    (cd "$BACKEND" && find "${ELEM[@]}" -type f -print0 | sort -z | xargs -0 sha256sum) | sumy | wyslij_plik "$N.sha256"
    tar -czf - -C "$BACKEND" "${ELEM[@]}" | wyslij_plik "$N.tgz"
    serwer aplikacja "$N" "$PHP_CLI" ;;

  konfiguracja)
    CRON=false; [ "${2:-}" = cron ] && CRON=true
    F="konfiguracja-wzor-$CZAS.php"
    wyslij_plik "$F" < konfiguracja-pre.wzor.php
    serwer konfiguracja "$F" "$CRON" "$PHP_CLI" "$HOST" ;;

  cron-przelacz) serwer cron-przelacz "${2:?true lub false}" "$PHP_CLI" ;;
  cron-wlacz) serwer cron-wlacz "$PHP_CLI" ;;
  cron-wylacz) serwer cron-wylacz ;;
  status) serwer status "$PHP_CLI" ;;
  diagnoza) serwer diagnoza "$PHP_CLI" ;;
  diagnostyka-wlacz)
    F="kd-diagnostyka-$CZAS.php"
    wyslij_plik "$F" < kd-diagnostyka.php
    serwer diagnostyka-wlacz "$F" ;;
  diagnostyka-wylacz) serwer diagnostyka-wylacz ;;
  lista) serwer lista ;;
  *) sed -n '2,16p' "$0"; exit 2 ;;
esac
