#!/usr/bin/env bash
# Funkcje wspólne skryptów wdrożeniowych: odczyt rejestru decyzji i strażnik kompletności stron O mnie (D-351).
# Tylko funkcje: wdroz-pre.sh i wdroz-prod.sh używają ich lokalnie przed wysyłką i dołączają do części serwerowej.
# Odpowiednik strażnika w Pythonie: wydanie/komplet_o_mnie.py.

wpis_zatwierdzony() {   # $1 DECISIONS.md, $2 D-NNN, $3 tytuł: dokładnie jeden wpis o tym numerze, z tym tytułem i „Status: Zatwierdzona”
  sed 's/\r$//' "$1" 2>/dev/null | awk -v numer="### $2 " -v tytul="### $2 – $3" '
    /^##/ { w = 0 }
    index($0, numer) == 1 { n++; if ($0 == tytul) w = 1 }
    w && /^- \*\*Status:\*\*/ { s++; if ($0 == "- **Status:** Zatwierdzona") z++ }
    END { exit !(n == 1 && s == 1 && z == 1) }'
}

zgoda_na_wydanie() {   # $1 DECISIONS.md, $2 suma manifestu; wypisuje D-NNN albo odmawia (kod 1)
  # Liczy się wyłącznie NAJNOWSZY wpis publikacji (bez cofania się do starszych): dokładny tytuł, zatwierdzony
  # i jedyna zapisana w nim suma SHA-256 równa sumie publikowanego wydania.
  local d s
  d=$(sed -n 's/\r$//; s/^### \(D-[0-9]*\) – Hostido produkcja: publikacja.*/\1/p' "$1" 2>/dev/null | tail -n 1)
  [ -n "$d" ] && wpis_zatwierdzony "$1" "$d" 'Hostido produkcja: publikacja' || return 1
  s=$(sed 's/\r$//' "$1" | awk -v n="### $d " '/^##/ { w = index($0, n) == 1 } w' | grep -oiwE '[0-9a-f]{64}' | tr 'A-F' 'a-f' | sort -u)
  [ -n "$s" ] && [ "$s" = "$(printf '%s' "$2" | tr 'A-F' 'a-f')" ] || return 1
  echo "$d"
}

bledy_o_mnie() {   # $1 katalog strony; wypisuje powody blokady (nic = obie strony O mnie pełne i indeksowane)
  local d=$1 r u z
  for r in o-mnie.html:o-mnie en/about.html:en/about; do
    u=${r#*:}; r=${r%%:*}
    if [ ! -f "$d/$r" ]; then echo "brak $r;"; continue; fi
    if grep -Fq '<meta name="robots" content="noindex' "$d/$r"; then echo "$r z noindex;"; fi
    grep -Fq 'rel="canonical"' "$d/$r" || echo "$r bez canonical;"
    grep -Fq 'Dostatni' "$d/$r" || echo "$r bez biogramu (nazwisko);"
    grep -Fq 'o-mnie-zdjecia/' "$d/$r" || echo "$r bez fotografii;"
    grep -Fq 'assets/css/o-mnie.css' "$d/$r" || echo "$r bez o-mnie.css;"
    grep -Fq 'assets/js/galeria.js' "$d/$r" || echo "$r bez galeria.js;"
    for z in $(grep -oE '(o-mnie-zdjecia/[^" ,?#]+|assets/(css/o-mnie\.css|js/galeria\.js))' "$d/$r" | sort -u); do
      [ -f "$d/$z" ] || echo "$r: brak $z;"
    done
    grep -Fq "<loc>https://www.kasiadent.pl/$u</loc>" "$d/sitemap.xml" 2>/dev/null || echo "sitemap.xml bez /$u;"
  done
  return 0
}
