#!/usr/bin/env bash
# Test hooka w nowym, tymczasowym repozytorium (niczego nie usuwa; wypisuje jego katalog).
hook="$(cd "$(dirname "$0")" && pwd)/pre-commit"
T=$(mktemp -d); cd "$T" || exit 1
git init -q .; git config user.email test@example.invalid; git config user.name test
mkdir hooki; cp "$hook" hooki/pre-commit; chmod +x hooki/pre-commit; git config core.hooksPath hooki
ok=0; zle=0
proba() { # $1 = przejdz|blok, $2 = ścieżka, $3 = wartość DOPUSC
  mkdir -p "$(dirname "$2")"; echo "x $RANDOM" > "$2"; git add -f -- "$2"
  if DOPUSC="$3" git commit -qm t >/dev/null 2>&1; then w=przejdz; else w=blok; git restore --staged -- "$2" 2>/dev/null || git rm -q --cached -- "$2"; fi
  if [ $w = "$1" ]; then ok=$((ok+1)); else zle=$((zle+1)); echo "BŁĄD: $2 oczekiwano $1, jest $w"; fi
}
proba przejdz README.md
proba przejdz docs/UTRZYMANIE.md
proba przejdz content/o-mnie_pl.md
proba przejdz wydanie/prod/skrypt.sh
proba przejdz assets/logo.svg
proba przejdz backend/.env.example
proba blok robocze/a.md
proba blok docs/robocze/b.txt
proba blok docs/PLAN_PAKIET_2_3.md
proba blok docs/references/plan-mapa.png
proba blok "docs/Zrzut ekranu ą.PNG"
proba blok backend/tests/atrapa-smtp.php
proba blok .env
proba blok klucz.pem
proba blok dane/limity.sqlite
proba blok sesja-publikacja-1.txt
proba blok raport-odbioru.html
proba przejdz docs/references/nowy.png docs/references/nowy.png
proba blok docs/references/inny.png docs/references/nowy.png
# zmiana pliku już śledzonego przechodzi
proba przejdz docs/references/nowy.png
# plik roboczy obok poprawnego zatrzymuje cały commit
echo y > dobry.md; echo y > plan-x.md; git add -- dobry.md plan-x.md
if git commit -qm t >/dev/null 2>&1; then zle=$((zle+1)); echo "BŁĄD: commit mieszany przeszedł"; else ok=$((ok+1)); fi
echo "zgodne: $ok, różnice: $zle (katalog testu: $T)"
[ $zle = 0 ]
