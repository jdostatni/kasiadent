#!/usr/bin/env bash
# Część serwerowa wdrożenia produkcyjnego (wdroz-prod.sh dołącza przed nią ../pre/komplet.sh).
# Katalog domeny kasiadent.pl nie istnieje jeszcze na koncie – ścieżkę potwierdza „rozpoznanie” po dodaniu domeny.
# Aplikacja formularza leży w katalogu domeny obok public_html (open_basedir), bez KD_KORZEN.
# Nic nie jest usuwane: zastępowane wersje i kopie trafiają do ~/wydania (0700). .well-known (certyfikat) przechodzi do nowej wersji.
# Wyjście bez danych osobowych, haseł i kluczy. Bez <(…) – na Hostido (CageFS) nie ma /dev/fd.
set -euo pipefail
umask 077
export LC_ALL=C
H=$(cd "$HOME" && pwd -P)
D="$H/domains/kasiadent.pl"
LIVE="$D/public_html"
W="$H/wydania"
CZAS=$(date +%Y%m%d-%H%M%S)-$$
ELEMENTY="src bin vendor composer.json composer.lock"
ZNAK="$D/.kasiadent-aplikacja"   # katalogów o nazwach z ELEMENTY, których nie założył ten skrypt, nie ruszamy
KONF="$D/config/konfiguracja.php"

stop() { echo "STOP: $*" >&2; exit 9; }
nazwa() { [[ "$1" =~ ^prod-[a-z]+-[0-9]{8}-[0-9]{6}-[0-9]+$ ]] || stop "nieprawidłowa nazwa: $1"; }

# ---------- strona (public_html) ----------

sprawdz_wydanie() {   # $1 katalog: wymagania produkcji
  local d=$1 h="$1/.htaccess"
  [ -z "$(find "$d" -type l -print -quit)" ] || stop "dowiązania symboliczne"
  [ -f "$h" ] && grep -Fq 'www\.kasiadent\.pl' "$h" || stop ".htaccess bez przekierowania produkcyjnego"
  ! grep -Eq 'AuthType|X-Robots-Tag|Strict-Transport-Security' "$h" || stop ".htaccess środowiska testowego albo HSTS"
  [ -f "$d/sitemap.xml" ] && [ -f "$d/robots.txt" ] && [ -f "$d/index.html" ] || stop "niekompletne wydanie"
  ! grep -q 'name="robots" content="noindex' "$d/index.html" || stop "strona główna z noindex"
}

sprawdz_o_mnie() {   # $1 katalog – tylko nowa wersja; przywracanie zapisanej kopii nie jest blokowane (D-351)
  local b
  b=$(bledy_o_mnie "$1")
  [ -z "$b" ] || stop "BLOKADA – niepełne strony O mnie (D-351): $b"
}

sciezki() {   # katalog domeny musi istnieć (skrypt go nie tworzy), bez dowiązań, na tym samym dysku co ~/wydania (zamiana = mv)
  [ -d "$D" ] || stop "brak katalogu domeny kasiadent.pl ($D) – dodaj domenę w panelu albo popraw ścieżkę w skrypcie"
  [ ! -L "$H/domains" ] && [ ! -L "$D" ] && [ ! -L "$LIVE" ] && [ ! -L "$W" ] || stop "dowiązanie symboliczne na ścieżce"
  [ ! -d "$W" ] || [ "$(stat -c %d "$W")" = "$(stat -c %d "$D")" ] || stop "~/wydania i katalog domeny na różnych dyskach – zamiana nie byłaby jednorazowa"
}

stan_live() {   # odcisk public_html (nazwy, rozmiary, czasy, uprawnienia) bez .well-known – certyfikat zmienia się sam
  [ -d "$LIVE" ] || { echo brak; return 0; }
  (cd "$LIVE" && find . -mindepth 1 -path ./.well-known -prune -o -printf '%p|%y|%s|%T@|%m|%l\n' | sort | sha256sum | cut -c1-64)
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

# ---------- aplikacja formularza, konfiguracja, cron ----------

# ścieżka dla PHP (na Windows w próbie lokalnej: C:/…; na serwerze bez zmian)
dla_php() { if command -v cygpath >/dev/null 2>&1; then cygpath -m "$1"; else printf '%s' "$1"; fi; }
bez_danych() { sed -E 's/[^ @<>]+@[^ @<>]+/<email>/g; s/[0-9]{1,3}(\.[0-9]{1,3}){3}/<ip>/g; s/[0-9a-fA-F]{1,4}(:[0-9a-fA-F]{0,4}){3,7}/<ip>/g'; }
crontab_teraz() { crontab -l 2>/dev/null || true; }
wpisy() { crontab_teraz | grep -c "# $1\$" || true; }

php_cli() {
  local p
  p=$(command -v "$1") || stop "brak PHP CLI: $1"
  [[ "$p" == /* ]] || stop "PHP CLI musi mieć ścieżkę bezwzględną"
  "$p" -r 'exit(PHP_VERSION_ID >= 80300 && extension_loaded("pdo_sqlite") && extension_loaded("mbstring") && extension_loaded("openssl") ? 0 : 1);' \
    || stop "PHP CLI: wymagane PHP ≥ 8.3 z pdo_sqlite, mbstring, openssl"
  printf '%s' "$p"
}

sciezki_aplikacji() {
  sciezki
  local k
  for k in $ELEMENTY config dane dane/dziennik .kasiadent-aplikacja config/konfiguracja.php dane/limity.sqlite cron-prod.sh; do
    [ ! -L "$D/$k" ] || stop "dowiązanie symboliczne: $k"
  done
  mkdir -p "$W"; chmod 700 "$W"
}

wymaga_aplikacji() { [ -f "$ZNAK" ] && [ -f "$D/vendor/autoload.php" ] || stop "najpierw polecenie „aplikacja”"; }
wymaga_konfiguracji() { wymaga_aplikacji; [ -f "$KONF" ] || stop "najpierw polecenie „konfiguracja”"; }

opis_konfiguracji() {   # $1 PHP, $2 plik: kontrola backendu – tylko wartości techniczne, bez adresów i haseł
  "$1" -r '
    require $argv[1] . "/vendor/autoload.php";
    try { $k = KasiaDent\Kontakt\Konfiguracja::zPliku($argv[2]); }
    catch (Throwable $e) { echo "konfiguracja ODRZUCONA: ", $e->getMessage(), "\n"; exit(1); }
    echo "srodowisko=", $k->srodowisko, " odbiorca_wg_D261=", var_export($k->smtp["do"] === "kontakt@kasiadent.pl", true),
         " szyfrowanie=", $k->smtp["secure"], " port=", $k->smtp["port"], " cron_wymagany=", var_export($k->limity["cron_wymagany"], true), "\n";' \
    "$(dla_php "$D")" "$(dla_php "$2")"
}

smtp_sprawdz() {   # $1 PHP – tylko połączenie, TLS i logowanie; żadnej wiadomości
  local PHP wynik kod=0
  PHP=$(php_cli "$1")
  sciezki; wymaga_konfiguracji
  wynik=$("$PHP" -d display_errors=0 -r '
    require $argv[1] . "/vendor/autoload.php";
    try { $s = KasiaDent\Kontakt\Konfiguracja::zPliku($argv[2])->smtp; }
    catch (Throwable $e) { echo "konfiguracja ODRZUCONA\n"; exit(1); }
    $m = new PHPMailer\PHPMailer\PHPMailer(true);
    $m->isSMTP(); $m->Host = $s["host"]; $m->Port = $s["port"]; $m->Timeout = $s["limit_czasu"]; $m->SMTPSecure = $s["secure"];
    $m->SMTPAuth = true; $m->Username = $s["uzytkownik"]; $m->Password = $s["haslo"];
    try { if (!$m->smtpConnect()) { throw new RuntimeException("brak połączenia"); } $m->smtpClose(); }
    catch (Throwable $e) { echo "SMTP: NIEUDANE – ", $e->getMessage(), "\n"; exit(1); }
    echo "SMTP: połączenie szyfrowane i logowanie udane (nic nie wysłano)\n";' \
    "$(dla_php "$D")" "$(dla_php "$KONF")" 2>&1) || kod=$?
  printf '%s\n' "$wynik" | bez_danych
  return "$kod"
}

tls_sprawdz() {   # $1 PHP, $2 adres serwera, dalej NAZWA:PORT – tylko uzgodnienie TLS i odczyt certyfikatu
  local PHP
  PHP=$(php_cli "$1"); shift
  "$PHP" -d display_errors=0 -r '
    $ip = $argv[1];
    $proba = static function (string $nazwa, int $port, bool $weryfikuj) use ($ip) {
      $k = stream_context_create(["ssl" => ["capture_peer_cert" => true, "verify_peer" => $weryfikuj, "verify_peer_name" => $weryfikuj,
        "allow_self_signed" => false, "peer_name" => $nazwa, "SNI_enabled" => true]]);
      $s = @stream_socket_client(($port === 587 ? "tcp" : "ssl") . "://$ip:$port", $e, $t, 8, STREAM_CLIENT_CONNECT, $k);
      if (!$s) { return null; }
      stream_set_timeout($s, 8);
      if ($port === 587) {
        $czytaj = static function () use ($s) { do { $w = (string) fgets($s, 600); } while (strlen($w) > 3 && $w[3] === "-"); return $w; };
        $czytaj(); fwrite($s, "EHLO kontrola.invalid\r\n"); $czytaj(); fwrite($s, "STARTTLS\r\n"); $czytaj();
        if (!@stream_socket_enable_crypto($s, true, STREAM_CRYPTO_METHOD_TLS_CLIENT)) { return null; }
      }
      $c = stream_context_get_params($s)["options"]["ssl"]["peer_certificate"] ?? null;
      fclose($s);
      return $c ? openssl_x509_parse($c) : null;
    };
    foreach (array_slice($argv, 2) as $cel) {
      [$nazwa, $port] = explode(":", $cel) + [1 => "443"];
      $dobry = $proba($nazwa, (int) $port, true);
      $c = $dobry ?? $proba($nazwa, (int) $port, false);
      if (!$c) { echo "$cel  BRAK POŁĄCZENIA TLS\n"; continue; }
      echo "$cel  ", $dobry ? "ZAUFANY, nazwa zgodna" : "NIEZAUFANY albo niezgodna nazwa", "; wystawca: ", $c["issuer"]["O"] ?? $c["issuer"]["CN"] ?? "?",
        "; CN: ", $c["subject"]["CN"] ?? "?", "; nazwy: ", $c["extensions"]["subjectAltName"] ?? "-", "; ważny do ", gmdate("Y-m-d", $c["validTo_time_t"]), "\n";
    }' "$@"
}

php_web() {   # tylko odczyt: co konto może zobaczyć o ograniczeniach PHP strony; katalog domowy skracany do ~
  local u f b
  u="${KD_DA_KATALOG:-/usr/local/directadmin/data/users/$(id -un)}"
  echo "== w katalogu domeny: $(ls -A "$D" 2>/dev/null | tr '\n' ' ')"
  echo "== private_html: $([ -L "$D/private_html" ] && echo dowiązanie || { [ -d "$D/private_html" ] && echo katalog || echo brak; })"
  for f in "$D/.user.ini" "$LIVE/.user.ini" "$D/.php.ini" "$LIVE/php.ini" "$u/httpd.conf" "$u/domains/kasiadent.pl.conf" "$u/user.conf" "$u/php.conf"; do
    b=${f/#$H/\~}
    if [ -r "$f" ]; then echo "== $b: czytelny"; { grep -iE 'open_basedir|isolat|izolac|jail|php[0-9]?_(select|fpm|ver)' "$f" || true; } | sed "s#$H#~#g" | sort | uniq -c
    else echo "== $b: $([ -e "$f" ] && echo 'niedostępny' || echo 'brak albo niewidoczny')"; fi
  done
}

# ---------- sonda PHP (jednorazowo, przed publikacją) ----------

losowe() { od -An -N16 -tx1 /dev/urandom | tr -d ' \n'; }
pliki_sondy() { find "$LIVE" -maxdepth 1 -name 'kd-sonda-*' 2>/dev/null | wc -l; }

sprzataj_sondy() {   # pozostałości po przerwanej sondzie (np. zerwane połączenie) → ~/wydania; nic nie jest usuwane
  local p n=0
  for p in "$LIVE"/kd-sonda-* "$D"/kd-sonda-tmp-*; do
    [ -e "$p" ] || [ -L "$p" ] || continue
    mv "$p" "$W/osierocona-$CZAS-$n-$(basename "$p")" || stop "nie można wynieść pozostałości sondy"
    n=$((n + 1))
  done
  echo "sondy_osierocone=$n"
}

odcisk_tresci() {   # public_html bajt w bajt: nazwy, typy, uprawnienia, dowiązania i zawartość plików (bez czasów)
  [ -d "$LIVE" ] || { echo brak; return 0; }
  (cd "$LIVE" && { find . -mindepth 1 -printf '%p|%y|%m|%l\n' | sort; find . -type f -print0 | sort -z | xargs -0 -r sha256sum; } | sha256sum | cut -c1-64)
}

wynies_sonde() {   # zawsze: plik sondy i katalog próbny trafiają do ~/wydania
  trap '' PIPE
  local k=0
  [ ! -e "$SONDA" ] || mv "$SONDA" "$W/sonda-$CZAS.php" || k=1
  [ ! -e "$PROBNY" ] || mv "$PROBNY" "$W/sonda-katalog-$CZAS" || k=1
  [ "$k" = 0 ] || echo "ALARM: nie można wynieść plików sondy z $SONDA" >&2
  return "$k"
}

sonda_php() {   # $1 adres serwera, $2 port, $3 schemat, $4 host:port SMTP. Niczego nie wysyła.
  local n t h przed po kod url wynik="" bez="" k=0
  sciezki_aplikacji; wymaga_aplikacji
  [ -d "$LIVE" ] || stop "brak public_html"
  ! grep -qF 'www\.kasiadent\.pl' "$LIVE/.htaccess" 2>/dev/null || stop "strona już opublikowana – sonda tylko przed publikacją"
  sprzataj_sondy
  przed=$(odcisk_tresci)
  n=$(losowe); t=$(losowe)
  h=$(printf '%s' "$t" | sha256sum | cut -c1-64)
  SONDA="$LIVE/kd-sonda-$n.php"; PROBNY="$D/kd-sonda-tmp-$n"
  [ ! -e "$SONDA" ] && [ ! -e "$PROBNY" ] || stop "plik sondy już istnieje"
  # Bez nagłówka z jednorazowym kluczem albo po 2 minutach plik odpowiada 404 i niczego nie ujawnia.
  IFS= read -r -d '' kod <<'PHP' || true
<?php
ini_set('display_errors', '0');
if (time() > __DO__ || !hash_equals('__SKROT__', hash('sha256', (string) ($_SERVER['HTTP_X_KD_SONDA'] ?? '')))) {
    http_response_code(404);
    exit;
}
header('Content-Type: text/plain; charset=utf-8');
header('Cache-Control: no-store');
$d = dirname(__DIR__);      // katalog domeny (obok public_html)
$dom = dirname($d, 2);      // katalog domowy konta – w odpowiedzi „~”
$p = "$d/__PROBNY__";       // chwilowy katalog poza public_html, o uprawnieniach jak config/ i dane/
echo 'PHP=', PHP_VERSION, ' SAPI=', PHP_SAPI, "\n";
echo 'open_basedir=', str_replace($dom, '~', (string) ini_get('open_basedir')) ?: '(brak)', "\n";
$klasy = $konf = $baza = false;
try {
    if (@is_readable("$d/vendor/autoload.php")) {
        require "$d/vendor/autoload.php";
        $klasy = class_exists('KasiaDent\\Kontakt\\Endpoint');
    }
} catch (Throwable $e) {
}
try {
    $konf = @is_readable("$p/konfiguracja.php") && (include "$p/konfiguracja.php") === 'odczyt';
} catch (Throwable $e) {
}
try {
    $db = new PDO("sqlite:$p/proba.sqlite", null, null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]);
    $db->exec('CREATE TABLE t (x INTEGER)');
    $db->exec('BEGIN IMMEDIATE');
    $db->exec('INSERT INTO t VALUES (7)');
    $db->exec('COMMIT');
    $baza = (int) $db->query('SELECT x FROM t')->fetchColumn() === 7;
    $db = null;
} catch (Throwable $e) {
}
echo 'kod_aplikacji_wczytany=', (int) $klasy, "\n";
echo 'konfiguracja_poza_public_html=', (int) $konf, "\n";
echo 'sqlite_poza_public_html=', (int) $baza, "\n";
echo 'druga_domena_widoczna=', (int) @is_dir("$dom/domains/host126812.xce.pl"), "\n";
echo 'wydania_widoczne=', (int) @is_dir("$dom/wydania"), "\n";
echo 'rozszerzenia=', implode(',', array_filter(['pdo_sqlite', 'mbstring', 'openssl'], 'extension_loaded')), "\n";
$c = @stream_socket_client('ssl://__SMTP__', $en, $es, 8);
echo 'polaczenie_smtp=', $c ? 'tak' : 'nie', "\n";
echo "koniec\n";
PHP
  kod=${kod//__DO__/$(($(date +%s) + 120))}
  kod=${kod//__SKROT__/$h}
  kod=${kod//__PROBNY__/kd-sonda-tmp-$n}
  kod=${kod//__SMTP__/$4}
  trap wynies_sonde EXIT
  trap 'exit 9' HUP INT TERM PIPE
  (umask 077; mkdir "$PROBNY" && printf "<?php return 'odczyt';\n" > "$PROBNY/konfiguracja.php") || stop "nie można utworzyć katalogu próbnego"
  printf '%s' "$kod" > "$SONDA"; chmod 644 "$SONDA"
  url="$3://kasiadent.pl:$2/kd-sonda-$n.php"
  bez=$(curl -sSk --max-time 20 --resolve "kasiadent.pl:$2:$1" -o /dev/null -w '%{http_code}' "$url" 2>/dev/null) || true
  wynik=$(printf 'header = "X-Kd-Sonda: %s"\n' "$t" | curl -sSk --config - --max-time 40 --resolve "kasiadent.pl:$2:$1" -w '\nHTTP=%{http_code}' "$url" 2>&1) || k=$?
  wynies_sonde || stop "ALARM: sonda została w public_html"
  trap - EXIT HUP INT TERM PIPE
  printf '%s\n' "$wynik" | head -20
  echo "bez_klucza=HTTP $bez"
  po=$(odcisk_tresci)
  [ "$po" = "$przed" ] || stop "ALARM: public_html różni się od stanu sprzed sondy"
  echo "public_html_bajtowo_bez_zmian=tak pliki_sondy_w_public_html=$(pliki_sondy)"
  [ "$k" = 0 ] && grep -q '^koniec' <<< "$wynik" && [ "$bez" = 404 ] || stop "brak pełnej odpowiedzi sondy albo nieograniczony dostęp"
}

formularz_proba() {   # $1 PHP, $2 odrzucenia|wyslij, $3 pl|en – ta sama obsługa co kontakt-wyslij.php (bez warstwy HTTP)
  local PHP wynik kod=0
  [[ "$2" =~ ^(odrzucenia|wyslij)$ && "$3" =~ ^(pl|en)$ ]] || stop "formularz-proba: odrzucenia|wyslij pl|en"
  PHP=$(php_cli "$1")
  sciezki; wymaga_konfiguracji
  # „odrzucenia” dostaje transport zablokowany, więc nie może niczego wysłać; dane zawsze fikcyjne.
  wynik=$("$PHP" -d display_errors=0 -r '
    require $argv[1] . "/vendor/autoload.php";
    [, $korzen, $tryb, $jezyk] = $argv;
    try {
      $k = KasiaDent\Kontakt\Aplikacja::konfiguracja($korzen);
      $e = KasiaDent\Kontakt\Aplikacja::endpoint($k, $tryb === "wyslij" ? null : new KasiaDent\Kontakt\TransportZablokowany());
      $z = new KasiaDent\Kontakt\Znacznik($k->tajneKlucze);
      $pola = fn (array $inne = []) => http_build_query($inne + ["imie" => "Test formularza", "email" => "test@example.com",
          "telefon" => "000000000", "wiadomosc" => "TEST – wiadomość próbna z serwera, dane fikcyjne. Proszę zignorować.",
          "jezyk" => $jezyk, "adres_www" => "", "znacznik" => $z->wystaw(time() - 30)]);
      $zad = fn (string $cialo, string $origin = "https://www.kasiadent.pl", string $metoda = "POST") =>
          new KasiaDent\Kontakt\Zadanie($metoda, "application/x-www-form-urlencoded", strlen($cialo), $cialo, $origin, null, "127.0.0.1");
      if ($tryb === "wyslij") {
        $o = $e->obsluz($zad($pola()));
        echo "formularz (", $jezyk, "): HTTP ", $o->status, " ", $o->status === 200 ? "wiadomość przyjęta przez serwer SMTP" : ($o->dane["blad"] ?? "?"), "\n";
        exit($o->status === 200 ? 0 : 1);
      }
      $proby = [["zła metoda", 405, $zad($pola(), "https://www.kasiadent.pl", "GET")],
                ["obcy Origin", 403, $zad($pola(), "https://example.org")],
                ["pole pułapka", 422, $zad($pola(["adres_www" => "x"]))],
                ["za szybkie wypełnienie", 422, $zad($pola(["znacznik" => $z->wystaw(time())]))],
                ["braki w polach", 422, $zad($pola(["imie" => "", "email" => "x"]))]];
      $zle = 0;
      foreach ($proby as [$nazwa, $oczekiwany, $zadanie]) {
        $o = $e->obsluz($zadanie);
        $ok = $o->status === $oczekiwany;
        $zle += $ok ? 0 : 1;
        echo $ok ? "ok   " : "BŁĄD ", $nazwa, ": HTTP ", $o->status, " (oczekiwane ", $oczekiwany, ")\n";
      }
      echo "nic nie wysłano\n";
      exit($zle === 0 ? 0 : 1);
    } catch (Throwable $x) { echo "formularz: awaria (szczegóły w dzienniku aplikacji)\n"; exit(1); }' \
    "$(dla_php "$D")" "$2" "$3" 2>&1) || kod=$?
  printf '%s\n' "$wynik" | bez_danych
  return "$kod"
}

szukaj_sekretow() {   # pliki z wpisem 'haslo' na koncie: tylko ścieżka, prawa, data i ocena – wartości nigdy nie są wypisywane
  local f o n=0
  # potok zamiast podstawiania procesu: na serwerze nie ma /dev/fd
  find "$HOME" \( -name vendor -o -name node_modules \) -prune -o -type f \( -name '*.php' -o -name '*.bak' -o -name '*.old' -o -name '*~' \) -size -200k -print 2>/dev/null | {
  while IFS= read -r f; do
    grep -Eq "'haslo'[[:space:]]*=>" "$f" 2>/dev/null || continue
    if grep -Eq "'haslo'[[:space:]]*=>[[:space:]]*(''|'?__HASLO__'?)[[:space:]]*," "$f"; then o="bez hasła (pusty albo wzór)"
    elif grep -Eq "'zablokowana'[[:space:]]*=>[[:space:]]*true" "$f"; then o="wpis hasła, wysyłka zablokowana (środowisko testowe)"
    else o="ZAWIERA HASŁO"; fi
    echo "$o | $(stat -c '%a %y' "$f" | cut -c1-20) | ${f#"$HOME"/}"
    n=$((n + 1))
  done
  echo "plików z wpisem hasła: $n"
  } || true
}

klucz_dkim() {   # diagnostyka podpisu DKIM, wyłącznie odczyt; plików kluczy prywatnych nie otwieramy
  local d f
  for d in kasiadent.pl drkasiadent.pl; do
    echo "== /etc/virtual/$d"
    ls -ld /etc/virtual "/etc/virtual/$d" 2>&1 | cut -c1-200 || true
    ls -l "/etc/virtual/$d" 2>/dev/null | grep -i dkim || echo "(listy plików DKIM nie widać)"
    f="/etc/virtual/$d/dkim.public.key"
    [ ! -r "$f" ] || echo "publiczny p=$(grep -v -- '-----' "$f" | tr -d ' \r\n')"
  done
  echo "== ustawienia DKIM w Exim (bez komentarzy)"
  for f in /etc/exim.conf /etc/exim.dkim.conf /etc/exim.strings.conf /etc/exim.variables.conf /etc/exim.variables.conf.custom; do
    [ -r "$f" ] || continue
    grep -HniE '^[^#]*dkim' "$f" | grep -viE 'password|secret' | cut -c1-220 || true
  done
  echo "== filtr antyspamowy (zmiana tematu psułaby podpis)"
  grep -HE '^[[:space:]]*(rewrite_header|report_safe)' "$HOME/.spamassassin/user_prefs" /etc/mail/spamassassin/local.cf 2>/dev/null || echo "(brak przepisywania nagłówków w czytelnych plikach)"
  echo "== klucz widziany z serwera"
  command -v dig >/dev/null && dig +short TXT x._domainkey.kasiadent.pl 2>&1 | cut -c1-90 || true
  command -v dig >/dev/null || echo "(brak dig)"
}

kopie_publikacji() {   # tylko odczyt: czy zapisane kopie public_html są kompletne oraz jakie prawa ma bieżąca strona
  local s d n
  for s in "$W"/prod-*.sha256; do
    [ -f "$s" ] || continue
    d=${s%.sha256}; n=${d##*/}
    [ -d "$d" ] || continue
    if zgodne_sumy "$d" "$s"; then echo "kopia $n: kompletna, plików $(grep -c . "$s"): $(cd "$d" && find . -type f | sed 's#^\./##' | sort | head -5 | tr '\n' ' ')"; else echo "kopia $n: NIEZGODNA z sumami"; fi
  done
  echo "public_html: plików $(find "$LIVE" -type f ! -path '*/.well-known/*' | wc -l), katalogów innych niż 755: $(find "$LIVE" -type d ! -perm 755 | wc -l), plików innych niż 644: $(find "$LIVE" -type f ! -perm 644 | wc -l), dowiązań: $(find "$LIVE" -type l | wc -l)"
  echo "prawa public_html: $(stat -c %a "$LIVE")"
}

dziennik_www() {   # tylko odczyt: żądania kontroli (curl) z dzienników strony – czas, żądanie i kod; bez adresów IP
  local f
  ls -ld "$D/logs" /var/log/httpd/domains/kasiadent.pl.log 2>&1 | cut -c1-200 || true
  for f in "$D"/logs/*.log /var/log/httpd/domains/kasiadent.pl.log /var/log/httpd/domains/kasiadent.pl.error.log; do
    [ -r "$f" ] || continue
    echo "== ${f/#$HOME/\~}"
    grep -E '"curl/' "$f" | sed -E 's/^[^ ]+ [^ ]+ [^ ]+ //; s/ "[^"]*" "(curl\/[^"]*)".*$/ \1/' | tail -40 || true
  done
}

http_z_serwera() {   # tylko odczyt: odpowiedzi widziane z serwera (bez zapory dla adresów z zewnątrz); certyfikat SPRAWDZANY
  local h s ip=185.110.48.173
  for h in kasiadent.pl www.kasiadent.pl drkasiadent.pl www.drkasiadent.pl; do
    echo "$h DNS z serwera: $(getent ahostsv4 "$h" | awk 'NR == 1 { print $1 }')"
    for s in http https; do
      echo "  $s /cennik?k=1: $(curl -sS -o /dev/null --max-time 15 --resolve "$h:80:$ip" --resolve "$h:443:$ip" --resolve "www.kasiadent.pl:443:$ip" -w '%{http_code} %{redirect_url}' "$s://$h/cennik?k=1" 2>&1 | head -1 | cut -c1-150)"
    done
  done
  for h in / /o-mnie /en/about /kontakt; do
    echo "https://www.kasiadent.pl$h: $(curl -sS -o /dev/null --max-time 15 --resolve "www.kasiadent.pl:443:$ip" -w '%{http_code}' "https://www.kasiadent.pl$h" 2>&1 | head -1 | cut -c1-150)"
  done
}

sumy_aplikacji() {   # odczyt: sumy i liczba elementów o uprawnieniach innych niż 700/600
  local k
  sciezki; wymaga_aplikacji
  for k in $ELEMENTY; do [ -e "$D/$k" ] && [ ! -L "$D/$k" ] || stop "brak „$k” albo dowiązanie"; done
  cd "$D"
  [ -z "$(find $ELEMENTY -type l -print -quit)" ] || stop "dowiązania symboliczne w aplikacji"
  echo "uprawnienia_odbiegajace=$(($(find $ELEMENTY \( -type d ! -perm 700 -o -type f ! -perm 600 \) -print | wc -l)))"
  find $ELEMENTY -type f -print0 | sort -z | xargs -0 sha256sum
}

czyszczenie() {   # $1 PHP, dalej opcje; wypisuje wynik bez danych osobowych, zwraca kod skryptu
  local php=$1 kod=0 wynik
  shift
  wynik=$("$php" "$(dla_php "$D/bin/czyszczenie.php")" "$@" 2>&1) || kod=$?
  printf '%s\n' "$wynik" | bez_danych
  return "$kod"
}

cofnij_aplikacje() {   # $1 katalog źródłowy, $2 kopia; listy w zmiennych STARE i NOWE
  local k
  for k in $NOWE; do mv "$D/$k" "$1/$k"; done
  for k in $STARE; do mv "$2/$k" "$D/$k"; done
}

podmien_aplikacje() {   # $1 katalog w ~/wydania z kompletem elementów, $2 etykieta kopii bieżącej wersji, $3 PHP
  local Z="$W/$1" B="$W/aplikacja-$2-$CZAS" k
  [ ! -e "$B" ] || stop "kopia o tej nazwie już istnieje"
  mkdir -m 700 "$B"
  STARE=""; NOWE=""
  for k in $ELEMENTY; do
    if [ -e "$D/$k" ]; then
      mv "$D/$k" "$B/$k" || { cofnij_aplikacje "$Z" "$B"; stop "podmiana aplikacji – przywrócono poprzednią"; }
      STARE="$STARE $k"
    fi
    mv "$Z/$k" "$D/$k" || { cofnij_aplikacje "$Z" "$B"; stop "podmiana aplikacji – przywrócono poprzednią"; }
    NOWE="$NOWE $k"
  done
  if ! "$3" -r 'require $argv[1] . "/vendor/autoload.php"; exit(class_exists("KasiaDent\\Kontakt\\Endpoint") && class_exists("PHPMailer\\PHPMailer\\PHPMailer") ? 0 : 1);' "$(dla_php "$D")"; then
    cofnij_aplikacje "$Z" "$B"; stop "aplikacja nie ładuje się – przywrócono poprzednią"
  fi
  : > "$ZNAK"
  echo "aplikacja podmieniona; poprzednia: aplikacja-$2-$CZAS$([ -n "$STARE" ] || echo " (pusta – pierwsza instalacja)")"
}

instaluj_aplikacje() {   # $1 nazwa pakietu w ~/wydania, $2 PHP
  local A="$W/$1" pliki manifest f k lista PHP
  [[ "$1" =~ ^aplikacja-nowa-[0-9]{8}-[0-9]{6}-[0-9]+$ ]] || stop "nieprawidłowa nazwa pakietu"
  PHP=$(php_cli "$2")
  sciezki_aplikacji
  [ -f "$A.tgz" ] && [ -f "$A.sha256" ] && [ ! -e "$A" ] || stop "brak pakietu aplikacji"
  if [ ! -f "$ZNAK" ]; then
    for k in $ELEMENTY; do [ ! -e "$D/$k" ] || stop "w katalogu domeny jest już „$k”, którego nie założył ten skrypt – sprawdź rozpoznaniem"; done
  fi
  mkdir -m 700 "$A"
  tar -xzf "$A.tgz" -C "$A" --no-same-owner --no-same-permissions
  [ -z "$(find "$A" ! -type f ! -type d -print -quit)" ] || stop "pakiet zawiera dowiązania lub pliki specjalne"
  (cd "$A" && sha256sum -c --quiet "$A.sha256") || stop "sumy kontrolne niezgodne"
  pliki=$(cd "$A" && find . -type f | sed 's#^\./##' | sort)
  manifest=$(sed -E 's/^[0-9a-f]{64} [ *]//' "$A.sha256" | sort)
  [ -n "$pliki" ] && [ "$pliki" = "$manifest" ] || stop "pakiet niekompletny lub z nadmiarowymi plikami"
  for k in $ELEMENTY; do [ -e "$A/$k" ] || stop "pakiet bez „$k”"; done
  lista=$(find "$A/src" "$A/bin" -name '*.php')
  while IFS= read -r f; do "$PHP" -l "$(dla_php "$f")" >/dev/null || stop "błąd składni PHP"; done <<< "$lista"
  "$PHP" -r '
    $w = static function (string $p): array { $j = json_decode((string) file_get_contents($p), true); $r = [];
      foreach ($j["packages"] ?? [] as $x) { $r[$x["name"]] = ltrim($x["version"], "v"); } ksort($r); return $r; };
    $a = $w($argv[1] . "/composer.lock"); exit($a !== [] && $a === $w($argv[1] . "/vendor/composer/installed.json") ? 0 : 1);' \
    "$(dla_php "$A")" || stop "vendor/ niezgodny z composer.lock (composer install --no-dev)"
  find "$A" -type d -exec chmod 700 {} +; find "$A" -type f -exec chmod 600 {} +
  podmien_aplikacje "$1" poprzednia "$PHP"
}

przywroc_aplikacje() {   # $1 kopia w ~/wydania, $2 PHP
  local k PHP
  [[ "$1" =~ ^aplikacja-(poprzednia|wycofana)-[0-9]{8}-[0-9]{6}-[0-9]+$ ]] || stop "nieprawidłowa nazwa"
  PHP=$(php_cli "$2")
  sciezki_aplikacji; wymaga_aplikacji
  for k in $ELEMENTY; do [ -e "$W/$1/$k" ] || stop "kopia $1 jest niepełna"; done
  podmien_aplikacje "$1" wycofana "$PHP"
}

przygotuj_konfiguracje() {   # $1 PHP – kontrole przed zapisaniem konfiguracji (sam zapis: ustaw-konfiguracje.php)
  php_cli "$1" >/dev/null
  sciezki_aplikacji; wymaga_aplikacji
  [ -d "$LIVE" ] || stop "brak public_html"
  [ ! -e "$KONF" ] || stop "konfiguracja już istnieje – bez nadpisywania (najpierw konfiguracja-wycofaj)"
  mkdir -p "$D/config" "$D/dane/dziennik"
  chmod 700 "$D/config" "$D/dane" "$D/dane/dziennik"
  [ ! -e "$D/config/konfiguracja.nowa" ] || mv "$D/config/konfiguracja.nowa" "$W/konfiguracja-niedokonczona-$CZAS.php"
}

przywroc_konfiguracje() {   # $1 kopia-… albo konfiguracja-wycofana-…, $2 PHP
  local PHP Z
  PHP=$(php_cli "$2")
  sciezki_aplikacji; wymaga_aplikacji
  if [[ "$1" =~ ^kopia-[0-9]{8}-[0-9]{6}-[0-9]+$ ]]; then Z="$W/$1/konfiguracja.php"
  elif [[ "$1" =~ ^konfiguracja-wycofana-[0-9]{8}-[0-9]{6}-[0-9]+$ ]]; then Z="$W/$1.php"
  else stop "podaj kopia-… albo konfiguracja-wycofana-…"; fi
  [ -f "$Z" ] && [ ! -L "$Z" ] || stop "brak pliku konfiguracji w $1"
  [ ! -e "$KONF" ] || stop "konfiguracja już istnieje – najpierw konfiguracja-wycofaj"
  mkdir -p "$D/config"; chmod 700 "$D/config"
  cp -p "$Z" "$KONF"; chmod 600 "$KONF"
  opis_konfiguracji "$PHP" "$KONF" || { mv "$KONF" "$W/konfiguracja-odrzucona-$CZAS.php"; stop "kopia odrzucona przez backend"; }
  echo "konfiguracja przywrócona z $1"
}

wlacz_cron() {   # $1 PHP
  local PHP U="$D/cron-prod.sh" K="$W/crontab-$CZAS.txt" inne
  PHP=$(php_cli "$1")
  sciezki_aplikacji; wymaga_konfiguracji
  czyszczenie "$PHP" --status >/dev/null || stop "baza limitów niedostępna – najpierw polecenie „inicjuj”"
  cat > "$U" <<SKRYPT
#!/usr/bin/env bash
# Uruchamiacz crona produkcji (generowany przez prod-serwer.sh). Kod wyjścia i komunikaty błędów – bez danych osobowych –
# trafiają do dane/cron-bledy.log z czasem UTC; plik powyżej 256 KB przechodzi w cron-bledy.log.1.
cd "$D" || exit 1
L=dane/cron-bledy.log
if [ -f "\$L" ] && [ "\$(stat -c %s "\$L")" -gt 262144 ]; then mv -f "\$L" "\$L.1"; fi
if command -v flock >/dev/null 2>&1; then BLOKADA=(flock -n -E 75 dane/cron.lock); else BLOKADA=(); fi
WYJ=\$( { "\${BLOKADA[@]}" "$PHP" bin/czyszczenie.php >/dev/null; } 2>&1 ); KOD=\$?
if [ "\$KOD" -ne 0 ] || [ -n "\$WYJ" ]; then
  printf '%s kod=%s %s\n' "\$(date -u +%Y-%m-%dT%H:%M:%SZ)" "\$KOD" "\$(printf '%s' "\$WYJ" | tr '\n' ' ' | cut -c1-300 \\
    | sed -E 's/[^ @<>]+@[^ @<>]+/<email>/g; s/[0-9]{1,3}(\.[0-9]{1,3}){3}/<ip>/g')" >> "\$L"
fi
exit "\$KOD"
SKRYPT
  chmod 700 "$U"
  bash -n "$U" || stop "uruchamiacz crona: błąd składni"
  crontab_teraz > "$K"
  inne=$(grep -vc '# kasiadent-prod$' "$K" || true)
  if grep -q '# kasiadent-prod$' "$K"; then echo "wpis crona już istnieje"
  else { cat "$K"; echo "* * * * * /bin/bash \"$U\" # kasiadent-prod"; } | crontab -; echo "cron włączony (kopia crontaba: ~/wydania/crontab-$CZAS.txt)"; fi
  [ "$(wpisy kasiadent-prod)" = 1 ] && [ "$(crontab_teraz | grep -vc '# kasiadent-prod$' || true)" = "$inne" ] \
    || stop "crontab niezgodny – przywróć z kopii ~/wydania/crontab-$CZAS.txt"
}

wylacz_cron() {
  local K="$W/crontab-$CZAS.txt"
  mkdir -p "$W"
  crontab_teraz > "$K"
  { grep -v '# kasiadent-prod$' "$K" || true; } | crontab -
  [ "$(wpisy kasiadent-prod)" = 0 ] || stop "wpis crona nadal istnieje"
  echo "cron produkcji wyłączony (kopia crontaba: ~/wydania/crontab-$CZAS.txt)"
}

kopia_konfiguracji() {
  local B="$W/kopia-$CZAS"
  sciezki_aplikacji
  mkdir -m 700 "$B"
  if [ -f "$KONF" ]; then cp -p "$KONF" "$B/konfiguracja.php"; chmod 600 "$B/konfiguracja.php"; fi
  [ ! -f "$D/composer.lock" ] || cp -p "$D/composer.lock" "$B/composer.lock"
  crontab_teraz > "$B/crontab.txt"
  echo "kopia: kopia-$CZAS (konfiguracja: $([ -f "$B/konfiguracja.php" ] && echo tak || echo nie); bazy limitów nie kopiujemy – D-278)"
}

# ---------- odczyt ----------

rozpoznanie() {   # tylko odczyt; $1 PHP
  local k p
  echo "== czas (UTC): $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "== domeny na koncie:"
  for k in "$H"/domains/*; do
    if [ -d "$k" ]; then echo "  ${k##*/} (uprawnienia $(stat -c %a "$k")): $(ls -A "$k" | tr '\n' ' ')"; fi
  done
  echo "== uprawnienia konta: katalog domowy=$(stat -c %a "$H") domains=$([ -d "$H/domains" ] && stat -c %a "$H/domains" || echo brak) wydania=$([ -d "$W" ] && stat -c %a "$W" || echo brak)"
  echo "== katalog domeny kasiadent.pl: $([ -d "$D" ] && echo jest || echo BRAK)"
  if [ -d "$D" ]; then
    echo "== uprawnienia: $(for k in "$D" "$LIVE" "$D/private_html"; do if [ -e "$k" ]; then printf '%s=%s ' "${k#"$H"/}" "$(stat -c %a "$k")"; fi; done)"
    echo "== w katalogu domeny: $(ls -A "$D" | tr '\n' ' ')"
    echo "== dowiązania: $( { if [ -L "$H/domains" ]; then echo domains; fi; find "$D" -maxdepth 2 -type l -printf '%P->%l\n'; } 2>/dev/null | tr '\n' ' ')"
    if [ -d "$LIVE" ]; then
      echo "== public_html: plików $(find "$LIVE" -type f | wc -l); na wierzchu: $(find "$LIVE" -mindepth 1 -maxdepth 1 -printf '%f\n' | sort | sed -n '1,25p' | tr '\n' ' ')"
    fi
    echo "stan_public_html=$(stan_live)"
    echo "== aplikacja: znacznik=$([ -f "$ZNAK" ] && echo jest || echo brak) konfiguracja=$([ -f "$KONF" ] && echo jest || echo brak) baza=$([ -f "$D/dane/limity.sqlite" ] && echo jest || echo brak)"
    echo "== ~/wydania: $([ -d "$W" ] && echo jest || echo brak); ten sam dysk: $([ ! -d "$W" ] || [ "$(stat -c %d "$W")" = "$(stat -c %d "$D")" ] && echo tak || echo NIE)"
  fi
  if [ -d "$H/domains" ]; then
    echo "stan_inne_domeny=$(cd "$H/domains" && find . -mindepth 1 -path ./kasiadent.pl -prune -o -path './*/public_html/*' -printf '%p|%y|%s|%T@|%m\n' | sort | sha256sum | cut -c1-64)"
  fi
  echo "cron_inne=$({ crontab_teraz | grep -v '# kasiadent-prod$' || true; } | sha256sum | cut -c1-64)"
  echo "== cron: kasiadent-prod=$(wpisy kasiadent-prod) kasiadent-pre=$(wpisy kasiadent-pre) innych zadań=$(crontab_teraz | grep -vcE '^[[:space:]]*(#|$)|# kasiadent-p(re|rod)$' || true)"
  echo "== PHP dostępne: $({ ls -d /opt/alt/php8*/usr/bin/php 2>/dev/null || true; } | tr '\n' ' ')"
  if p=$(command -v "$1"); then
    "$p" -r 'echo "== PHP ", PHP_VERSION, " (", $argv[1], "):"; foreach (["pdo_sqlite","mbstring","openssl","ctype","filter","hash"] as $r) { echo " ", $r, "=", extension_loaded($r) ? "tak" : "NIE"; } echo "\n";' "$1"
  else echo "== PHP: brak $1"; fi
  echo "== narzędzia: $(for k in flock crontab sha256sum tar find stat readlink; do printf '%s=%s ' "$k" "$(command -v "$k" >/dev/null && echo tak || echo NIE)"; done)"
  echo "== wolne miejsce: $( { df -Ph "$H" 2>/dev/null || true; } | awk 'NR == 2 { print $4 }')"
}

status() {   # $1 PHP
  local PHP k n
  PHP=$(php_cli "$1")
  sciezki; wymaga_aplikacji
  echo "== pliki sondy w public_html: $(pliki_sondy)"
  echo "== cron: wpisów kasiadent-prod=$(wpisy kasiadent-prod); uruchamiacz: $([ -x "$D/cron-prod.sh" ] && echo jest || echo brak)"
  echo "== ostatnie błędy crona"; if [ -f "$D/dane/cron-bledy.log" ]; then tail -n 20 "$D/dane/cron-bledy.log" | bez_danych; else echo "(brak)"; fi
  echo "== konfiguracja"; if [ -f "$KONF" ]; then opis_konfiguracji "$PHP" "$KONF" || true; else echo brak; fi
  echo "== czyszczenie i baza"; if [ -f "$KONF" ]; then czyszczenie "$PHP" --status || echo "kod=$?"; else echo "(bez konfiguracji)"; fi
  echo "== uprawnienia"; for k in "$D/config" "$KONF" "$D/dane" "$D/dane/limity.sqlite" "$D/dane/dziennik" "$W"; do
    if [ -e "$k" ]; then echo "$(stat -c %a "$k") ${k#"$H"/}"; fi; done
  n=$(find "$LIVE" \( -name 'konfiguracja*' -o -name '*.sqlite*' -o -name 'composer.*' -o -name '.env*' -o -name '*.log' -o -path '*/vendor/*' -o -path '*/config/*' -o -path '*/src/*' \) -print | wc -l)
  echo "== pliki prywatne w public_html: $((n))"
}

case "${1:-}" in
  zamien)
    nazwa "$2"; [ -d "$W/$2" ] && [ -f "$W/$2.sha256" ] || stop "brak wydania $2"
    sciezki
    [ -d "$LIVE" ] || stop "brak public_html – prawdopodobnie przerwane wdrożenie; najpierw przywróć kopię: wycofaj prod-poprzednie-… (polecenie lista)"
    (cd "$W/$2" && sha256sum -c --quiet --strict "$W/$2.sha256") || stop "sumy kontrolne niezgodne"
    zgodne_sumy "$W/$2" "$W/$2.sha256" || stop "pliki spoza manifestu"
    sprawdz_wydanie "$W/$2"
    sprawdz_o_mnie "$W/$2"
    [ "$(stan_live)" = "${3:-}" ] || stop "public_html zmienił się od rozpoznania (inny odcisk) – powtórz rozpoznanie i sprawdź, co jest na serwerze"
    podmien "$2" poprzednie ;;
  przywroc)
    nazwa "$2"; [ -d "$W/$2" ] && [ -f "$W/$2.sha256" ] || stop "brak $2 albo jej sum"
    sciezki
    zgodne_sumy "$W/$2" "$W/$2.sha256" || stop "sumy kontrolne kopii niezgodne – kopia zmieniona po zapisaniu"
    [ -f "$W/$2/.htaccess" ] || [ "$(cd "$W/$2" && find . -type f ! -path './.well-known/*')" != ./index.html ] \
      || stop "$2 to strona zastępcza hostingu (stan sprzed pierwszej publikacji) – nie przywracamy jej; powrót = rekordy A na poprzedni adres"
    sprawdz_wydanie "$W/$2"
    [ -z "$(bledy_o_mnie "$W/$2")" ] || echo "UWAGA: przywracana wersja nie ma pełnych stron O mnie (D-351)"
    podmien "$2" wycofane ;;
  sumy)
    sciezki; [ -d "$LIVE" ] || stop "brak public_html"
    sumy "$LIVE"; (cd "$LIVE" && find . -type l | while read -r p; do printf '%064d  %s\n' 0 "$p"; done) ;;
  stan) sciezki; stan_live ;;
  lista) ls -l "$W" ;;
  kopie) kopie_publikacji ;;
  http-z-serwera) http_z_serwera ;;
  dziennik-www) dziennik_www ;;
  rozpoznanie) rozpoznanie "${2:-php}" ;;
  status) status "${2:-php}" ;;
  sumy-aplikacji) sumy_aplikacji ;;
  sonda-php) shift; sonda_php "$@" ;;
  php-web) php_web ;;
  tls-sprawdz) shift; tls_sprawdz "$@" ;;
  smtp-sprawdz) smtp_sprawdz "${2:-php}" ;;
  formularz-proba) formularz_proba "${2:-php}" "${3:-}" "${4:-}" ;;
  aplikacja) instaluj_aplikacje "${2:-}" "${3:-php}" ;;
  aplikacja-przywroc) przywroc_aplikacje "${2:-}" "${3:-php}" ;;
  kopia) kopia_konfiguracji ;;
  sekrety) szukaj_sekretow ;;
  dkim) klucz_dkim ;;
  konfiguracja-sprawdz) przygotuj_konfiguracje "${2:-php}" ;;
  konfiguracja-wycofaj)
    sciezki_aplikacji; [ -f "$KONF" ] || stop "brak konfiguracji"
    mv "$KONF" "$W/konfiguracja-wycofana-$CZAS.php"
    echo "konfiguracja wycofana (formularz odpowiada 503): konfiguracja-wycofana-$CZAS" ;;
  konfiguracja-przywroc) przywroc_konfiguracje "${2:-}" "${3:-php}" ;;
  inicjuj)
    PHPC=$(php_cli "${2:-php}"); sciezki_aplikacji; wymaga_konfiguracji
    OPCJE=(--inicjuj); [ "${3:-}" != po-utracie ] || OPCJE+=(--po-utracie)
    czyszczenie "$PHPC" "${OPCJE[@]}" || stop "inicjalizacja odrzucona" ;;
  cron-wlacz) wlacz_cron "${2:-php}" ;;
  cron-wylacz) sciezki; wylacz_cron ;;
  *) stop "nieznane polecenie" ;;
esac
