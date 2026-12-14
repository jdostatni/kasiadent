#!/usr/bin/env bash
# PROJEKT części serwerowej wdrożenia produkcyjnego (wdroz-prod.sh dołącza przed nią ../pre/tryb.sh). Niezatwierdzony.
# Katalog domeny kasiadent.pl nie istnieje jeszcze na koncie – ścieżkę potwierdzić po dodaniu domeny.
# Nic nie jest usuwane: zastępowane wersje trafiają do ~/wydania. .well-known (certyfikat) przechodzi do nowej wersji.
set -euo pipefail
export LC_ALL=C
H=$(cd "$HOME" && pwd -P)
D="$H/domains/kasiadent.pl"
LIVE="$D/public_html"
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

sciezki() {   # katalog domeny musi istnieć (skrypt go nie tworzy), bez dowiązań, na tym samym dysku co ~/wydania (zamiana = mv)
  [ -d "$D" ] || stop "brak katalogu domeny kasiadent.pl ($D) – dodaj domenę w panelu albo popraw ścieżkę w skrypcie"
  [ ! -L "$H/domains" ] && [ ! -L "$D" ] && [ ! -L "$LIVE" ] && [ ! -L "$W" ] || stop "dowiązanie symboliczne na ścieżce"
  [ ! -d "$W" ] || [ "$(stat -c %d "$W")" = "$(stat -c %d "$D")" ] || stop "~/wydania i katalog domeny na różnych dyskach – zamiana nie byłaby jednorazowa"
}

sumy() {   # $1 katalog: „suma  ./plik” bez .well-known (certyfikat zmienia się poza wdrożeniem)
  (cd "$1" && find . -type f ! -path './.well-known/*' -print0 | sort -z | xargs -0 -r sha256sum)
}

zgodne_sumy() {   # $1 katalog, $2 zapisane sumy: te same pliki i ta sama treść
  local a b
  a=$(sumy "$1" | sed -E 's/^([0-9a-f]{64}) [ *](\.\/)?/\1  /' | sort)
  b=$(sed -E 's/^([0-9a-f]{64}) [ *](\.\/)?/\1  /' "$2" | sort)
  [ "$a" = "$b" ]
}

po_przerwaniu() {   # błąd albo sygnał w trakcie zamiany: public_html nie może zniknąć
  [ ! -e "$LIVE" ] && [ "$KOPIA" != brak ] || return 0
  if mv "$W/$KOPIA" "$LIVE"; then echo "przywrócono poprzedni stan" >&2
  else echo "ALARM: brak public_html – kopia w ~/wydania/$KOPIA; przywróć poleceniem: wycofaj $KOPIA" >&2; fi
}

podmien() {   # $1 katalog w ~/wydania, $2 etykieta dla zastępowanej wersji
  local P=brak
  find "$W/$1" -type d -exec chmod 755 {} +; find "$W/$1" -type f -exec chmod 644 {} +
  if [ -e "$LIVE" ]; then
    if [ -d "$LIVE/.well-known" ] && [ ! -e "$W/$1/.well-known" ]; then cp -a "$LIVE/.well-known" "$W/$1/"; fi
    P="prod-$2-$CZAS"
    [ ! -e "$W/$P" ] && [ ! -e "$W/$P.sha256" ] || stop "kopia o tej nazwie już istnieje: $P"
    sumy "$LIVE" > "$W/$P.sha256" || stop "nie można zapisać sum kopii"
  fi
  KOPIA=$P
  trap po_przerwaniu EXIT
  trap 'exit 9' HUP INT TERM PIPE
  [ "$P" = brak ] || mv "$LIVE" "$W/$P"
  mv "$W/$1" "$LIVE" || stop "zamiana nieudana"
  trap - EXIT HUP INT TERM PIPE
  echo "zastapiona=$P"
}

case "${1:-}" in
  zamien)
    nazwa "$2"; [ -d "$W/$2" ] && [ -f "$W/$2.sha256" ] || stop "brak wydania $2"
    sciezki
    [ -d "$LIVE" ] || stop "brak public_html – prawdopodobnie przerwane wdrożenie; najpierw przywróć kopię: wycofaj prod-poprzednie-… (polecenie lista)"
    (cd "$W/$2" && sha256sum -c --quiet --strict "$W/$2.sha256") || stop "sumy kontrolne niezgodne"
    zgodne_sumy "$W/$2" "$W/$2.sha256" || stop "pliki spoza manifestu"
    sprawdz_wydanie "$W/$2"; podmien "$2" poprzednie ;;
  przywroc)
    nazwa "$2"; [ -d "$W/$2" ] && [ -f "$W/$2.sha256" ] || stop "brak $2 albo jej sum"
    sciezki
    zgodne_sumy "$W/$2" "$W/$2.sha256" || stop "sumy kontrolne kopii niezgodne – kopia zmieniona po zapisaniu"
    sprawdz_wydanie "$W/$2"; podmien "$2" wycofane ;;
  sumy)
    sciezki; [ -d "$LIVE" ] || stop "brak public_html"
    sumy "$LIVE"; (cd "$LIVE" && find . -type l | while read -r p; do printf '%064d  %s\n' 0 "$p"; done) ;;
  lista) ls -l "$W" ;;
  *) stop "nieznane polecenie" ;;
esac
