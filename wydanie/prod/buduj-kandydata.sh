#!/usr/bin/env bash
# Budowa kandydata wydania produkcyjnego PL + EN w NOWYM katalogu. Nic nie wysyła i nie zmienia źródeł.
#   bash wydanie/prod/buduj-kandydata.sh RRRR-MM-DD
# Data trafia do datePublished tylko tam, gdzie w źródle jest "" (w kopii roboczej); wpisane daty zostają.
# Potrzebne obok repozytorium: kasiadent-podstrony-raport (generator), kasiadent-zrodla-witryny, kasiadent-narzedzia
# (venv-pillow). Obraz udostępniania: kasiadent-zrodla-witryny/assets/img/og-kasiadent.jpg.
set -euo pipefail
DATA=${1:?podaj datę publikacji artykułów: RRRR-MM-DD}
[[ "$DATA" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] || { echo "STOP: data w formacie RRRR-MM-DD"; exit 2; }
REPO=$(cd "$(dirname "$0")/../.." && pwd); B=$(dirname "$REPO")
R="$B/kasiadent-podstrony-raport"; PROTO="$B/kasiadent-zrodla-witryny"
PYV="$B/kasiadent-narzedzia/venv-pillow/Scripts/python.exe"
OG="$PROTO/assets/img/og-kasiadent.jpg"
for x in "$R/narzedzia/buduj-witryne-produkcja.py" "$PROTO" "$PYV" "$OG"; do [ -e "$x" ] || { echo "STOP: brak $x"; exit 2; }; done
K="$B/kasiadent-witryna/kandydat-publikacja-$DATA-$(date +%H%M%S)"; S="$K/zrodla"
[ ! -e "$K" ] || { echo "STOP: katalog już istnieje: $K"; exit 2; }
export PYTHONIOENCODING=utf-8
w() { if command -v cygpath >/dev/null; then cygpath -m "$1"; else echo "$1"; fi; }

mkdir -p "$S/kasiadent" "$S/kasiadent-podstrony-raport" "$S/kasiadent-witryna"
(cd "$REPO" && tar --exclude=.git -cf - .) | tar -xf - -C "$S/kasiadent"
cp -a "$PROTO" "$S/"
cp -a "$R/narzedzia" "$R/index.html" "$R/assets" "$S/kasiadent-podstrony-raport/"
for f in "$S"/kasiadent/content/blog-*.md; do sed -i "s/^datePublished: \"\"/datePublished: \"$DATA\"/" "$f"; done
(cd "$S/kasiadent-podstrony-raport/narzedzia" && python -I buduj-witryne-produkcja.py --en --modul-formularza --obraz-og "$(w "$OG")" | tail -1)
G=$(ls -d "$S"/kasiadent-witryna/produkcja-*)
cd "$REPO"
"$PYV" wydanie/optymalizuj.py "$(w "$G/public_html")" "$(w "$K/wydanie")" | tail -1
# D-351: wydanie bez pełnych stron O mnie nie powstaje; kontrola obejmuje też całe wydanie (mapa, sitemap, dane lekarza)
python -I wydanie/komplet_o_mnie.py "$(w "$K/wydanie/public_html")"
python -B wydanie/kontrola_wydania.py "$(w "$K/wydanie/public_html")" | tail -3
(cd "$K/wydanie/public_html" && tr -d '\r' < ../manifest.sha256 | sha256sum -c --quiet --strict -)
echo "KATALOG $(w "$K/wydanie")"
echo "SUMA $(sha256sum "$K/wydanie/manifest.sha256" | cut -c1-64)"
