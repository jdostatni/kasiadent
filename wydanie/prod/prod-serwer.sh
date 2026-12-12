#!/usr/bin/env bash
# PROJEKT części serwerowej wdrożenia produkcyjnego (wdroz-prod.sh dołącza przed nią ../pre/tryb.sh). Niezatwierdzony.
# Katalog domeny kasiadent.pl nie istnieje jeszcze na koncie – ścieżkę potwierdzić po dodaniu domeny.
# Nic nie jest usuwane: zastępowane wersje trafiają do ~/wydania. .well-known (certyfikat) przechodzi do nowej wersji.
set -euo pipefail
export LC_ALL=C
H=$(cd "$HOME" && pwd -P)
LIVE="$H/domains/kasiadent.pl/public_html"
W="$H/wydania"
CZAS=$(date +%Y%m%d-%H%M%S)-$$

stop() { echo "STOP: $*" >&2; exit 9; }
nazwa() { [[ "$1" =~ ^prod-[a-z]+-[0-9]{8}-[0-9]{6}-[0-9]+$ ]] || stop "nieprawidłowa nazwa: $1"; }

sprawdz_wydanie() {   # $1 katalog: wymagania produkcji i tryb
  local d=$1 h="$1/.htaccess" b
  [ -z "$(find "$d" -type l -print -quit)" ] || stop "dowiązania symboliczne"
  [ -f "$h" ] && grep -Fq 'www\.kasiadent\.pl' "$h" || stop ".htaccess bez przekierowania produkcyjnego"
  ! grep -Eq 'AuthType|X-Robots-Tag|Strict-Transport-Security' "$h" || stop ".htaccess środowiska testowego albo HSTS"
  [ -f "$d/sitemap.xml" ] && [ -f "$d/robots.txt" ] && [ -f "$d/index.html" ] || stop "niekompletne wydanie"
  ! grep -q 'name="robots" content="noindex' "$d/index.html" || stop "strona główna z noindex"
  if [ "${KD_TRYB_ZWERYFIKOWANY:-}" != pelny ]; then
    b=$(bledy_wykluczenia "$d")
    [ -z "$b" ] || stop "BLOKADA – obowiązuje tryb „Wykluczenie nazwiska” (D-303): $b"
  fi
}

podmien() {   # $1 katalog w ~/wydania, $2 etykieta dla zastępowanej wersji
  local P=brak
  [ ! -L "$LIVE" ] && [ ! -L "$W" ] || stop "dowiązanie symboliczne na ścieżce"
  find "$W/$1" -type d -exec chmod 755 {} +; find "$W/$1" -type f -exec chmod 644 {} +
  if [ -e "$LIVE" ]; then
    if [ -d "$LIVE/.well-known" ] && [ ! -e "$W/$1/.well-known" ]; then cp -a "$LIVE/.well-known" "$W/$1/"; fi
    P="prod-$2-$CZAS"; mv "$LIVE" "$W/$P"
  fi
  if ! mv "$W/$1" "$LIVE"; then [ "$P" = brak ] || mv "$W/$P" "$LIVE"; stop "zamiana nieudana – przywrócono poprzedni stan"; fi
  echo "zastapiona=$P"
}

case "${1:-}" in
  zamien)
    nazwa "$2"; [ -d "$W/$2" ] && [ -f "$W/$2.sha256" ] || stop "brak wydania $2"
    (cd "$W/$2" && sha256sum -c --quiet "$W/$2.sha256") || stop "sumy kontrolne niezgodne"
    [ "$(cd "$W/$2" && find . -type f | wc -l)" = "$(wc -l < "$W/$2.sha256")" ] || stop "pliki spoza manifestu"
    sprawdz_wydanie "$W/$2"; podmien "$2" poprzednie ;;
  przywroc)
    nazwa "$2"; [ -d "$W/$2" ] || stop "brak $2"
    sprawdz_wydanie "$W/$2"; podmien "$2" wycofane ;;
  lista) ls -l "$W" ;;
  *) stop "nieznane polecenie" ;;
esac
