#!/usr/bin/env bash
# PROJEKT wdrożenia produkcyjnego – NIEZATWIERDZONY, działa wyłącznie na atrapie serwera (KD_PROD_LOKALNIE).
# Połączenie z prawdziwym serwerem jest celowo niezaimplementowane; dodaje się je osobnym PR po zgodzie właściciela.
#   bash wdroz-prod.sh strona KATALOG_WYDANIA SUMA   wydanie z wykluczenie_nazwiska.py buduj (public_html + manifest.sha256);
#                                                    SUMA = SHA-256 pliku manifest.sha256 wydania zatwierdzonego przez właściciela
#   bash wdroz-prod.sh porownaj KATALOG_WYDANIA      tylko odczyt: pliki na serwerze (sumy) wobec manifestu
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
normalny() { tr -d '\r' | sed -E 's/^([0-9a-f]{64}) [ *](\.\/)?/\1  /'; }   # wiersze „suma  ścieżka”
wydanie() {   # $1 katalog wydania: poprawny manifest, zgodne sumy i identyczna pełna lista plików
  [ -f "$1/manifest.sha256" ] && [ -f "$1/public_html/.htaccess" ] || { echo "to nie jest katalog wydania: $1"; exit 2; }
  [ -z "$(find "$1/public_html" -type l -print -quit)" ] || { echo "STOP: dowiązania symboliczne"; exit 2; }
  (cd "$1/public_html" && tr -d '\r' < ../manifest.sha256 | sha256sum -c --quiet --strict -) || { echo "STOP: wydanie niezgodne z manifestem"; exit 2; }
  [ "$(cd "$1/public_html" && find . -type f | sed 's#^\./##' | LC_ALL=C sort)" = "$(normalny < "$1/manifest.sha256" | cut -c67- | LC_ALL=C sort)" ] \
    || { echo "STOP: lista plików różni się od manifestu (plik spoza manifestu, brakujący albo powtórzony wiersz)"; exit 2; }
}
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
    wydanie "$W"
    S=$(printf '%s' "${3:-}" | tr 'A-F' 'a-f')
    [ "$S" = "$(sha256sum "$W/manifest.sha256" | cut -c1-64)" ] || { echo "STOP: brak albo niezgodna suma zatwierdzonego manifestu – to nie jest zatwierdzone wydanie"; exit 2; }
    if [ "$TRYB" != pelny ]; then
      B=$(bledy_wykluczenia "$W/public_html")
      [ -z "$B" ] || { echo "STOP: BLOKADA – obowiązuje tryb „Wykluczenie nazwiska” (D-303):"; echo "$B"; exit 2; }
    fi
    # przed zmianą: adres kontroli musi odpowiadać (dowolny kod HTTP) – inaczej po podmianie nie byłoby czego sprawdzić ani dokąd wrócić
    curl -sS -o /dev/null --max-time 30 "$ADRES/" 2>/dev/null || { echo "STOP: adres kontroli nie odpowiada (DNS, certyfikat albo serwer) – nic nie zmieniono"; exit 2; }
    N="prod-nowe-$CZAS"
    zdalnie "umask 077; mkdir -p \"\$HOME/wydania\" && mkdir \"\$HOME/wydania/$N\""
    tar -czf - -C "$W/public_html" . | zdalnie "tar -xzf - -C \"\$HOME/wydania/$N\""
    tr -d '\r' < "$W/manifest.sha256" | sed -E 's/^([0-9a-f]{64}) \*/\1  /' | zdalnie "cat > \"\$HOME/wydania/$N.sha256\""
    WYNIK=$(serwer zamien "$N"); echo "$WYNIK"
    P=${WYNIK##*zastapiona=}
    if ! kontrola_po; then
      echo "AWARIA: kontrola po podmianie – wycofanie do: $P"
      if serwer przywroc "$P"; then exit 1; fi
      echo "ALARM: nie przywrócono poprzedniej wersji ($P; powód wyżej) – zostaje nowe wydanie (zgodne z trybem); wymagana decyzja właściciela"
      exit 4
    fi
    echo "wdrożone (atrapa); poprzednia: $P" ;;
  wycofaj)
    P=${2:?podaj nazwę katalogu prod-… z ~/wydania}
    serwer przywroc "$P"; kontrola_po ;;
  porownaj)
    W=${2:?podaj katalog wydania}; wydanie "$W"
    Z=$(serwer sumy)
    R=$(awk 'NR == FNR { m[substr($0, 67)] = substr($0, 1, 64); next }
             { p = substr($0, 67); if (!(p in m)) print "nadmiarowy: " p; else { if (m[p] != substr($0, 1, 64)) print "zmieniony: " p; delete m[p] } }
             END { for (p in m) print "brakujący: " p }' <(normalny < "$W/manifest.sha256") <(printf '%s\n' "$Z" | normalny))
    [ -z "$R" ] || { echo "$R"; echo "RÓŻNICE między serwerem a wydaniem"; exit 1; }
    echo "ZGODNE: pliki na serwerze = wydanie (bez .well-known)" ;;
  lista) serwer lista ;;
  *) sed -n '2,13p' "$0"; exit 2 ;;
esac
