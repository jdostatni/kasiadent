#!/usr/bin/env bash
# Blokada publikacji pełnych stron O mnie w trybie „Wykluczenie nazwiska” (D-303). Tylko funkcje: wdroz-pre.sh używa ich lokalnie
# przed wysyłką i dołącza do pre-serwer.sh na serwerze. Odpowiednik w Pythonie: wydanie/wykluczenie_nazwiska.py.

wpis_zatwierdzony() {   # $1 DECISIONS.md, $2 D-NNN, $3 tytuł: dokładnie jeden wpis o tym numerze, z tym tytułem i „Status: Zatwierdzona”
  sed 's/\r$//' "$1" 2>/dev/null | awk -v numer="### $2 " -v tytul="### $2 – $3" '
    /^##/ { w = 0 }
    index($0, numer) == 1 { n++; if ($0 == tytul) w = 1 }
    w && /^- \*\*Status:\*\*/ { s++; if ($0 == "- **Status:** Zatwierdzona") z++ }
    END { exit !(n == 1 && s == 1 && z == 1) }'
}

tryb_wydania() {   # $1 tryb-wydania.txt, $2 DECISIONS.md; wypisuje „pelny” albo „wykluczenie” (każda wątpliwość = wykluczenie)
  local w
  w=$(sed -E 's/\r$//; /^[[:space:]]*(#|$)/d' "$1" 2>/dev/null) || w=""
  if [[ "$w" =~ ^pelny\ (D-[0-9]+)$ ]] \
    && wpis_zatwierdzony "$2" "${BASH_REMATCH[1]}" 'Zakończenie trybu „Wykluczenie nazwiska”'; then
    echo pelny
  else
    echo wykluczenie
  fi
}

bledy_wykluczenia() {   # $1 katalog strony; wypisuje powody blokady (nic = zgodny z trybem)
  local d=$1 r z kod=0 wzor='dostatni|katarzyn' strony=(o-mnie.html) polityki=(polityka-prywatnosci.html)
  if [ -e "$d/en" ]; then strony+=(en/about.html); polityki+=(en/privacy-policy.html); fi
  for r in "${strony[@]}"; do
    if [ ! -f "$d/$r" ]; then echo "brak $r;"; continue; fi
    grep -Fq '<meta name="robots" content="noindex, follow">' "$d/$r" || echo "$r bez noindex;"
    if grep -Eq 'rel="canonical"|property="og:|ld\+json|rel="alternate"|o-mnie-zdjecia|o-mnie\.css' "$d/$r"; then echo "$r to pełna strona;"; fi
  done
  for r in "${polityki[@]}"; do
    grep -Eiq "$wzor" "$d/$r" 2>/dev/null || echo "$r bez tożsamości administratora;"
  done
  if [ ! -f "$d/sitemap.xml" ] || grep -Eq '/(o-mnie|en/about)</loc>' "$d/sitemap.xml"; then echo "sitemap.xml: brak albo zawiera strony O mnie;"; fi
  if [ -n "$(find "$d" -iname '*o-mnie-zdjecia*' -print -quit)" ]; then echo "fotografie O mnie w wydaniu;"; fi
  z=$(cd "$d" && grep -rlaiE "$wzor" .) || kod=$?
  [ "$kod" -le 1 ] || echo "błąd odczytu plików;"
  z=$(printf '%s\n' "$z"; cd "$d" && find . | grep -iE "$wzor" || true)
  while IFS= read -r r; do
    r=${r#./}
    case " ${polityki[*]} " in *" $r "*) ;; *) [ -z "$r" ] || echo "nazwisko lub imię: $r;" ;; esac
  done <<< "$z"
  return 0
}
