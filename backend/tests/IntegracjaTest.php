<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt\Testy;

use KasiaDent\Kontakt\BladWysylki;
use KasiaDent\Kontakt\Dziennik;
use KasiaDent\Kontakt\Endpoint;
use KasiaDent\Kontakt\Limity;
use KasiaDent\Kontakt\Magazyn;
use KasiaDent\Kontakt\SmtpTransport;
use KasiaDent\Kontakt\Znacznik;

test('integracja SMTP: PHPMailer → lokalna atrapa; nagłówki, kodowanie, brak X-Mailer', function () {
    if (!is_file(__DIR__ . '/serwer-testowy-poczty.php')) {
        throw new Pominiecie('brak tests/serwer-testowy-poczty.php (plik przeniesiony do kwarantanny przez antywirus)');
    }
    $katalog = katalogTmp();
    [$proces, $port, $plik] = uruchomAtrapeSmtp($katalog);
    $k = konfig(['smtp' => ['port' => $port, 'od' => 'nadawca@example.invalid', 'do' => 'odbiorca@example.invalid']], $katalog);
    $zegar = new Zegar();
    $e = new Endpoint($k, new Limity(new Magazyn($k->baza), $k->limity), new Znacznik($k->tajneKlucze), new SmtpTransport($k->smtp), new Dziennik($k->dziennikKatalog), $zegar->fn());
    $r = $e->obsluz(zadanie(poprawnePola($k, $zegar->t, 10, ['imie' => 'Zażółć Gęślą', 'wiadomosc' => "Pierwsza linia\nDruga linia z ąęć"])));
    proc_close($proces);
    rowne(200, $r->status, $r->json());
    $odebrane = array_map('json_decode', file($plik, FILE_IGNORE_NEW_LINES), array_fill(0, 1, true));
    rowne(1, count($odebrane));
    $m = $odebrane[0];
    prawda(str_contains($m['mail'], '<nadawca@example.invalid>'));
    rowne(1, count($m['rcpt']));
    prawda(str_contains($m['rcpt'][0], '<odbiorca@example.invalid>'));
    $dane = $m['dane'];
    prawda(str_contains($dane, "Reply-To: <jan.testowy@example.invalid>") || str_contains($dane, 'Reply-To: jan.testowy@example.invalid'), 'Reply-To');
    prawda(str_contains($dane, 'To: odbiorca@example.invalid') || str_contains($dane, 'To: <odbiorca@example.invalid>'), 'To');
    prawda(str_contains($dane, 'From: nadawca@example.invalid') || str_contains($dane, 'From: <nadawca@example.invalid>'), 'From');
    prawda(!preg_match('/^X-Mailer:/mi', $dane), 'brak X-Mailer');
    prawda(!preg_match('/^Bcc:/mi', $dane), 'brak Bcc');
    prawda(preg_match('/^Subject: =\?UTF-8\?[BQ]\?/mi', $dane) === 1, 'temat zakodowany UTF-8');
    prawda(stripos($dane, 'Content-Type: text/plain; charset=UTF-8') !== false);
    prawda(stripos($dane, 'Content-Transfer-Encoding: quoted-printable') !== false);
    prawda(!str_contains($dane, '=0A'), 'podziały wierszy jako CRLF, nie zakodowane LF');
    $tresc = quoted_printable_decode(substr($dane, (int) strpos($dane, "\r\n\r\n") + 4));
    prawda(str_contains($tresc, '[TEST] Wiadomość z formularza testowego. To nie jest zgłoszenie pacjenta.'));
    prawda(str_contains($tresc, 'Imię: Zażółć Gęślą'));
    prawda(str_contains($tresc, "Druga linia z ąęć"));
});

test('integracja SMTP: niedostępny serwer → wyjątek BladWysylki, a endpoint 503 z zachowanym limitem', function () {
    $katalog = katalogTmp();
    $sock = stream_socket_server('tcp://127.0.0.1:0');
    $port = (int) substr((string) strrchr((string) stream_socket_get_name($sock, false), ':'), 1);
    fclose($sock);       // port zamknięty – połączenie zostanie odrzucone
    $k = konfig(['smtp' => ['port' => $port, 'limit_czasu' => 2]], $katalog);
    wyjatek(fn () => (new SmtpTransport($k->smtp))->wyslij('t', 'tresc', 'jan@example.invalid'), BladWysylki::class);
    $zegar = new Zegar();
    $e = new Endpoint($k, new Limity(new Magazyn($k->baza), $k->limity), new Znacznik($k->tajneKlucze), new SmtpTransport($k->smtp), new Dziennik($k->dziennikKatalog), $zegar->fn());
    $r = $e->obsluz(zadanie(poprawnePola($k, $zegar->t)));
    rowne(503, $r->status);
    rowne('wysylka', $r->dane['blad']);
    prawda(!str_contains($r->json(), (string) $port), 'brak szczegółów połączenia');
    rowne(1, liczWpisy($k->baza, "typ='wys'"), 'rezerwacja zachowana');
});

test('cron: bin/czyszczenie.php – usuwa wygasłe wpisy, wypisuje wyłącznie liczby, błąd konfiguracji = kod 1', function () {
    $katalog = katalogTmp();
    $konfPlik = $katalog . '/konfiguracja.php';
    $baza = $katalog . '/l.sqlite';
    $k = konfig([], $katalog);
    $m = new Magazyn($baza);
    $l = new Limity($m, $k->limity);
    $l->zarezerwujWysylke(['b'], time() - 100);      // aktualny (najpierw: rezerwacja czyści wygasłe wpisy względem swojego czasu)
    $l->zarezerwujWysylke(['a'], time() - 90000);    // wygasły
    file_put_contents($konfPlik, '<?php return ' . var_export([
        'srodowisko' => 'test', 'tajne_klucze' => [KLUCZ_A], 'baza' => $baza, 'dziennik_katalog' => $katalog,
        'dozwolone_hosty' => ['strona.example'],
        'smtp' => ['host' => '127.0.0.1', 'port' => 2525, 'secure' => 'none', 'od' => 'a@example.invalid', 'do' => 'b@example.invalid'],
    ], true) . ';');
    $uruchom = function (array $args, array $env) {
        $d = [1 => ['pipe', 'w'], 2 => ['pipe', 'w']];
        $p = proc_open([PHP_BINARY, __DIR__ . '/../bin/czyszczenie.php', ...$args], $d, $rury, null, $env + ['SystemRoot' => (string) getenv('SystemRoot')]);
        $o = stream_get_contents($rury[1]);
        $b = stream_get_contents($rury[2]);
        return [proc_close($p), trim($o), trim($b)];
    };
    [$kod, $wyjscie] = $uruchom([], ['KD_KONFIGURACJA' => $konfPlik]);
    rowne(0, $kod);
    prawda(preg_match('/^usuniete=2 max_wiek_s=\d+ logi_usuniete=0$/', $wyjscie) === 1, $wyjscie);
    rowne(2, liczWpisy($baza), 'zostały wpisy z okna');
    [$kod, $wyjscie] = $uruchom(['--status'], ['KD_KONFIGURACJA' => $konfPlik]);
    rowne(0, $kod);
    $s = json_decode($wyjscie, true);
    rowne(2, $s['wpisow']);
    [$kod, , $blad] = $uruchom([], ['KD_KONFIGURACJA' => $katalog . '/brak.php']);
    rowne(1, $kod);
    prawda(!str_contains($blad, $katalog), 'komunikat bez ścieżek');
});

test('cron: awaria czyszczenia (uszkodzona baza) → kod wyjścia 1', function () {
    $katalog = katalogTmp();
    file_put_contents($katalog . '/zla.sqlite', str_repeat('nie sqlite ', 500));
    $konfPlik = $katalog . '/konfiguracja.php';
    file_put_contents($konfPlik, '<?php return ' . var_export([
        'srodowisko' => 'test', 'tajne_klucze' => [KLUCZ_A], 'baza' => $katalog . '/zla.sqlite', 'dozwolone_hosty' => ['strona.example'],
        'smtp' => ['host' => '127.0.0.1', 'port' => 2525, 'secure' => 'none', 'od' => 'a@example.invalid', 'do' => 'b@example.invalid'],
    ], true) . ';');
    $d = [1 => ['pipe', 'w'], 2 => ['pipe', 'w']];
    $p = proc_open([PHP_BINARY, __DIR__ . '/../bin/czyszczenie.php'], $d, $rury, null, ['KD_KONFIGURACJA' => $konfPlik, 'SystemRoot' => (string) getenv('SystemRoot')]);
    stream_get_contents($rury[1]);
    stream_get_contents($rury[2]);
    rowne(1, proc_close($p));
});

test('cron (produkcja, tryb ścisły): nie tworzy bazy; --inicjuj / --po-utracie; utrata = kod 3 do świadomej interwencji', function () {
    $katalog = katalogTmp();
    $w = tablicaProdukcyjna($katalog);
    $baza = $w['baza'];
    $konfPlik = $katalog . '/konfiguracja.php';
    file_put_contents($konfPlik, '<?php return ' . var_export($w, true) . ';');
    $uruchom = function (array $args) use ($konfPlik) {
        $d = [1 => ['pipe', 'w'], 2 => ['pipe', 'w']];
        $p = proc_open([PHP_BINARY, __DIR__ . '/../bin/czyszczenie.php', ...$args], $d, $rury, null, ['KD_KONFIGURACJA' => $konfPlik, 'SystemRoot' => (string) getenv('SystemRoot')]);
        $o = stream_get_contents($rury[1]);
        $b = stream_get_contents($rury[2]);
        return [proc_close($p), trim($o), trim($b)];
    };
    [$kod, $o, $b] = $uruchom([]);
    rowne(3, $kod, 'brak bazy');
    prawda(str_contains($b, 'magazyn_niezainicjowany'), $b);
    prawda(!file_exists($baza), 'cron nie tworzy bazy');
    rowne(3, $uruchom(['--status'])[0], '--status też nie tworzy');
    [$kod, $o] = $uruchom(['--inicjuj']);
    rowne(0, $kod);
    rowne('magazyn_zainicjowany', $o);
    [$kod, , $b] = $uruchom(['--inicjuj']);
    rowne(4, $kod, 'ponowna inicjalizacja');
    prawda(str_contains($b, 'juz_zainicjowana'), $b);
    [$kod, $o] = $uruchom([]);
    rowne(0, $kod);
    prawda(preg_match('/^usuniete=0 max_wiek_s=0 logi_usuniete=0$/', $o) === 1, $o);
    prawda(@unlink($baza), 'utrata bazy');
    [$kod, , $b] = $uruchom([]);
    rowne(3, $kod, 'utrata bazy');
    prawda(str_contains($b, 'magazyn_utracony'), $b);
    prawda(!file_exists($baza), 'cron nie odtwarza bazy po utracie');
    [$kod, , $b] = $uruchom(['--inicjuj']);
    rowne(4, $kod, 'bez potwierdzenia utraty');
    prawda(str_contains($b, 'utrata_wymaga_potwierdzenia'), $b);
    [$kod, $o] = $uruchom(['--inicjuj', '--po-utracie']);
    rowne(0, $kod);
    rowne('magazyn_odtworzony_po_utracie', $o);
    [$kod, $o] = $uruchom(['--status']);
    rowne(0, $kod);
    rowne('po_utracie', json_decode($o, true)['tryb_inicjalizacji']);
    $log = implode('', array_map('file_get_contents', glob($katalog . '/prywatne/kontakt-*.log')));
    foreach (['magazyn_niezainicjowany', 'magazyn_zainicjowany', 'magazyn_utracony', 'magazyn_odtworzony_po_utracie'] as $zd) {
        prawda(str_contains($log, $zd), 'dziennik: ' . $zd);
    }
    prawda(!str_contains($log . $b, $katalog), 'bez ścieżek');
});
