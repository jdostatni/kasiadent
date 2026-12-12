#!/usr/bin/env bash
# PROJEKT wdrożenia produkcyjnego – NIEZATWIERDZONY, działa wyłącznie na atrapie serwera (KD_PROD_LOKALNIE).
# Połączenie z prawdziwym serwerem jest celowo niezaimplementowane; dodaje się je osobnym PR po zgodzie właściciela.
#   bash wdroz-prod.sh strona KATALOG_WYDANIA   wydanie z wykluczenie_nazwiska.py buduj (public_html + manifest.sha256)
#   bash wdroz-prod.sh wycofaj NAZWA            przywrócenie ~/wydania/NAZWA
#   bash wdroz-prod.sh lista
# Blokada trybu (D-303) przed wysyłką oraz na serwerze przed podmianą i przywróceniem (../pre/tryb.sh). Niczego nie usuwa.
# Zmienne: KD_PROD_LOKALNIE (katalog domowy atrapy), KD_PROD_ADRES (adres kontroli), KD_PROD_TRYB, KD_PROD_REJESTR.
# Kody: 1 błąd (przywrócono poprzednią), 2 blokada lub złe wydanie, 3 brak zgody, 4 kontrola po podmianie nieudana, a poprzedniej nie wolno przywrócić.
set -euo pipefail
cd "$(dirname "$0")"
[ -n "${KD_PROD_LOKALNIE:-}" ] || { echo "STOP: wdrożenie produkcyjne nie jest zatwierdzone – skrypt działa tylko na atrapie (KD_PROD_LOKALNIE)."; exit 3; }
[ -d "$KD_PROD_LOKALNIE" ] || { echo "brak katalogu atrapy"; exit 3; }
. ../pre/tryb.sh
TRYB=$(tryb_wydania "${KD_PROD_TRYB:-../tryb-wydania.txt}" "${KD_PROD_REJESTR:-../../docs/DECISIONS.md}")
ADRES=${KD_PROD_ADRES:?adres kontroli atrapy}
CZAS=$(date +%Y%m%d-%H%M%S)-$$

zdalnie() { HOME="$KD_PROD_LOKALNIE" bash -c "$*"; }
serwer() {
  local a; for a in "$@"; do [[ "$a" =~ ^[A-Za-z0-9.-]+$ ]] || { echo "niedozwolony argument: $a"; exit 2; }; done
  { echo "KD_TRYB_ZWERYFIKOWANY=$TRYB"; cat ../pre/tryb.sh prod-serwer.sh; } | tr -d '\r' | zdalnie "bash -s -- $*"
}
kod() { curl -sS -o /dev/null -w '%{http_code}' --max-time 30 "$1" 2>/dev/null || true; }
kontrola_po() {   # strona główna i obie strony O mnie odpowiadają; w trybie wykluczenia strony O mnie mają noindex
  local u t
  [ "$(kod "$ADRES/")" = 200 ] || { echo "strona główna nie odpowiada 200"; return 1; }
  for u in o-mnie en/about; do
    t=$(curl -sS --fail --max-time 30 "$ADRES/$u" 2>/dev/null) || { echo "/$u nie odpowiada 200"; return 1; }
    if [ "$TRYB" != pelny ]; then case "$t" in *'content="noindex, follow"'*) ;; *) echo "/$u bez noindex"; return 1 ;; esac; fi
  done
}

case "${1:-}" in
  strona)
    W=${2:?podaj katalog wydania}
    [ -f "$W/manifest.sha256" ] && [ -f "$W/public_html/.htaccess" ] || { echo "to nie jest katalog wydania: $W"; exit 2; }
    [ -z "$(find "$W/public_html" -type l -print -quit)" ] || { echo "STOP: dowiązania symboliczne"; exit 2; }
    (cd "$W/public_html" && tr -d '\r' < ../manifest.sha256 | sha256sum -c --quiet -) || { echo "STOP: wydanie niezgodne z manifestem"; exit 2; }
    [ "$(cd "$W/public_html" && find . -type f | wc -l)" = "$(wc -l < "$W/manifest.sha256")" ] || { echo "STOP: pliki spoza manifestu"; exit 2; }
    if [ "$TRYB" != pelny ]; then
      B=$(bledy_wykluczenia "$W/public_html")
      [ -z "$B" ] || { echo "STOP: BLOKADA – obowiązuje tryb „Wykluczenie nazwiska” (D-303):"; echo "$B"; exit 2; }
    fi
    N="prod-nowe-$CZAS"
    zdalnie "umask 077; mkdir -p \"\$HOME/wydania\" && mkdir \"\$HOME/wydania/$N\""
    tar -czf - -C "$W/public_html" . | zdalnie "tar -xzf - -C \"\$HOME/wydania/$N\""
    tr -d '\r' < "$W/manifest.sha256" | sed -E 's/^([0-9a-f]{64}) \*/\1  /' | zdalnie "cat > \"\$HOME/wydania/$N.sha256\""
    WYNIK=$(serwer zamien "$N"); echo "$WYNIK"
    P=${WYNIK##*zastapiona=}
    if ! kontrola_po; then
      echo "AWARIA: kontrola po podmianie – wycofanie do: $P"
      if serwer przywroc "$P"; then exit 1; fi
      echo "ALARM: poprzedniej wersji nie wolno przywrócić – zostaje nowe wydanie (zgodne z trybem); wymagana decyzja właściciela"
      exit 4
    fi
    echo "wdrożone (atrapa); poprzednia: $P" ;;
  wycofaj)
    P=${2:?podaj nazwę katalogu prod-… z ~/wydania}
    serwer przywroc "$P"; kontrola_po ;;
  lista) serwer lista ;;
  *) sed -n '2,11p' "$0"; exit 2 ;;
esac
