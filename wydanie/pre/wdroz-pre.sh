#!/usr/bin/env bash
# Środowisko przedprodukcyjne /pre/ na Hostido (docs/PLAN_PREPRODUKCJA_HOSTIDO.md). Git Bash; klucz SSH w agencie (ładuje właściciel).
#   bash wdroz-pre.sh rozpoznanie                odczyt konfiguracji serwera (bez zapisu)
#   bash wdroz-pre.sh strona KATALOG [--bez-php] wariant z przedprodukcja.py: wysyłka poza public_html, sumy, zamiana katalogów
#   bash wdroz-pre.sh aplikacja                  kod backendu (src, bin, vendor) do ~/kasiadent-pre; config/ i dane/ zostają
#   bash wdroz-pre.sh konfiguracja [cron]        config/konfiguracja.php ze wzoru (klucz losowany na serwerze, 0600); bez nadpisywania
#   bash wdroz-pre.sh cron-wlacz | cron-wylacz   wpis crona czyszczenia (co minutę); wyłączenie zachowuje kopię crontaba
#   bash wdroz-pre.sh status                     bin/czyszczenie.php --status
#   bash wdroz-pre.sh lista | wycofaj NAZWA      poprzednie wersje / przywrócenie wersji z ~/wydania
# Niczego nie usuwa: zastępowane wersje trafiają do ~/wydania/ (poza public_html). Haseł nie odczytuje ani nie zmienia.
# Katalog /test/ nie jest używany.
set -euo pipefail
cd "$(dirname "$0")"
SSH=/c/Windows/System32/OpenSSH/ssh.exe
[ -x "$SSH" ] || SSH=ssh
zdalnie() { "$SSH" -o BatchMode=yes -o ConnectTimeout=30 hostido "$@"; }
DOM='$HOME/domains/host126812.xce.pl/public_html'
LIVE="$DOM/pre"
APP='$HOME/kasiadent-pre'
HTPASSWD='$HOME/.htpasswd-kasiadent-pre'
ADRES=https://host126812.xce.pl/pre/
PHP_CLI=${KD_PHP_CLI:-php}
CZAS=$(date +%Y%m%d-%H%M%S)
BACKEND=../../backend
CRON_LINIA="* * * * * $PHP_CLI \$HOME/kasiadent-pre/bin/czyszczenie.php >/dev/null 2>&1 # kasiadent-pre"

kontrola() {
  local kod
  kod=$(curl -sS -o /dev/null -w '%{http_code}' --max-time 30 "$ADRES")
  [ "$kod" = 401 ] || { echo "UWAGA: bez logowania HTTP $kod (oczekiwano 401)"; exit 1; }
  echo "bez logowania: 401"
}

case "${1:-}" in
  rozpoznanie)
    zdalnie 'set +e; echo "== php (cli)"; command -v php; php -v | head -1; php -m | grep -iE "^(pdo_sqlite|sqlite3|mbstring|openssl|ctype|filter|hash)$" | tr "\n" " "; echo
      echo "== inne php"; ls -d /opt/alt/php8*/usr/bin/php /usr/local/bin/php* /usr/bin/php* 2>/dev/null | tr "\n" " "; echo
      echo "== ini"; php -r "echo \"open_basedir=\", ini_get(\"open_basedir\"), \" disable_functions=\", ini_get(\"disable_functions\"), PHP_EOL;"
      echo "== cron"; crontab -l 2>&1 | grep -v "^#" | sed "s/[^ ]*@[^ ]*/<adres>/g" | head; echo "== katalogi"; ls -ld ~ ~/domains/host126812.xce.pl/public_html ~/domains/host126812.xce.pl/public_html/* ~/wydania ~/kasiadent-pre 2>&1 | cut -c1-120
      echo "== htpasswd pre"; test -s ~/.htpasswd-kasiadent-pre && echo jest || echo brak; echo "== miejsce"; df -h ~ 2>/dev/null | tail -1; quota -s 2>/dev/null | tail -2; echo "== umask"; umask' ;;
  strona)
    W=${2:?podaj katalog wariantu z przedprodukcja.py}
    [ -f "$W/pre/.htaccess" ] && [ -f "$W/manifest.sha256" ] && grep -q '^AuthType Basic' "$W/pre/.htaccess" && grep -q 'X-Robots-Tag "noindex' "$W/pre/.htaccess" \
      || { echo "to nie jest wariant /pre/ z hasłem i noindex: $W"; exit 2; }
    zdalnie "test -s $HTPASSWD" || { echo "brak pliku haseł ~/.htpasswd-kasiadent-pre – najpierw hasło (właściciel)"; exit 2; }
    WYKL=(); FILTR='^$'
    if [ "${3:-}" = --bez-php ]; then WYKL=(--exclude='*.php'); FILTR=' [^ ]*\.php$'; fi
    N="pre-nowe-$CZAS"
    zdalnie "mkdir -p \$HOME/wydania && chmod 700 \$HOME/wydania && mkdir -m 755 \$HOME/wydania/$N"
    tar -czf - -C "$W/pre" "${WYKL[@]}" . | zdalnie "tar -xzf - -C \$HOME/wydania/$N --no-same-permissions"
    zdalnie "cd \$HOME/wydania/$N && find . -type d -exec chmod 755 {} + && find . -type f -exec chmod 644 {} +"
    grep -v "$FILTR" "$W/manifest.sha256" | zdalnie "cd \$HOME/wydania/$N && sha256sum -c --quiet -"
    echo "sumy zgodne ($(grep -vc "$FILTR" "$W/manifest.sha256") plików)"
    zdalnie "set -e; if [ -e $LIVE ]; then mv $LIVE \$HOME/wydania/pre-poprzednie-$CZAS; fi; mv \$HOME/wydania/$N $LIVE"
    echo "wdrożone do /pre/"
    kontrola ;;
  aplikacja)
    for k in src bin vendor composer.json composer.lock; do [ -e "$BACKEND/$k" ] || { echo "brak $BACKEND/$k"; exit 2; }; done
    N="aplikacja-nowa-$CZAS"
    zdalnie "set -e; mkdir -p \$HOME/wydania && chmod 700 \$HOME/wydania; mkdir -m 700 \$HOME/wydania/$N; mkdir -p -m 700 $APP $APP/config $APP/dane $APP/dane/dziennik"
    tar -czf - -C "$BACKEND" src bin vendor composer.json composer.lock | zdalnie "tar -xzf - -C \$HOME/wydania/$N --no-same-permissions"
    zdalnie "set -e; cd \$HOME/wydania/$N; find . -type d -exec chmod 700 {} +; find . -type f -exec chmod 600 {} +
      mkdir -m 700 \$HOME/wydania/aplikacja-poprzednia-$CZAS
      for k in src bin vendor composer.json composer.lock; do if [ -e $APP/\$k ]; then mv $APP/\$k \$HOME/wydania/aplikacja-poprzednia-$CZAS/; fi; mv \$k $APP/; done
      $PHP_CLI -l $APP/bin/czyszczenie.php >/dev/null && echo 'aplikacja: kod wgrany, składnia OK'" ;;
  konfiguracja)
    CRON=false; [ "${2:-}" = cron ] && CRON=true
    zdalnie "test ! -e $APP/config/konfiguracja.php" || { echo "konfiguracja już istnieje – bez nadpisywania"; exit 2; }
    sed -e "s#__KORZEN__#/home/host126812/kasiadent-pre#g" -e "s#__PUBLICZNY__#/home/host126812/domains/host126812.xce.pl/public_html#" \
        -e "s#__HOST__#host126812.xce.pl#" -e "s#__CRON__#$CRON#" konfiguracja-pre.wzor.php \
      | zdalnie "set -e; umask 077; cat > $APP/config/konfiguracja.nowa; \
          $PHP_CLI -r '\$p=\$argv[1]; \$t=file_get_contents(\$p); \$k=base64_encode(random_bytes(48)); file_put_contents(\$p, str_replace(\"__KLUCZ__\", \$k, \$t));' $APP/config/konfiguracja.nowa; \
          ! grep -q __KLUCZ__ $APP/config/konfiguracja.nowa; chmod 600 $APP/config/konfiguracja.nowa; mv $APP/config/konfiguracja.nowa $APP/config/konfiguracja.php; echo 'konfiguracja utworzona (0600, klucz nie był wypisywany)'" ;;
  cron-przelacz)
    # zmiana cron_wymagany w istniejącej konfiguracji (bez odczytu klucza); kopia poprzedniej wersji w ~/wydania
    W=${2:?true lub false}; [[ "$W" =~ ^(true|false)$ ]] || exit 2
    zdalnie "set -e; umask 077; cp -p $APP/config/konfiguracja.php \$HOME/wydania/konfiguracja-pre-$CZAS.php; sed -i \"s/'cron_wymagany' => [a-z]*,/'cron_wymagany' => $W,/\" $APP/config/konfiguracja.php; grep -c \"'cron_wymagany' => $W,\" $APP/config/konfiguracja.php" ;;
  cron-wlacz)
    zdalnie "set -e; (crontab -l 2>/dev/null || true) > \$HOME/wydania/crontab-$CZAS.txt; chmod 600 \$HOME/wydania/crontab-$CZAS.txt
      if grep -q '# kasiadent-pre\$' \$HOME/wydania/crontab-$CZAS.txt; then echo 'wpis już istnieje'; else { cat \$HOME/wydania/crontab-$CZAS.txt; echo '$CRON_LINIA'; } | crontab -; echo 'cron włączony'; fi" ;;
  cron-wylacz)
    zdalnie "set -e; crontab -l > \$HOME/wydania/crontab-$CZAS.txt; chmod 600 \$HOME/wydania/crontab-$CZAS.txt; grep -v '# kasiadent-pre\$' \$HOME/wydania/crontab-$CZAS.txt | crontab -; echo 'cron wyłączony (kopia: ~/wydania/crontab-$CZAS.txt)'" ;;
  status)
    zdalnie "$PHP_CLI $APP/bin/czyszczenie.php --status; echo kod \$?" ;;
  lista)
    zdalnie 'ls -l $HOME/wydania' ;;
  wycofaj)
    P=${2:?podaj nazwę katalogu z ~/wydania}
    [[ "$P" =~ ^pre-[A-Za-z0-9-]+$ ]] || { echo "nieprawidłowa nazwa (oczekiwano pre-…)"; exit 2; }
    zdalnie "set -e; test -f \$HOME/wydania/$P/.htaccess; grep -q '^AuthType Basic' \$HOME/wydania/$P/.htaccess; mv $LIVE \$HOME/wydania/pre-wycofane-$CZAS; mv \$HOME/wydania/$P $LIVE"
    echo "przywrócono $P"
    kontrola ;;
  *)
    sed -n '2,11p' "$0"; exit 2 ;;
esac
