#!/usr/bin/env bash
# Wdrożenie produkcyjne kasiadent.pl na Hostido. Połączenie z prawdziwym serwerem jest ZABLOKOWANE, dopóki właściciel nie dopisze
# zgody w autoryzacja.txt (zakresy: odczyt, serwer, wiadomosci, publikacja, sonda). Git Bash; klucz SSH w agencie Windows (ładuje właściciel).
# Odczyt:
#   rozpoznanie                              stan konta: domena, dowiązania, public_html (z odciskiem), PHP, cron (bez zapisu)
#   porownaj KATALOG_WYDANIA                 pliki na serwerze (sumy) wobec manifestu
#   status                                   cron, baza, konfiguracja, uprawnienia, pliki prywatne w public_html (bez danych osobowych)
#   lista                                    wersje i kopie w ~/wydania
#   php-web                                  ustawienia PHP strony dla domeny (open_basedir, izolacja), jeśli konto może je czytać
#   porownaj-aplikacja                       kod formularza na serwerze (sumy, uprawnienia) wobec backend/
#   tls-sprawdz ADRES NAZWA:PORT…            certyfikaty widziane z serwera (443, 465, 587) – bez logowania i bez wysyłania
# Serwer (bez zmiany publicznej strony):
#   aplikacja | aplikacja-przywroc NAZWA     kod formularza do ~/domains/kasiadent.pl (poza public_html); poprzedni zostaje w ~/wydania
#   kopia                                    kopia konfiguracji i crontaba do ~/wydania (bazy limitów nie kopiujemy – D-278)
# Sonda (zakres „sonda”, przed publikacją):
#   sonda-php                                chwilowy plik w public_html: open_basedir i dostęp PHP strony do zaplecza; potem wynoszony
# Wiadomości:
#   konfiguracja HOST PORT ssl|tls UZYTKOWNIK NADAWCA   config/konfiguracja.php; hasło SMTP wpisuje właściciel w ukrytym polu
#   konfiguracja-wycofaj | konfiguracja-przywroc NAZWA  wyłączenie formularza (503) / przywrócenie
#   inicjuj [po-utracie]                     jednorazowe utworzenie bazy limitów
#   cron-wlacz | cron-wylacz                 wpis „# kasiadent-prod” (inne wpisy bez zmian)
#   smtp-sprawdz                             połączenie TLS i logowanie SMTP z konfiguracji – niczego nie wysyła
#   sekrety                                  pliki na koncie z wpisem hasła: ścieżka i ocena, nigdy wartość
#   kopie                                    kompletność kopii public_html i prawa bieżącej strony
#   dkim                                     publiczny klucz DKIM, którym serwer podpisuje pocztę
#   formularz-odrzucenia                     zabezpieczenia formularza na serwerze (5 złych żądań, transport zablokowany)
#   formularz-proba [pl|en]                  JEDNA fikcyjna wiadomość tą samą drogą co formularz; uruchamia właściciel, słowo WYSLIJ
# Publikacja:
#   strona KATALOG_WYDANIA SUMA ODCISK [przed-dns]   SUMA = SHA-256 manifest.sha256 zatwierdzonego wydania; ODCISK = stan_public_html z rozpoznania.
#                                            Domyślnie adres musi już wskazywać serwer Hostido (z ważnym certyfikatem); „przed-dns” publikuje na serwer
#                                            przed zmianą DNS i sprawdza go pod adresem serwera (certyfikat jeszcze niewymagany).
#   wycofaj NAZWA                            przywrócenie ~/wydania/NAZWA
# Strażnik kompletności stron O mnie (D-351) przed wysyłką oraz na serwerze (../pre/komplet.sh). Niczego nie usuwa.
# Próba lokalna (test-wdroz-prod.sh, test-aplikacja-prod.sh): KD_PROD_LOKALNIE=<katalog domowy atrapy> – bez SSH i bez zgód;
# tylko wtedy działają KD_PROD_ADRES i KD_PROD_REJESTR. KD_PHP_CLI: PHP CLI na serwerze (domyślnie PHP 8.3 Hostido).
# Kody: 1 błąd (przywrócono poprzednią), 2 błędne dane / blokada / złe wydanie, 3 brak zgody, 4 kontrola po podmianie nieudana,
# a poprzedniej nie wolno przywrócić, 9 odmowa na serwerze.
set -euo pipefail
cd "$(dirname "$0")"
. ../pre/komplet.sh

zgody() {   # $1 autoryzacja.txt, $2 DECISIONS.md; wypisuje przyznane zakresy (każda wątpliwość = brak zgody)
  local w z d reszta
  w=$(sed -E 's/\r$//; /^[[:space:]]*(#|$)/d' "$1" 2>/dev/null) || return 0
  while read -r z d reszta; do
    [[ "$z" =~ ^(odczyt|serwer|wiadomosci|publikacja|sonda)$ && "$d" =~ ^D-[0-9]+$ && -z "$reszta" ]] || continue
    if wpis_zatwierdzony "$2" "$d" "Hostido produkcja: $z"; then echo "$z"; fi
  done <<< "$w"
}

uzycie() { sed -n '2,/^set -euo/p' "$0" | sed '$d'; }
POL=${1:-}
case "$POL" in
  rozpoznanie|porownaj|porownaj-aplikacja|tls-sprawdz|php-web|status|lista|sekrety|dkim|kopie|dziennik-www|http-z-serwera) ZAKRES=odczyt ;;
  aplikacja|aplikacja-przywroc|kopia) ZAKRES=serwer ;;
  sonda-php) ZAKRES=sonda ;;
  konfiguracja|konfiguracja-wycofaj|konfiguracja-przywroc|smtp-sprawdz|inicjuj|cron-wlacz|cron-wylacz|formularz-odrzucenia|formularz-proba) ZAKRES=wiadomosci ;;
  strona|wycofaj) ZAKRES=publikacja ;;
  *) uzycie; exit 2 ;;
esac

if [ -n "${KD_PROD_LOKALNIE:-}" ]; then
  [ -d "$KD_PROD_LOKALNIE" ] || { echo "brak katalogu atrapy"; exit 3; }
  ADRES=${KD_PROD_ADRES:-}
  SERWER_IP=${KD_PROD_IP:-127.0.0.1}
  PHP=${KD_PHP_CLI:-php}
  zdalnie() { HOME="$KD_PROD_LOKALNIE" PATH="$KD_PROD_LOKALNIE/../bin:$PATH" bash -c "$*"; }
else
  Z=$(zgody autoryzacja.txt ../../docs/DECISIONS.md)
  if [ -z "$Z" ] || { [ "$ZAKRES" != odczyt ] && ! grep -Fx "$ZAKRES" <<< "$Z" >/dev/null; }; then
    echo "STOP: połączenie z Hostido jest ZABLOKOWANE – brak zgody właściciela na zakres „$ZAKRES” (wydanie/prod/autoryzacja.txt)."
    exit 3
  fi
  ADRES=https://www.kasiadent.pl
  SERWER_IP=185.110.48.173
  PHP=${KD_PHP_CLI:-/opt/alt/php83/usr/bin/php}
  [[ "$PHP" =~ ^/opt/alt/php8[0-9]/usr/bin/php$ ]] || { echo "STOP: KD_PHP_CLI – na serwerze dozwolone tylko /opt/alt/php8x/usr/bin/php"; exit 2; }
  SSH=/c/Windows/System32/OpenSSH/ssh.exe
  [ -x "$SSH" ] || { echo "STOP: brak Windows OpenSSH (klucz jest w agencie Windows)"; exit 3; }
  zdalnie() { "$SSH" -o BatchMode=yes -o ConnectTimeout=30 hostido "$@"; }
fi
CZAS=$(date +%Y%m%d-%H%M%S)-$$
BACKEND=../../backend

serwer() {   # część serwerowa przez standardowe wejście; końce wierszy CRLF usuwane przed wysłaniem
  local a; for a in "$@"; do [[ "$a" =~ ^[A-Za-z0-9._/:-]+$ ]] || { echo "niedozwolony argument: $a"; exit 2; }; done
  cat ../pre/komplet.sh prod-serwer.sh | tr -d '\r' | zdalnie "bash -s -- $*"
}
wyslij_plik() {   # stdin -> ~/wydania/$1 (0600), bez nadpisywania
  [[ "$1" =~ ^[a-z0-9-]+\.(tgz|sha256|php)$ ]] || exit 2
  zdalnie "umask 077; test ! -L \"\$HOME/wydania\" && mkdir -p \"\$HOME/wydania\" && test ! -e \"\$HOME/wydania/$1\" && cat > \"\$HOME/wydania/$1\""
}
bez_dowiazan() { [ -z "$(find "$@" -type l -print -quit)" ] || { echo "STOP: dowiązania symboliczne w $*"; exit 2; }; }
OPCJE=()   # „przed-dns”: połączenie prosto z serwerem, bez czekania na DNS i certyfikat
pobierz() { curl ${OPCJE[@]+"${OPCJE[@]}"} -sS --max-time 30 "$@"; }
kod() { pobierz -o /dev/null -w '%{http_code}' "$1" 2>/dev/null || true; }
sumy() { tr -d '\r' | sed -E 's/^([0-9a-f]{64}) [ *](\.\/)?/\1  /'; }   # wiersze „suma  ścieżka” (Git Bash dodaje „*”)
wydanie() {   # $1 katalog wydania: poprawny manifest, zgodne sumy i identyczna pełna lista plików
  [ -f "$1/manifest.sha256" ] && [ -f "$1/public_html/.htaccess" ] || { echo "to nie jest katalog wydania: $1"; exit 2; }
  bez_dowiazan "$1/public_html"
  (cd "$1/public_html" && tr -d '\r' < ../manifest.sha256 | sha256sum -c --quiet --strict -) || { echo "STOP: wydanie niezgodne z manifestem"; exit 2; }
  [ "$(cd "$1/public_html" && find . -type f | sed 's#^\./##' | LC_ALL=C sort)" = "$(sumy < "$1/manifest.sha256" | cut -c67- | LC_ALL=C sort)" ] \
    || { echo "STOP: lista plików różni się od manifestu (plik spoza manifestu, brakujący albo powtórzony wiersz)"; exit 2; }
}
strona_200() {   # $1 ścieżka; treść w TRESC, a przy błędzie rzeczywisty kod w komunikacie
  local o k
  o=$(pobierz -w '\n%{http_code}' "$ADRES$1" 2>/dev/null) || true
  k=${o##*$'\n'}; TRESC=${o%$'\n'*}
  [ "$k" = 200 ] || { echo "$1: kod ${k:-brak} (oczekiwany 200)"; return 1; }
}
kontrola_raz() {   # strona główna i obie strony O mnie odpowiadają; po publikacji strony O mnie są indeksowane
  local u
  strona_200 / || return 1
  for u in o-mnie en/about; do
    strona_200 "/$u" || return 1
    [ -z "${WYMAGAJ_PELNYCH:-}" ] || case "$TRESC" in *'content="noindex'*) echo "/$u z noindex"; return 1 ;; esac
  done
}
kontrola_po() {   # tuż po zamianie serwer może jeszcze stosować stare reguły – do 6 prób co 10 s; wymagania bez zmian
  local i b przerwa=10
  [ -z "${KD_PROD_LOKALNIE:-}" ] || przerwa=${KD_PROD_PRZERWA:-0}
  for i in 1 2 3 4 5 6; do
    if b=$(kontrola_raz); then return 0; fi
    echo "kontrola po podmianie, próba $i z 6: $b"
    [ "$i" = 6 ] || sleep "$przerwa"
  done
  return 1
}
terminal_wlasciciela() {   # na prawdziwym serwerze publikację, wycofanie i hasło uruchamia człowiek w swoim terminalu
  [ -n "${KD_PROD_LOKALNIE:-}" ] || [ -t 0 ] || { echo "STOP: to polecenie uruchamia właściciel we własnym terminalu (wymaga terminala z klawiaturą)"; exit 3; }
}

case "$POL" in
  rozpoznanie) serwer rozpoznanie "$PHP" ;;
  status) serwer status "$PHP" ;;
  lista) serwer lista ;;
  sekrety) serwer sekrety ;;
  kopie) serwer kopie ;;
  http-z-serwera) serwer http-z-serwera ;;
  dziennik-www) serwer dziennik-www ;;
  dkim) serwer dkim ;;
  php-web) serwer php-web ;;
  tls-sprawdz) [ $# -ge 3 ] || { echo "tls-sprawdz ADRES NAZWA:PORT…"; exit 2; }; shift; serwer tls-sprawdz "$PHP" "$@" ;;
  porownaj)
    W=${2:?podaj katalog wydania}; wydanie "$W"
    Z=$(serwer sumy)
    R=$(awk 'NR == FNR { m[substr($0, 67)] = substr($0, 1, 64); next }
             { p = substr($0, 67); if (!(p in m)) print "nadmiarowy: " p; else { if (m[p] != substr($0, 1, 64)) print "zmieniony: " p; delete m[p] } }
             END { for (p in m) print "brakujący: " p }' <(sumy < "$W/manifest.sha256") <(printf '%s\n' "$Z" | sumy))
    [ -z "$R" ] || { echo "$R"; echo "RÓŻNICE między serwerem a wydaniem"; exit 1; }
    echo "ZGODNE: pliki na serwerze = wydanie (bez .well-known)" ;;

  porownaj-aplikacja)
    ELEM=(src bin vendor composer.json composer.lock)
    Z=$(serwer sumy-aplikacji)
    grep '^uprawnienia_odbiegajace=' <<< "$Z"
    L=$( (cd "$BACKEND" && find "${ELEM[@]}" -type f -print0 | sort -z | xargs -0 sha256sum) | sumy | LC_ALL=C sort)
    S=$(printf '%s\n' "$Z" | grep -v '^uprawnienia_' | sumy | LC_ALL=C sort)
    [ "$L" = "$S" ] || { echo "RÓŻNICE między aplikacją na serwerze a backend/"; exit 1; }
    echo "ZGODNE: aplikacja na serwerze = backend/ (plików: $(grep -c . <<< "$L"))" ;;

  aplikacja)
    ELEM=(src bin vendor composer.json composer.lock)
    for k in "${ELEM[@]}"; do [ -e "$BACKEND/$k" ] || { echo "brak $BACKEND/$k (composer install --no-dev)"; exit 2; }; done
    (cd "$BACKEND" && bez_dowiazan "${ELEM[@]}")
    N="aplikacja-nowa-$CZAS"
    (cd "$BACKEND" && find "${ELEM[@]}" -type f -print0 | sort -z | xargs -0 sha256sum) | sumy | wyslij_plik "$N.sha256"
    tar -czf - -C "$BACKEND" "${ELEM[@]}" | wyslij_plik "$N.tgz"
    serwer aplikacja "$N" "$PHP" ;;
  aplikacja-przywroc) serwer aplikacja-przywroc "${2:?podaj aplikacja-… z ~/wydania}" "$PHP" ;;
  kopia) serwer kopia ;;
  sonda-php)
    if [ -n "${KD_PROD_LOKALNIE:-}" ]; then serwer sonda-php 127.0.0.1 "${KD_SONDA_PORT:-18433}" http "host126812.xce.pl:465"
    else serwer sonda-php 185.110.48.173 443 https host126812.xce.pl:465; fi ;;

  formularz-odrzucenia) serwer formularz-proba "$PHP" odrzucenia pl ;;
  formularz-proba)
    J=${2:-pl}; [[ "$J" =~ ^(pl|en)$ ]] || { echo "język: pl albo en"; exit 2; }
    terminal_wlasciciela
    if [ -z "${KD_PROD_LOKALNIE:-}" ]; then
      read -rp "Wyśle JEDNĄ fikcyjną wiadomość na skrzynkę gabinetu (liczy się do limitów). Wpisz WYSLIJ: " P
      [ "$P" = WYSLIJ ] || { echo "przerwano – nic nie wysłano"; exit 2; }
    fi
    serwer formularz-proba "$PHP" wyslij "$J" ;;
  konfiguracja)
    SH=${2:?host SMTP z panelu}; SP=${3:?port 465 albo 587}; SS=${4:?ssl albo tls}; SU=${5:?użytkownik SMTP}; SO=${6:?adres nadawcy}
    [[ "$SH" =~ ^[a-z0-9.-]+$ ]] || { echo "niepoprawny host SMTP"; exit 2; }
    [[ "$SP $SS" =~ ^(465\ ssl|587\ tls)$ ]] || { echo "port i szyfrowanie: „465 ssl” albo „587 tls”"; exit 2; }
    [[ "$SU" =~ ^[A-Za-z0-9._+-]+(@[a-z0-9.-]+)?$ ]] || { echo "niepoprawny użytkownik SMTP"; exit 2; }
    [[ "$SO" =~ ^[A-Za-z0-9._+-]+@[a-z0-9.-]+$ ]] || { echo "niepoprawny adres nadawcy"; exit 2; }
    terminal_wlasciciela
    serwer konfiguracja-sprawdz "$PHP"
    F="ustaw-konfiguracje-$CZAS.php"; WZ="konfiguracja-wzor-$CZAS.php"
    wyslij_plik "$F" < ustaw-konfiguracje.php
    wyslij_plik "$WZ" < konfiguracja-prod.wzor.php
    set +x   # hasło nie może trafić do śladu powłoki (bash -x)
    IFS= read -rsp 'Hasło skrzynki SMTP (niewidoczne): ' H1; echo
    IFS= read -rsp 'Powtórz hasło: ' H2; echo
    [ -n "$H1" ] && [ "$H1" = "$H2" ] || { unset H1 H2; echo "STOP: hasła puste albo różne – konfiguracji nie utworzono"; exit 2; }
    R=0   # hasło idzie wyłącznie standardowym wejściem (printf to wbudowane polecenie powłoki – nie ma go w liście procesów)
    printf '%s' "$H1" | zdalnie "\"$PHP\" \"\$HOME/wydania/$F\" \"\$HOME/domains/kasiadent.pl\" \"\$HOME/wydania/$WZ\" '$SH' '$SP' '$SS' '$SU' '$SO'" || R=$?
    unset H1 H2
    exit "$R" ;;
  konfiguracja-wycofaj) serwer konfiguracja-wycofaj ;;
  smtp-sprawdz) serwer smtp-sprawdz "$PHP" ;;
  konfiguracja-przywroc) serwer konfiguracja-przywroc "${2:?podaj kopia-… albo konfiguracja-wycofana-…}" "$PHP" ;;
  inicjuj)
    case "${2:-}" in ''|po-utracie) ;; *) echo "inicjuj [po-utracie]"; exit 2 ;; esac
    serwer inicjuj "$PHP" ${2:-} ;;
  cron-wlacz) serwer cron-wlacz "$PHP" ;;
  cron-wylacz) serwer cron-wylacz ;;

  strona)
    W=${2:?podaj katalog wydania}
    wydanie "$W"
    case "${5:-}" in
      "") ;;
      przed-dns) G=${ADRES#*://}; G=${G%%/*}; PORT=443; case "$ADRES" in http://*) PORT=80 ;; esac
                 case "$G" in *:*) PORT=${G##*:}; G=${G%:*} ;; esac
                 OPCJE=(-k --resolve "$G:$PORT:$SERWER_IP") ;;
      *) echo "STOP: nieznany parametr „$5” (dozwolony: przed-dns)"; exit 2 ;;
    esac
    S=$(printf '%s' "${3:-}" | tr 'A-F' 'a-f')
    [ "$S" = "$(sha256sum "$W/manifest.sha256" | cut -c1-64)" ] || { echo "STOP: brak albo niezgodna suma zatwierdzonego manifestu – to nie jest zatwierdzone wydanie"; exit 2; }
    REJ=../../docs/DECISIONS.md   # w próbie lokalnej tylko wskazany rejestr atrapy
    [ -z "${KD_PROD_LOKALNIE:-}" ] || REJ=${KD_PROD_REJESTR:-}
    [ -z "$REJ" ] || zgoda_na_wydanie "$REJ" "$S" >/dev/null || { echo "STOP: najnowsza decyzja publikacji nie zatwierdza sumy tego wydania – nic nie zmieniono"; exit 3; }
    ODCISK=${4:-}
    [[ "$ODCISK" =~ ^[0-9a-f]{64}$ ]] || { echo "STOP: podaj odcisk bieżącego public_html (stan_public_html z polecenia rozpoznanie)"; exit 2; }
    B=$(bledy_o_mnie "$W/public_html")
    [ -z "$B" ] || { echo "STOP: BLOKADA – niepełne strony O mnie (D-351):"; echo "$B"; exit 2; }
    terminal_wlasciciela
    if [ -z "${KD_PROD_LOKALNIE:-}" ]; then
      read -rp "PUBLIKACJA strony pod $ADRES. Wpisz PUBLIKUJ, aby kontynuować: " P
      [ "$P" = PUBLIKUJ ] || { echo "przerwano – nic nie zmieniono"; exit 2; }
    fi
    # przed zmianą: adres kontroli musi odpowiadać (dowolny kod HTTP) i być TYM serwerem – inaczej po podmianie sprawdzalibyśmy coś innego
    [ -n "$ADRES" ] && IP=$(pobierz -o /dev/null -w '%{remote_ip}' "$ADRES/" 2>/dev/null) \
      || { echo "STOP: adres kontroli nie odpowiada (DNS, certyfikat albo serwer) – nic nie zmieniono"; exit 2; }
    [ "$IP" = "$SERWER_IP" ] || { echo "STOP: $ADRES wskazuje inny serwer ($IP, oczekiwany $SERWER_IP): DNS nieprzełączony albo stary w pamięci komputera – nic nie zmieniono"; exit 2; }
    N="prod-nowe-$CZAS"
    zdalnie "umask 077; mkdir -p \"\$HOME/wydania\" && mkdir \"\$HOME/wydania/$N\""
    tar -czf - -C "$W/public_html" . | zdalnie "tar -xzf - -C \"\$HOME/wydania/$N\""
    sumy < "$W/manifest.sha256" | zdalnie "cat > \"\$HOME/wydania/$N.sha256\""
    WYNIK=$(serwer zamien "$N" "$ODCISK"); echo "$WYNIK"
    P=${WYNIK##*zastapiona=}
    if ! WYMAGAJ_PELNYCH=1 kontrola_po; then
      echo "AWARIA: kontrola po podmianie – wycofanie do: $P"
      if serwer przywroc "$P"; then exit 1; fi
      echo "ALARM: nie przywrócono poprzedniej wersji ($P; powód wyżej) – zostaje nowe wydanie (pełne). Nie ponawiaj publikacji; sprawdź stan: porownaj, kontrola-po-publikacji.py"
      exit 4
    fi
    echo "wdrożone; poprzednia: $P" ;;
  wycofaj)
    P=${2:?podaj nazwę katalogu prod-… z ~/wydania}
    terminal_wlasciciela
    serwer przywroc "$P"; kontrola_po ;;
esac
