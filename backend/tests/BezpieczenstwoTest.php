<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt\Testy;

use KasiaDent\Kontakt\Aplikacja;
use KasiaDent\Kontakt\CronNieaktywny;
use KasiaDent\Kontakt\Dziennik;
use KasiaDent\Kontakt\Endpoint;
use KasiaDent\Kontakt\Konfiguracja;
use KasiaDent\Kontakt\Limity;
use KasiaDent\Kontakt\Magazyn;
use KasiaDent\Kontakt\MagazynNiedostepny;
use KasiaDent\Kontakt\BladWysylki;
use KasiaDent\Kontakt\Transport;
use KasiaDent\Kontakt\TransportZablokowany;
use KasiaDent\Kontakt\Zadanie;
use KasiaDent\Kontakt\Znacznik;

/** Konfiguracja produkcyjna (fikcyjna) w tablicy: wszystkie propozycje ustawione jawnie. */
function tablicaProdukcyjna(string $katalog): array
{
    mkdir($katalog . '/prywatne', 0777, true);
    mkdir($katalog . '/public_html', 0777, true);
    return [
        'srodowisko' => 'produkcja',
        'tajne_klucze' => [KLUCZ_A],
        'baza' => $katalog . '/prywatne/limity.sqlite',
        'dziennik_katalog' => $katalog . '/prywatne',
        'katalogi_publiczne' => [$katalog . '/public_html'],
        'dozwolone_hosty' => ['strona-produkcyjna.pl'],
        'smtp' => ['host' => 'smtp.dostawca.pl', 'port' => 587, 'secure' => 'tls', 'uzytkownik' => 'u', 'haslo' => 'h', 'od' => 'a@example.invalid', 'do' => 'b@example.invalid'],
        'limity' => [],             // wszystkie progi zatwierdzone w D-280 (wartości domyślne)
    ];
}

function odrzuca(array $w, string $fragmentKomunikatu, ?\Closure $rozszerzenia = null): void
{
    try {
        Konfiguracja::z($w, $rozszerzenia);
    } catch (\Throwable $e) {
        prawda(str_contains($e->getMessage(), $fragmentKomunikatu), 'komunikat „' . $e->getMessage() . '” nie zawiera „' . $fragmentKomunikatu . '”');
        return;
    }
    throw new \AssertionError('konfiguracja przyjęta, a powinna być odrzucona: ' . $fragmentKomunikatu);
}

test('konfiguracja: produkcja z jawnie ustawionymi progami jest przyjęta', function () {
    $w = tablicaProdukcyjna(katalogTmp());
    $k = Konfiguracja::z($w);
    rowne('produkcja', $k->srodowisko);
    rowne(true, $k->limity['cron_wymagany']);
});

test('konfiguracja: produkcja z wartościami domyślnymi używa tylko zatwierdzonych progów (D-280)', function () {
    $k = Konfiguracja::z(tablicaProdukcyjna(katalogTmp()));
    rowne(32768, $k->limity['max_rozmiar_zadania_b']);
    rowne([], Konfiguracja::niezatwierdzone(), 'brak parametrów niezatwierdzonych');
    // D-280: dokładnie 17 zatwierdzonych parametrów zabezpieczeń + pięć wcześniejszych (D-118, D-263)
    $d280 = ['max_rozmiar_zadania_b' => 32768, 'zadania_ip_10min' => 20, 'zadania_ip_24h' => 60, 'niepoprawne_ip_60min' => 10, 'presja_zadan_na_min' => 120,
        'tryb_obnizony_s' => 300, 'tryb_obnizony_zadania_ip_10min' => 3, 'tryb_obnizony_przerwa_s' => 300, 'bez_origin_wspolczynnik' => 0.5,
        'znacznik_max_wiek_s' => 7200, 'ipv6_prefiks' => 64, 'imie_max_znakow' => 100, 'email_max_znakow' => 254, 'telefon_max_znakow' => 40,
        'logi_retencja_dni' => 30, 'cron_max_cisza_s' => 180, 'cron_start_tolerancja_s' => 300];
    rowne(17, count($d280));
    foreach ($d280 as $klucz => $wartosc) {
        rowne($wartosc, Konfiguracja::ZATWIERDZONE[$klucz], $klucz);
    }
    rowne(['min_czas_wypelnienia_s' => 3, 'wysylki_ip_60min' => 3, 'wysylki_ip_24h' => 5, 'wysylki_globalnie_24h' => 100, 'wiadomosc_max_znakow' => 2000] + $d280, Konfiguracja::ZATWIERDZONE);
    rowne(['cron_max_cisza_s', 'cron_start_tolerancja_s'], Konfiguracja::WARUNKOWE);
});

test('konfiguracja: mechanizm propozycji – nowy niezatwierdzony próg wymaga jawnej wartości w produkcji', function () {
    $w = tablicaProdukcyjna(katalogTmp());
    odrzucaZPropozycja($w, ['nowy_prog' => 5], 'limity.brak_jawnej_wartosci.nowy_prog');
    $z = $w;
    $z['limity']['nowy_prog'] = 7;
    rowne(7, Konfiguracja::z($z, null, ['nowy_prog' => 5])->limity['nowy_prog']);
});

function odrzucaZPropozycja(array $w, array $propozycje, string $fragment): void
{
    try {
        Konfiguracja::z($w, null, $propozycje);
    } catch (\Throwable $e) {
        prawda(str_contains($e->getMessage(), $fragment), $e->getMessage());
        return;
    }
    throw new \AssertionError('przyjęto: ' . $fragment);
}

test('konfiguracja: produkcja nie pozwala zmienić żadnej wartości zatwierdzonej (D-118, D-263, D-280); test pozwala', function () {
    $w = tablicaProdukcyjna(katalogTmp());
    $zakresy = Konfiguracja::zakresy();
    foreach (Konfiguracja::ZATWIERDZONE as $klucz => $wartosc) {
        $z = $w;
        $z['limity'][$klucz] = $wartosc;           // taka sama wartość jest dozwolona
        Konfiguracja::z($z);
        [$min] = $zakresy[$klucz];
        $inna = is_float($wartosc) ? 0.25 : ($wartosc - 1 >= $min ? $wartosc - 1 : $wartosc + 1);
        $z['limity'][$klucz] = $inna;
        odrzuca($z, 'limity.zatwierdzona_wartosc_zmieniona.' . $klucz);
    }
    $k = konfig(['limity' => ['wysylki_ip_60min' => 2]]);
    rowne(2, $k->limity['wysylki_ip_60min'], 'w teście wartości można nadpisywać (tylko lokalne testy)');
});

test('konfiguracja: zakresy, typy i spójność progów', function () {
    $w = tablicaProdukcyjna(katalogTmp());
    foreach ([
        ['zadania_ip_10min', 0], ['zadania_ip_10min', 1.5], ['zadania_ip_10min', '20'], ['zadania_ip_10min', null], ['zadania_ip_10min', true],
        ['tryb_obnizony_zadania_ip_10min', 2], ['bez_origin_wspolczynnik', 0.0], ['bez_origin_wspolczynnik', 1.5], ['bez_origin_wspolczynnik', 'a'],
        ['ipv6_prefiks', 8], ['ipv6_prefiks', 200], ['max_rozmiar_zadania_b', 10], ['znacznik_max_wiek_s', 1], ['cron_max_cisza_s', 5],
        ['logi_retencja_dni', 0], ['tryb_obnizony_zadania_ip_10min', 100], ['znacznik_max_wiek_s', 59],
    ] as [$klucz, $wartosc]) {
        $z = $w;
        $z['limity'][$klucz] = $wartosc;
        odrzuca($z, 'limity.');
    }
    $z = $w;
    $z['limity'] = 'nie-tablica';
    odrzuca($z, 'limity');
    $z = $w;
    $z['limity']['nieznany'] = 1;
    odrzuca($z, 'limity.nieznany_klucz');
    // niespójność: 6 wysyłek / 60 min > 5 / 24 h
    $z = konfigTablicaTest();
    $z['limity'] = ['wysylki_ip_60min' => 6];
    odrzuca($z, 'limity.niespojne.wysylki_ip_60min');
    $z['limity'] = ['zadania_ip_10min' => 50, 'zadania_ip_24h' => 40];
    odrzuca($z, 'limity.niespojne.zadania_ip_10min');
});

function konfigTablicaTest(): array
{
    $k = katalogTmp();
    return [
        'srodowisko' => 'test', 'tajne_klucze' => [KLUCZ_A], 'baza' => $k . '/l.sqlite', 'dozwolone_hosty' => ['127.0.0.1'],
        'smtp' => ['host' => '127.0.0.1', 'port' => 2525, 'secure' => 'none', 'od' => 'a@example.invalid', 'do' => 'b@example.invalid'],
    ];
}

test('konfiguracja: ścieżki – bezwzględne, bez „..”, poza katalogiem publicznym', function () {
    $katalog = katalogTmp();
    $w = tablicaProdukcyjna($katalog);
    $z = $w;
    $z['baza'] = $katalog . '/public_html/limity.sqlite';
    odrzuca($z, 'baza_w_katalogu_publicznym');
    $z = $w;
    $z['baza'] = $katalog . '/public_html/../public_html/x/limity.sqlite';
    odrzuca($z, 'baza');
    $z = $w;
    $z['dziennik_katalog'] = $katalog . '/public_html';
    odrzuca($z, 'dziennik_katalog_w_katalogu_publicznym');
    $z = $w;
    $z['baza'] = 'limity.sqlite';
    odrzuca($z, 'baza');
    $z = $w;
    $z['baza'] = $katalog . '/prywatne/../prywatne/limity.sqlite';
    odrzuca($z, 'baza');
    $z = $w;
    $z['baza'] = $katalog . '/nie-ma-takiego/limity.sqlite';
    odrzuca($z, 'baza_katalog_nie_istnieje');
    $z = $w;
    unset($z['dziennik_katalog']);
    odrzuca($z, 'dziennik_katalog');
    $z = $w;
    $z['katalogi_publiczne'] = [];
    odrzuca($z, 'katalogi_publiczne');
    $z['katalogi_publiczne'] = ['wzgledna/sciezka'];
    odrzuca($z, 'katalogi_publiczne');
    $z = $w;
    $z['baza'] = "/tmp/a\0b.sqlite";
    odrzuca($z, 'baza');
});

test('konfiguracja: plik produkcyjny w katalogu publicznym jest odrzucony; poza nim wczytany', function () {
    $katalog = katalogTmp();
    $w = tablicaProdukcyjna($katalog);
    $eksport = '<?php return ' . var_export($w, true) . ';';
    file_put_contents($katalog . '/public_html/konfiguracja.php', $eksport);
    file_put_contents($katalog . '/prywatne/konfiguracja.php', $eksport);
    wyjatek(fn () => Konfiguracja::zPliku($katalog . '/public_html/konfiguracja.php'), \InvalidArgumentException::class, 'plik w public');
    if (DIRECTORY_SEPARATOR === '/') {
        chmod($katalog . '/prywatne/konfiguracja.php', 0644);
        wyjatek(fn () => Konfiguracja::zPliku($katalog . '/prywatne/konfiguracja.php'), \InvalidArgumentException::class, 'czytelny dla wszystkich');
        chmod($katalog . '/prywatne/konfiguracja.php', 0600);
    }
    rowne('produkcja', Konfiguracja::zPliku($katalog . '/prywatne/konfiguracja.php')->srodowisko);
    wyjatek(fn () => Konfiguracja::zPliku($katalog . '/brak.php'), \RuntimeException::class);
    file_put_contents($katalog . '/zly.php', '<?php return 5;');
    wyjatek(fn () => Konfiguracja::zPliku($katalog . '/zly.php'), \RuntimeException::class);
});

test('konfiguracja: produkcja – hosty, SMTP i cron', function () {
    $w = tablicaProdukcyjna(katalogTmp());
    foreach (['localhost', '127.0.0.1', 'a.localhost', 'host.example', 'x.invalid'] as $h) {
        $z = $w;
        $z['dozwolone_hosty'] = [$h];
        odrzuca($z, 'dozwolone_hosty_produkcja');
    }
    foreach (['localhost', '127.0.0.1', 'smtp.test.invalid'] as $h) {
        $z = $w;
        $z['smtp']['host'] = $h;
        odrzuca($z, 'smtp.host_produkcja');
    }
    $z = $w;
    $z['smtp']['secure'] = 'none';
    odrzuca($z, 'smtp.produkcja_wymaga');
    $z = $w;
    $z['smtp']['uzytkownik'] = '';
    odrzuca($z, 'smtp.produkcja_wymaga');
    $z = $w;
    $z['smtp']['haslo'] = '';
    odrzuca($z, 'smtp.produkcja_wymaga');
    foreach ([['od', "a@example.invalid\r\nBcc: x@example.invalid"], ['do', 'nie-adres'], ['od', ''], ['host', "smtp.x\r\nEvil"]] as [$pole, $wartosc]) {
        $z = $w;
        $z['smtp'][$pole] = $wartosc;
        odrzuca($z, 'smtp.');
    }
    $z = $w;
    $z['smtp']['port'] = 70000;
    odrzuca($z, 'smtp.secure');
    $z = $w;
    $z['smtp']['secure'] = 'starttls-niby';
    odrzuca($z, 'smtp.secure');
    $z = $w;
    $z['cron_wymagany'] = false;
    odrzuca($z, 'cron_wymagany');
    $z['cron_wymagany'] = 'tak';
    odrzuca($z, 'cron_wymagany');
});

test('konfiguracja: klucze – za krótkie, niebase64, powtórzone, zbyt wiele, o niskiej różnorodności', function () {
    $w = tablicaProdukcyjna(katalogTmp());
    foreach ([[], ['!!!nie-base64!!!'], [base64_encode(str_repeat('a', 40))], [base64_encode(random_bytes(16))], [KLUCZ_A, KLUCZ_A], [KLUCZ_A, KLUCZ_B, base64_encode(random_bytes(40))], [123]] as $klucze) {
        $z = $w;
        $z['tajne_klucze'] = $klucze;
        odrzuca($z, 'tajne_klucze');
    }
    $z = $w;
    $z['tajne_klucze'] = [KLUCZ_B, KLUCZ_A];
    rowne(2, count(Konfiguracja::z($z)->tajneKlucze), 'rotacja: dwa klucze');
});

test('konfiguracja: brak wymaganego rozszerzenia PHP', function () {
    $w = tablicaProdukcyjna(katalogTmp());
    foreach (Konfiguracja::ROZSZERZENIA as $brak) {
        odrzuca($w, 'brak_rozszerzenia_' . $brak, fn (string $r): bool => $r !== $brak);
    }
    prawda(PHP_VERSION_ID >= 80300);
});

test('konfiguracja: komunikaty wyjątków nie zawierają wartości (hasła, klucza, ścieżek)', function () {
    $katalog = katalogTmp();
    $w = tablicaProdukcyjna($katalog);
    $w['smtp']['haslo'] = 'SEKRETNE-HASLO-123';
    $w['smtp']['secure'] = 'none';
    $w['tajne_klucze'] = ['TAJNY-KLUCZ-BASE64-NIEPOPRAWNY'];
    foreach ([$w, ['tajne_klucze' => [KLUCZ_A]] + $w] as $z) {
        try {
            Konfiguracja::z($z);
        } catch (\Throwable $e) {
            foreach (['SEKRETNE', 'TAJNY-KLUCZ', $katalog, 'smtp.dostawca.pl'] as $zakazane) {
                prawda(!str_contains($e->getMessage(), $zakazane), $zakazane);
            }
        }
    }
});

function limityCron(?string $baza = null, array $nadpisania = []): array
{
    $baza ??= katalogTmp() . '/l.sqlite';
    $c = ['cron_wymagany' => true] + $nadpisania + Konfiguracja::ZATWIERDZONE + Konfiguracja::PROPOZYCJE;
    $m = new Magazyn($baza);
    return [new Limity($m, $c), $m, $baza, $c];
}

test('cron: pierwsze uruchomienie aplikacji – tolerancja 300 s, potem fail closed bez crona', function () {
    [$l] = limityCron();
    prawda($l->dopuscZadanie(['a'], T0, false)->ok, 'pierwsze żądanie');
    prawda($l->dopuscZadanie(['a'], T0 + 300, false)->ok, 'dokładnie na granicy tolerancji');
    wyjatek(fn () => $l->dopuscZadanie(['a'], T0 + 301, false), CronNieaktywny::class);
    wyjatek(fn () => $l->zarezerwujWysylke(['a'], T0 + 301), CronNieaktywny::class);
});

test('cron: pierwsze uruchomienie – cron uruchomiony w tolerancji utrzymuje działanie', function () {
    [$l, $m] = limityCron();
    $l->dopuscZadanie(['a'], T0, false);
    $m->czyscTeraz(T0 + 60);
    prawda($l->dopuscZadanie(['a'], T0 + 200, false)->ok);
    prawda($l->zarezerwujWysylke(['a'], T0 + 240)->ok);
});

test('cron: cisza dłuższa niż 180 s = fail closed; wznowienie crona przywraca działanie', function () {
    [$l, $m] = limityCron();
    $m->czyscTeraz(T0);
    prawda($l->dopuscZadanie(['a'], T0 + 180, false)->ok, 'granica 180 s');
    wyjatek(fn () => $l->dopuscZadanie(['a'], T0 + 181, false), CronNieaktywny::class);
    $m->czyscTeraz(T0 + 500);
    prawda($l->dopuscZadanie(['a'], T0 + 501, false)->ok, 'po wznowieniu');
});

test('cron: czyszczenie przy żądaniach NIE jest dowodem życia crona', function () {
    [$l, $m] = limityCron();
    $m->czyscTeraz(T0);
    for ($t = T0 + 10; $t <= T0 + 170; $t += 20) {
        $l->dopuscZadanie(['ip' . $t], $t, false);       // ruch podtrzymuje czyszczenie wpisów, ale nie znacznik crona
    }
    rowne((string) T0, $m->status(T0 + 171)['cron_ostatni']);
    wyjatek(fn () => $l->dopuscZadanie(['x'], T0 + 181, false), CronNieaktywny::class);
});

test('cron: restart aplikacji – stan pierwszego uruchomienia i crona przetrwa (nowe instancje, ten plik bazy)', function () {
    [$l, , $baza, $c] = limityCron();
    $l->dopuscZadanie(['a'], T0, false);
    $l2 = new Limity(new Magazyn($baza), $c);                         // „restart”
    wyjatek(fn () => $l2->dopuscZadanie(['a'], T0 + 301, false), CronNieaktywny::class, 'restart nie wydłuża tolerancji');
    (new Magazyn($baza))->czyscTeraz(T0 + 310);
    $l3 = new Limity(new Magazyn($baza), $c);
    prawda($l3->dopuscZadanie(['a'], T0 + 320, false)->ok);
    rowne((string) T0, (new Magazyn($baza))->status(T0 + 400)['pierwsze_uruchomienie']);
});

test('cron: kontrola wyłączona w środowisku testowym; w produkcji wymuszona konfiguracją', function () {
    [$l] = limity();
    prawda($l->dopuscZadanie(['a'], T0 + 10_000_000, false)->ok, 'bez kontroli (domyślnie w teście)');
    rowne(true, Konfiguracja::z(tablicaProdukcyjna(katalogTmp()))->limity['cron_wymagany']);
    rowne(false, konfig()->limity['cron_wymagany']);
    rowne(true, konfig(['cron_wymagany' => true])->limity['cron_wymagany']);
});

test('cron: awaria czyszczenia nie zapisuje znacznika życia (transakcja wycofana)', function () {
    [$l, $m, $baza] = limityCron();
    $m->czyscTeraz(T0);
    (new \PDO('sqlite:' . $baza))->exec('DROP TABLE zdarzenia');
    wyjatek(fn () => $m->czyscTeraz(T0 + 100), \Throwable::class);
    $meta = (new \PDO('sqlite:' . $baza))->query("SELECT v FROM meta WHERE k='cron_ostatni'")->fetchColumn();
    rowne((string) T0, $meta);
});

test('endpoint + cron: brak crona → 503, brak wysyłki, kod w dzienniku bez danych osobowych', function () {
    $katalog = katalogTmp();
    $k = konfig(['cron_wymagany' => true], $katalog);
    $zegar = new Zegar();
    $t = new AtrapaTransport();
    $e = new Endpoint($k, new Limity(new Magazyn($k->baza), $k->limity), new Znacznik($k->tajneKlucze), $t, new Dziennik($k->dziennikKatalog), $zegar->fn());
    rowne(200, $e->obsluz(zadanie(poprawnePola($k, $zegar->t)))->status, 'pierwsze uruchomienie');
    $zegar->t += 301;
    $r = $e->obsluz(zadanie(poprawnePola($k, $zegar->t)));
    rowne(503, $r->status);
    rowne('awaria', $r->dane['blad']);
    rowne(1, count($t->wyslane));
    $log = (string) file_get_contents(glob($katalog . '/kontakt-*.log')[0]);
    prawda(str_contains($log, ' cron_nieaktywny'));
    (new Magazyn($k->baza))->czyscTeraz($zegar->t);
    rowne(200, $e->obsluz(zadanie(poprawnePola($k, $zegar->t)))->status, 'po uruchomieniu crona');
});

test('SQLite: zablokowana baza (inny proces trzyma blokadę) → 503 bez wysyłki, bez wiszenia', function () {
    [$e, $t, $z, $k] = srodowisko();
    $blokada = new \PDO('sqlite:' . $k->baza);
    $blokada->exec('BEGIN EXCLUSIVE');
    $start = microtime(true);
    $r = $e->obsluz(zadanie(poprawnePola($k, $z->t)));
    $blokada->exec('ROLLBACK');
    rowne(503, $r->status);
    rowne(0, count($t->wyslane));
    prawda(microtime(true) - $start < 10, 'czas oczekiwania ograniczony (busy_timeout)');
    rowne(200, $e->obsluz(zadanie(poprawnePola($k, $z->t)))->status, 'po zwolnieniu blokady');
});

test('SQLite: uszkodzony plik bazy → wyjątek przy otwarciu (fail closed w punkcie wejścia)', function () {
    $katalog = katalogTmp();
    file_put_contents($katalog . '/zla.sqlite', str_repeat('to nie jest baza ', 400));
    wyjatek(fn () => new Magazyn($katalog . '/zla.sqlite'), \Throwable::class);
});

test('punkt wejścia: brak vendor/autoload i błąd konfiguracji → 503 JSON bez szczegółów i bez ścieżek', function () {
    $katalog = katalogTmp();
    foreach (['kontakt-wyslij.php', 'kontakt-znacznik.php'] as $plik) {
        $d = [1 => ['pipe', 'w'], 2 => ['pipe', 'w']];
        $p = proc_open([PHP_BINARY, __DIR__ . '/../public/' . $plik], $d, $rury, null, ['KD_KORZEN' => $katalog, 'REQUEST_METHOD' => 'GET', 'SystemRoot' => (string) getenv('SystemRoot')]);
        $o = (string) stream_get_contents($rury[1]);
        $b = (string) stream_get_contents($rury[2]);
        proc_close($p);
        rowne('{"ok":false,"blad":"awaria"}', trim($o), $plik);
        prawda(!str_contains($o . $b, $katalog), 'ścieżka w odpowiedzi');
    }
    mkdir($katalog . '/config', 0777, true);
    symlink_lub_kopia($katalog);
    file_put_contents($katalog . '/config/konfiguracja.php', '<?php return ["srodowisko" => "zle"];');
    $d = [1 => ['pipe', 'w'], 2 => ['pipe', 'w']];
    $p = proc_open([PHP_BINARY, __DIR__ . '/../public/kontakt-znacznik.php'], $d, $rury, null, ['KD_KORZEN' => $katalog, 'REQUEST_METHOD' => 'GET', 'SystemRoot' => (string) getenv('SystemRoot')]);
    $o = (string) stream_get_contents($rury[1]);
    proc_close($p);
    rowne('{"ok":false,"blad":"awaria"}', trim($o));
});

/** Minimalny autoload w katalogu tymczasowym, aby test dotarł do błędu konfiguracji (a nie do braku autoload). */
function symlink_lub_kopia(string $katalog): void
{
    mkdir($katalog . '/vendor', 0777, true);
    file_put_contents($katalog . '/vendor/autoload.php', '<?php require ' . var_export(realpath(__DIR__ . '/../vendor/autoload.php'), true) . ';');
}

test('presja globalna: tryb obniżony ma ograniczony czas i przerwę – nie da się go utrzymać bez końca', function () {
    [$l] = limity(null, ['presja_zadan_na_min' => 5, 'zadania_ip_10min' => 100, 'zadania_ip_24h' => 1000, 'tryb_obnizony_s' => 300, 'tryb_obnizony_przerwa_s' => 300]);
    $serie = function (int $t, string $prefiks) use ($l) {
        for ($i = 0; $i < 5; $i++) {
            $l->dopuscZadanie([$prefiks . $i], $t, false);
        }
    };
    $obnizony = function (int $t) use ($l): bool {
        for ($i = 0; $i < 4; $i++) {
            if (!$l->dopuscZadanie(['sonda' . $t], $t + $i, false)->ok) {
                return true;
            }
        }
        return false;
    };
    $serie(T0, 'a');
    prawda($obnizony(T0 + 1), 'tryb włączony');
    $serie(T0 + 310, 'b');                                   // presja trwa, ale trwa przerwa (do T0+600)
    prawda(!$obnizony(T0 + 320), 'brak ponownego włączenia w czasie przerwy');
    $serie(T0 + 620, 'c');
    prawda($obnizony(T0 + 621), 'po przerwie można włączyć ponownie');
});

test('presja globalna: tryb obniżony nikogo nie blokuje całkowicie – nowy IP przechodzi i wysyła', function () {
    [$l] = limity(null, ['presja_zadan_na_min' => 5, 'zadania_ip_10min' => 100, 'zadania_ip_24h' => 1000]);
    for ($i = 0; $i < 5; $i++) {
        $l->dopuscZadanie(['atak' . $i], T0, false);
    }
    for ($i = 0; $i < 3; $i++) {
        prawda($l->dopuscZadanie(['pacjent'], T0 + 1 + $i, false)->ok, "żądanie $i");
    }
    prawda($l->zarezerwujWysylke(['pacjent'], T0 + 5)->ok, 'wysyłka możliwa w trybie obniżonym');
    prawda($l->dopuscZadanie(['pacjent2'], T0 + 6, false)->ok);
});

test('znacznik: ponowne użycie tego samego znacznika nie omija limitów per IP', function () {
    [$e, $t, $z, $k] = srodowisko();
    $p = poprawnePola($k, $z->t);
    $wyniki = [];
    for ($i = 0; $i < 6; $i++) {
        $wyniki[] = $e->obsluz(zadanie($p))->status;
    }
    rowne([200, 200, 200, 429, 429, 429], $wyniki);
    rowne(3, count($t->wyslane));
});

test('znacznik: jeden znacznik i 105 różnych IP – globalny limit 100 / 24 h nadal obowiązuje', function () {
    [$e, $t, $z, $k] = srodowisko(['limity' => ['presja_zadan_na_min' => 100000]]);
    $p = poprawnePola($k, $z->t);
    $kody = [];
    for ($i = 0; $i < 105; $i++) {
        $kody[] = $e->obsluz(zadanie($p, ['adres' => '10.' . intdiv($i, 250) . '.' . ($i % 250) . '.1']))->status;
    }
    $licz = array_count_values($kody);
    rowne(100, $licz[200] ?? 0);
    rowne(5, $licz[429] ?? 0);
    rowne(100, count($t->wyslane));
});

test('znacznik: równoległe żądania z tym samym znacznikiem i IP – dokładnie 3 wysyłki', function () {
    $katalog = katalogTmp();
    $baza = $katalog . '/limity.sqlite';
    $k = konfig([], $katalog);
    new Magazyn($baza);
    $znacznik = (new Znacznik($k->tajneKlucze))->wystaw(T0 + 5 - 10);
    $start = (microtime(true) + 2.5) * 1e6;
    $procesy = [];
    for ($i = 0; $i < 12; $i++) {
        $d = [1 => ['pipe', 'w'], 2 => ['pipe', 'w']];
        $procesy[] = [proc_open([PHP_BINARY, __DIR__ . '/pracownik.php', $baza, 'endpoint', '203.0.113.50', (string) (T0 + 5), sprintf('%.0f', $start), $znacznik], $d, $rury), $rury];
    }
    $kody = [];
    foreach ($procesy as [$p, $rury]) {
        $kody[] = trim((string) stream_get_contents($rury[1]));
        stream_get_contents($rury[2]);
        proc_close($p);
    }
    $licz = array_count_values($kody);
    rowne(3, $licz['200'] ?? 0, json_encode($licz));
    rowne(9, $licz['429'] ?? 0, json_encode($licz));
});

test('współbieżność: limit żądań (zad) 20 / 10 min przy 30 równoległych procesach – dokładnie 20 przyjętych', function () {
    $katalog = katalogTmp();
    $baza = $katalog . '/l.sqlite';
    new Magazyn($baza);
    $start = (microtime(true) + 3) * 1e6;
    $procesy = [];
    for ($i = 0; $i < 30; $i++) {
        $d = [1 => ['pipe', 'w'], 2 => ['pipe', 'w']];
        $procesy[] = [proc_open([PHP_BINARY, __DIR__ . '/pracownik.php', $baza, 'zadanie', 'wspolny', (string) T0, sprintf('%.0f', $start)], $d, $rury), $rury];
    }
    $wyniki = [];
    foreach ($procesy as [$p, $rury]) {
        $wyniki[] = trim((string) stream_get_contents($rury[1]));
        stream_get_contents($rury[2]);
        proc_close($p);
    }
    $licz = array_count_values($wyniki);
    rowne(20, $licz['OK'] ?? 0, json_encode($licz));
    rowne(10, $licz['ODMOWA'] ?? 0, json_encode($licz));
});

test('Content-Type: akceptowany tylko application/x-www-form-urlencoded (wielkość liter i parametry dowolne)', function () {
    [$e, , $z, $k] = srodowisko(['limity' => ['zadania_ip_10min' => 1000, 'zadania_ip_24h' => 10000, 'niepoprawne_ip_60min' => 1000, 'presja_zadan_na_min' => 100000, 'wysylki_ip_60min' => 5]]);
    $p = poprawnePola($k, $z->t);
    foreach (['application/x-www-form-urlencoded', 'APPLICATION/X-WWW-FORM-URLENCODED; charset=UTF-8', ' application/x-www-form-urlencoded ;charset=utf-8'] as $typ) {
        $r = $e->obsluz(zadanie($p, ['typ' => $typ]));
        prawda($r->status !== 415, $typ);
    }
    foreach (['text/plain', 'multipart/form-data; boundary=abc', 'application/json', 'application/x-www-form-urlencoded-x', 'application/xml', 'x', ';application/x-www-form-urlencoded', ''] as $typ) {
        rowne(415, $e->obsluz(zadanie($p, ['typ' => $typ]))->status, $typ);
    }
});

test('rozmiar żądania: granica 32768 B, deklarowana długość i brak długości', function () {
    [$e, , $z, $k] = srodowisko(['limity' => ['zadania_ip_10min' => 1000, 'zadania_ip_24h' => 10000, 'niepoprawne_ip_60min' => 1000, 'presja_zadan_na_min' => 100000]]);
    $p = poprawnePola($k, $z->t);
    $cialo = http_build_query($p);
    $wypelnione = $cialo . '&x=' . str_repeat('a', 32768 - strlen($cialo) - 3);
    rowne(32768, strlen($wypelnione));
    rowne(200, $e->obsluz(zadanie($p, ['cialo' => $wypelnione]))->status, 'dokładnie 32768 B jest przyjęte (poprawne żądanie z dopełnieniem)');
    rowne(413, $e->obsluz(zadanie($p, ['cialo' => $wypelnione . 'a']))->status, '32769 B');
    rowne(413, $e->obsluz(zadanie($p, ['cialo' => 'a', 'dlugosc' => 32769]))->status, 'deklarowana > limit przy małym ciele');
    prawda($e->obsluz(zadanie($p, ['cialo' => $wypelnione, 'dlugosc' => 32768]))->status !== 413, 'deklarowana = limit');
    prawda($e->obsluz(zadanie($p, ['dlugosc' => null]))->status !== 413, 'brak Content-Length, małe ciało');
    rowne(413, $e->obsluz(zadanie($p, ['cialo' => str_repeat('a', 40000), 'dlugosc' => null]))->status, 'brak Content-Length, duże ciało');
    prawda($e->obsluz(zadanie($p, ['cialo' => str_repeat('a', 16385)]))->status !== 413, 'dawny limit 16 KB nie obowiązuje');
});

/** Pola formularza ze znakami 4-bajtowymi (emoji = 12 znaków po zakodowaniu procentowym). */
function polaEmoji(\KasiaDent\Kontakt\Konfiguracja $k, int $teraz, int $wiadomosc, int $imie = 5): array
{
    return poprawnePola($k, $teraz, 10, ['imie' => str_repeat("\u{1F600}", $imie), 'wiadomosc' => str_repeat("\u{1F600}", $wiadomosc)]);
}

test('Unicode: 2000 znaków 4-bajtowych (ok. 24 KB po zakodowaniu) przechodzi, 2001 jest odrzucone jako „limit”', function () {
    [$e, $t, $z, $k] = srodowisko(['limity' => ['zadania_ip_10min' => 1000, 'zadania_ip_24h' => 10000, 'niepoprawne_ip_60min' => 1000, 'presja_zadan_na_min' => 100000]]);
    $p = polaEmoji($k, $z->t, 2000);
    $rozmiar = strlen(http_build_query($p));
    prawda($rozmiar > 16384 && $rozmiar < 32768, "rozmiar $rozmiar B mieści się w nowym limicie (a nie w dawnym)");
    $r = $e->obsluz(zadanie($p));
    rowne(200, $r->status, $r->json());
    rowne(1, count($t->wyslane));
    prawda(str_contains($t->wyslane[0]['tresc'], str_repeat("\u{1F600}", 2000)), 'treść dotarła w całości, bez obcinania');
    $r = $e->obsluz(zadanie(polaEmoji($k, $z->t, 2001)));
    rowne(422, $r->status);
    rowne(['wiadomosc' => 'limit'], $r->dane['pola']);
});

test('Unicode: najgorszy legalny przypadek (wszystkie pola na maksimum, znaki 4-bajtowe) mieści się w limicie z zapasem', function () {
    [$e, $t, $z, $k] = srodowisko();
    $p = poprawnePola($k, $z->t, 10, [
        'imie' => str_repeat("\u{1F600}", 100),
        'email' => str_repeat('a', 64) . '@' . str_repeat('b', 63) . '.' . str_repeat('c', 63) . '.' . str_repeat('d', 57) . '.com',   // 254 znaki
        'telefon' => '+48' . str_repeat(' ', 28) . '123456789',                                                                   // 40 znaków
        'wiadomosc' => str_repeat("\u{1F600}", 2000),
    ]);
    $rozmiar = strlen(http_build_query($p));
    prawda($rozmiar < 32768 - 4000, "rozmiar $rozmiar B – zapas co najmniej 4 KB");
    rowne(200, $e->obsluz(zadanie($p))->status);
    rowne(1, count($t->wyslane));
});

test('Unicode: polskie znaki i znaki niewidoczne przechodzą; nieprawidłowy UTF-8 odrzucony; limit w punktach kodowych', function () {
    [$e, $t, $z, $k] = srodowisko(['limity' => ['zadania_ip_10min' => 1000, 'zadania_ip_24h' => 10000, 'niepoprawne_ip_60min' => 1000, 'presja_zadan_na_min' => 100000, 'wysylki_ip_60min' => 5]]);
    $p = poprawnePola($k, $z->t, 10, ['imie' => 'Zażółć Gęślą Jaźń', 'wiadomosc' => str_repeat('ąęłńóśźż', 250)]);
    rowne(200, $e->obsluz(zadanie($p))->status, '2000 polskich znaków');
    $r = $e->obsluz(zadanie(poprawnePola($k, $z->t, 10, ['wiadomosc' => str_repeat('ą', 2001)])));
    rowne(['wiadomosc' => 'limit'], $r->dane['pola']);
    $zly = str_replace('wiadomosc=x', 'wiadomosc=%C3%28', http_build_query(poprawnePola($k, $z->t, 10, ['wiadomosc' => 'x'])));
    $r = $e->obsluz(zadanie([], ['cialo' => $zly]));
    rowne(422, $r->status);
    rowne(['wiadomosc' => 'format'], $r->dane['pola']);
    $r = $e->obsluz(zadanie(poprawnePola($k, $z->t, 10, ['imie' => "Jan\u{200B}Kowalski", 'wiadomosc' => "שלום \u{202E} test"])));
    rowne(200, $r->status);
    prawda(!str_contains($t->wyslane[count($t->wyslane) - 1]['temat'], 'Jan'), 'temat bez danych osobowych');
});

test('rozmiar żądania: odrzucenie przed zapisem w bazie (413 / 415 nie tworzą wpisów)', function () {
    [$e, , $z, $k] = srodowisko();
    $p = poprawnePola($k, $z->t);
    $e->obsluz(zadanie($p, ['cialo' => str_repeat('a', 40000)]));
    $e->obsluz(zadanie($p, ['typ' => 'application/json']));
    $e->obsluz(zadanie($p, ['metoda' => 'PUT']));
    $e->obsluz(zadanie($p, ['origin' => 'https://zly.example']));
    rowne(0, liczWpisy($k->baza), 'tanie kontrole nie zużywają pamięci ani limitów');
});

test('granice okien żądań: 20 / 10 min – 21. w ciągu 599 s odrzucone, po 600 s przyjęte', function () {
    [$l] = limity();
    for ($i = 0; $i < 20; $i++) {
        prawda($l->dopuscZadanie(['a'], T0, false)->ok);
    }
    prawda(!$l->dopuscZadanie(['a'], T0 + 599, false)->ok);
    prawda($l->dopuscZadanie(['a'], T0 + 600, false)->ok);
});

test('restart aplikacji: limity wysyłek zachowane po utworzeniu nowych obiektów na tym samym pliku', function () {
    $katalog = katalogTmp();
    $k = konfig([], $katalog);
    $zegar = new Zegar();
    $utworz = fn (AtrapaTransport $t) => new Endpoint($k, new Limity(new Magazyn($k->baza), $k->limity), new Znacznik($k->tajneKlucze), $t, new Dziennik($k->dziennikKatalog), $zegar->fn());
    for ($i = 0; $i < 3; $i++) {
        rowne(200, $utworz(new AtrapaTransport())->obsluz(zadanie(poprawnePola($k, $zegar->t)))->status);
    }
    rowne(429, $utworz(new AtrapaTransport())->obsluz(zadanie(poprawnePola($k, $zegar->t)))->status);
});

final class TransportZSekretem implements Transport
{
    public function wyslij(string $temat, string $tresc, string $replyTo): void
    {
        throw new \RuntimeException('535 Authentication failed for haslo=SEKRETNE-HASLO-SMTP user=admin@example.invalid');
    }
}

test('błędy SMTP: szczegóły (hasło, serwer) nie trafiają do odpowiedzi ani dziennika', function () {
    $katalog = katalogTmp();
    $k = konfig([], $katalog);
    $zegar = new Zegar();
    $e = new Endpoint($k, new Limity(new Magazyn($k->baza), $k->limity), new Znacznik($k->tajneKlucze), new TransportZSekretem(), new Dziennik($k->dziennikKatalog), $zegar->fn());
    $r = $e->obsluz(zadanie(poprawnePola($k, $zegar->t)));
    rowne(503, $r->status);
    rowne('{"ok":false,"blad":"wysylka"}', $r->json());
    $log = (string) file_get_contents(glob($katalog . '/kontakt-*.log')[0]);
    foreach (['SEKRETNE', 'Authentication', 'admin@', 'jan.testowy'] as $zakazane) {
        prawda(!str_contains($log . $r->json(), $zakazane), $zakazane);
    }
    prawda(str_contains($log, ' smtp_blad'));
});

test('licencje i zależności: composer.lock zgodny z composer.json, PHPMailer 7.4.1 LGPL-2.1-only', function () {
    $json = json_decode((string) file_get_contents(__DIR__ . '/../composer.json'), true);
    $lock = json_decode((string) file_get_contents(__DIR__ . '/../composer.lock'), true);
    rowne('7.4.1', $json['require']['phpmailer/phpmailer']);
    rowne(1, count($lock['packages']), 'dokładnie jedna zależność produkcyjna');
    rowne('phpmailer/phpmailer', $lock['packages'][0]['name']);
    rowne('7.4.1', ltrim($lock['packages'][0]['version'], 'v'));
    rowne(['LGPL-2.1-only'], $lock['packages'][0]['license']);
    rowne([], $lock['packages-dev']);
    prawda(str_contains($lock['content-hash'], ''), 'hash obecny');
    $zainstalowane = json_decode((string) file_get_contents(__DIR__ . '/../vendor/composer/installed.json'), true);
    rowne('7.4.1', ltrim($zainstalowane['packages'][0]['version'], 'v'), 'vendor zgodny z lockiem');
});

test('kod: nie używa X-Forwarded-For ani innych nagłówków pośredniczących do ustalania IP', function () {
    foreach (glob(__DIR__ . '/../src/*.php') as $plik) {
        $kod = (string) file_get_contents($plik);
        foreach (['X_FORWARDED', 'FORWARDED_FOR', 'HTTP_CLIENT_IP', 'X_REAL_IP', 'CF_CONNECTING'] as $zakazane) {
            prawda(!str_contains($kod, $zakazane), basename($plik) . ' ' . $zakazane);
        }
    }
});

/* ---- Przegląd końcowy (2026-12-06): utrata / odtworzenie bazy SQLite i działanie crona ---- */

test('baza: utrata pliku → nowa baza oznaczona („utworzono”), zdarzenie magazyn_utworzony w dzienniku, limity od zera', function () {
    $katalog = katalogTmp();
    $k = konfig([], $katalog);
    $e1 = Aplikacja::endpoint($k, new AtrapaTransport());
    $log = fn () => implode('', array_map('file_get_contents', glob($katalog . '/kontakt-*.log') ?: []));
    rowne(1, substr_count($log(), ' magazyn_utworzony'), 'pierwsze utworzenie odnotowane');
    $m = new Magazyn($k->baza);
    prawda(!$m->utworzona(), 'istniejąca baza nie jest „nowa”');
    (new Limity($m, $k->limity))->zarezerwujWysylke(['a'], time());
    unset($m, $e1);
    gc_collect_cycles();
    prawda(@unlink($k->baza), 'usunięcie pliku bazy (symulacja utraty)');
    Aplikacja::endpoint($k, new AtrapaTransport());
    rowne(2, substr_count($log(), ' magazyn_utworzony'), 'odtworzenie odnotowane');
    rowne(0, liczWpisy($k->baza), 'limity od zera – udokumentowane ryzyko');
    prawda((new Magazyn($k->baza))->status(time())['utworzono'] !== null);
});

test('baza: plik 0 B (opróżniony) traktowany jak utrata – oznaczony i odnotowany', function () {
    $katalog = katalogTmp();
    file_put_contents($katalog . '/pusta.sqlite', '');
    $m = new Magazyn($katalog . '/pusta.sqlite');
    prawda($m->utworzona());
    prawda($m->status(T0)['utworzono'] !== null);
});

test('baza: brak tabeli meta (częściowe uszkodzenie) → schemat odtworzony i oznaczony; stan crona od nowa', function () {
    [$l, $m, $baza, $c] = limityCron();
    $m->czyscTeraz(T0);
    (new \PDO('sqlite:' . $baza))->exec('DROP TABLE meta');
    $m2 = new Magazyn($baza);
    prawda($m2->utworzona(), 'brak meta = baza odtworzona');
    $l2 = new Limity($m2, $c);
    prawda($l2->dopuscZadanie(['a'], T0 + 1000, false)->ok, 'nowe okno tolerancji startowej');
    wyjatek(fn () => $l2->dopuscZadanie(['a'], T0 + 1301, false), CronNieaktywny::class, 'bez crona najwyżej 300 s');
});

test('baza: utrata bazy przy niedziałającym cronie → najwyżej 300 s działania, potem 503 bez wysyłki', function () {
    $katalog = katalogTmp();
    $k = konfig(['cron_wymagany' => true], $katalog);
    $zegar = new Zegar();
    $t = new AtrapaTransport();
    $nowy = fn () => new Endpoint($k, new Limity(new Magazyn($k->baza), $k->limity), new Znacznik($k->tajneKlucze), $t, new Dziennik($k->dziennikKatalog), $zegar->fn());
    (new Magazyn($k->baza))->czyscTeraz($zegar->t);
    rowne(200, $nowy()->obsluz(zadanie(poprawnePola($k, $zegar->t)))->status);
    gc_collect_cycles();
    prawda(@unlink($k->baza), 'utrata bazy');
    $zegar->t += 1000;                                   // cron nie działa od dawna
    rowne(200, $nowy()->obsluz(zadanie(poprawnePola($k, $zegar->t, 10, ['email' => 'inny@example.invalid'])))->status, 'okno tolerancji po odtworzeniu');
    $zegar->t += 301;
    $r = $nowy()->obsluz(zadanie(poprawnePola($k, $zegar->t)));
    rowne(503, $r->status, 'fail closed po 300 s');
    rowne(2, count($t->wyslane), 'brak wysyłki po upływie tolerancji');
});

test('baza: odtworzenie ze starszej kopii → 503 do najbliższego crona; wpisy starsze niż 24 h usunięte przy pierwszym żądaniu', function () {
    [$l, $m, $baza, $c] = limityCron();
    $m->czyscTeraz(T0);
    $l->zarezerwujWysylke(['a'], T0 + 10);
    gc_collect_cycles();
    $kopia = $baza . '.kopia';
    prawda(copy($baza, $kopia), 'kopia zapasowa');
    $teraz = T0 + 90000;                                 // kopia przywrócona po ponad dobie
    (new Magazyn($baza))->czyscTeraz($teraz - 30);       // cron działał na „bieżącej” bazie
    gc_collect_cycles();
    prawda(copy($kopia, $baza), 'przywrócenie kopii');
    $m2 = new Magazyn($baza);
    prawda(!$m2->utworzona(), 'kopia ma schemat – nie jest „nowa”');
    $l2 = new Limity($m2, $c);
    wyjatek(fn () => $l2->dopuscZadanie(['b'], $teraz, false), CronNieaktywny::class, 'znacznik crona z kopii – fail closed');
    $m2->czyscTeraz($teraz + 5);                         // najbliższe uruchomienie crona (≤ 60 s)
    rowne(0, liczWpisy($baza), 'wpisy spoza okna 24 h usunięte');
    prawda($l2->dopuscZadanie(['b'], $teraz + 6, false)->ok, 'po cronie działa');
});

test('cron: inna ścieżka bazy w cronie niż w aplikacji → aplikacja fail closed po tolerancji startowej', function () {
    [$l] = limityCron();
    $inna = new Magazyn(katalogTmp() . '/inna.sqlite');
    prawda($l->dopuscZadanie(['a'], T0, false)->ok);
    $inna->czyscTeraz(T0 + 60);
    $inna->czyscTeraz(T0 + 120);
    wyjatek(fn () => $l->dopuscZadanie(['a'], T0 + 301, false), CronNieaktywny::class);
});

test('dziennik: pliki dzienne; retencja 30 dni dotrzymana z dokładnością do doby (bez plików miesięcznych do ok. 61 dni)', function () {
    $katalog = katalogTmp();
    $d = new Dziennik($katalog);
    $teraz = gmmktime(12, 0, 0, 3, 31, 2027);
    foreach ([0, 29, 30, 31, 45] as $dni) {
        $d->zdarzenie('test', $teraz - $dni * 86400);
    }
    $pliki = fn () => array_map('basename', glob($katalog . '/kontakt-*.log'));
    rowne(5, count($pliki()), 'pięć plików dziennych');
    prawda(in_array('kontakt-2027-03-31.log', $pliki(), true));
    rowne(2, $d->czysc(30, $teraz), 'usunięte doby w całości starsze niż 30 dni (31 i 45 dni)');
    rowne(['kontakt-2027-03-01.log', 'kontakt-2027-03-02.log', 'kontakt-2027-03-31.log'], $pliki());
    foreach (glob($katalog . '/kontakt-*.log') as $p) {
        foreach (file($p, FILE_IGNORE_NEW_LINES) as $wiersz) {
            $wiek = $teraz - strtotime(substr($wiersz, 0, 20));
            prawda($wiek <= 30 * 86400 + 86400, 'najstarszy wpis ≤ 30 dni + doba (cron co minutę)');
        }
    }
    file_put_contents($katalog . '/kontakt-2027-01.log', "stary\n");
    touch($katalog . '/kontakt-2027-01.log', $teraz - 40 * 86400);
    rowne(1, $d->czysc(30, $teraz), 'dawny plik miesięczny – wg daty modyfikacji');
});

/* ---- Tryb ścisły (produkcja): świadoma inicjalizacja a nieoczekiwana utrata bazy ---- */

function dziennikTekst(string $katalog): string
{
    $t = '';
    foreach (glob($katalog . '/kontakt-*.log') ?: [] as $p) {
        $t .= (string) file_get_contents($p);
    }
    return $t;
}

/** Konfiguracja produkcyjna w katalogu tymczasowym: [Konfiguracja, katalog prywatny]. */
function produkcja(): array
{
    $katalog = katalogTmp();
    return [Konfiguracja::z(tablicaProdukcyjna($katalog)), $katalog . '/prywatne'];
}

function kodNiedostepnosci(callable $f): string
{
    try {
        $f();
    } catch (MagazynNiedostepny $e) {
        return $e->getMessage();
    }
    throw new \AssertionError('oczekiwano MagazynNiedostepny');
}

function kodOdmowy(callable $f): string
{
    try {
        $f();
    } catch (\RuntimeException $e) {
        prawda(!($e instanceof MagazynNiedostepny), 'odmowa inicjalizacji to nie niedostępność');
        return $e->getMessage();
    }
    throw new \AssertionError('oczekiwano odmowy inicjalizacji');
}

test('tryb ścisły: produkcja bez bazy → magazyn_niezainicjowany, zdarzenie w dzienniku, baza NIE jest tworzona', function () {
    [$k, $prywatne] = produkcja();
    rowne('magazyn_niezainicjowany', kodNiedostepnosci(fn () => Aplikacja::endpoint($k, new AtrapaTransport())));
    prawda(!file_exists($k->baza), 'brak automatycznego utworzenia bazy');
    prawda(!file_exists($k->baza . '.instalacja'), 'brak znacznika');
    prawda(str_contains(dziennikTekst($prywatne), 'magazyn_niezainicjowany'), 'zdarzenie w dzienniku');
    prawda(!str_contains(dziennikTekst($prywatne), $prywatne), 'dziennik bez ścieżek');
});

test('tryb ścisły: świadoma inicjalizacja nowej instalacji → wysyłka działa; ponowna inicjalizacja odrzucona', function () {
    [$k, $prywatne] = produkcja();
    rowne('magazyn_zainicjowany', Magazyn::inicjuj($k->baza, false, T0));
    prawda(preg_match('/^[0-9a-f]{32}$/', trim((string) file_get_contents($k->baza . '.instalacja'))) === 1, 'znacznik instalacji');
    $m = new Magazyn($k->baza, true);
    prawda(!$m->utworzona(), 'tryb ścisły nie tworzy schematu');
    $s = $m->status(T0);
    rowne('nowa', $s['tryb_inicjalizacji']);
    rowne((string) T0, $s['zainicjowano']);
    unset($m);
    $t = new AtrapaTransport();
    $z = new Zegar();
    $e = Aplikacja::endpoint($k, $t, $z->fn());
    $r = $e->obsluz(zadanie(poprawnePola($k, $z->t), ['origin' => 'https://strona-produkcyjna.pl']));
    rowne(200, $r->status, $r->json());
    rowne(1, count($t->wyslane));
    unset($e);
    gc_collect_cycles();
    rowne('juz_zainicjowana', kodOdmowy(fn () => Magazyn::inicjuj($k->baza, false, T0 + 10)));
    rowne('juz_zainicjowana', kodOdmowy(fn () => Magazyn::inicjuj($k->baza, true, T0 + 10)), 'także z potwierdzeniem utraty');
    prawda(!str_contains(dziennikTekst($prywatne), 'magazyn_utworzony'), 'produkcja nie tworzy bazy sama');
});

test('tryb ścisły: nieoczekiwana utrata bazy (usunięta, 0 B, bez schematu) → magazyn_utracony, 503, baza NIE odtwarza się sama', function () {
    [$k, $prywatne] = produkcja();
    Magazyn::inicjuj($k->baza, false, T0);
    $t = new AtrapaTransport();
    $warianty = [
        'usunieta' => fn () => prawda(@unlink($k->baza), 'utrata bazy'),
        'pusta' => fn () => file_put_contents($k->baza, ''),
        'bez_schematu' => function () use ($k) {
            @unlink($k->baza);
            (new \PDO('sqlite:' . $k->baza))->exec('CREATE TABLE inna (x)');
        },
    ];
    foreach ($warianty as $nazwa => $uszkodz) {
        gc_collect_cycles();
        $uszkodz();
        gc_collect_cycles();
        rowne('magazyn_utracony', kodNiedostepnosci(fn () => Aplikacja::endpoint($k, $t)), $nazwa);
        rowne('magazyn_utracony', kodNiedostepnosci(fn () => Aplikacja::endpoint($k, $t)), $nazwa . ' – kolejne żądanie nadal zablokowane');
        prawda(!is_file($k->baza) || filesize($k->baza) === 0 || $nazwa === 'bez_schematu', $nazwa . ': plik nie został odtworzony');
        if ($nazwa === 'bez_schematu') {
            $p = new \PDO('sqlite:' . $k->baza);
            rowne(0, (int) $p->query("SELECT COUNT(*) FROM sqlite_master WHERE name IN ('zdarzenia','meta')")->fetchColumn(), 'schemat nie odtworzony');
            unset($p);
        }
    }
    rowne(0, count($t->wyslane), 'brak wysyłki');
    rowne(6, substr_count(dziennikTekst($prywatne), 'magazyn_utracony'), 'każde odrzucenie odnotowane');
});

test('tryb ścisły: po utracie inicjalizacja wymaga potwierdzenia (--po-utracie) i usunięcia starego pliku; nowy identyfikator', function () {
    [$k] = produkcja();
    Magazyn::inicjuj($k->baza, false, T0);
    $stary = trim((string) file_get_contents($k->baza . '.instalacja'));
    gc_collect_cycles();
    prawda(@unlink($k->baza), 'utrata bazy');
    rowne('utrata_wymaga_potwierdzenia', kodOdmowy(fn () => Magazyn::inicjuj($k->baza, false, T0 + 100)));
    prawda(!file_exists($k->baza), 'odmowa niczego nie tworzy');
    rowne('magazyn_odtworzony_po_utracie', Magazyn::inicjuj($k->baza, true, T0 + 100));
    $nowy = trim((string) file_get_contents($k->baza . '.instalacja'));
    prawda($nowy !== $stary, 'nowy identyfikator instalacji');
    $m = new Magazyn($k->baza, true);
    rowne('po_utracie', $m->status(T0 + 100)['tryb_inicjalizacji']);
    unset($m);
    // Uszkodzony plik pozostawiony na miejscu – administrator musi go świadomie usunąć lub przenieść.
    gc_collect_cycles();
    file_put_contents($k->baza, str_repeat('uszkodzona ', 300));
    wyjatek(fn () => Aplikacja::endpoint($k, new AtrapaTransport()), \Throwable::class, 'uszkodzona baza – fail closed');
    rowne('plik_bazy_istnieje', kodOdmowy(fn () => Magazyn::inicjuj($k->baza, true, T0 + 200)));
    rowne(str_repeat('uszkodzona ', 300), file_get_contents($k->baza), 'stary plik nienaruszony');
});

test('tryb ścisły: obca baza (inny identyfikator, brak lub błędny znacznik) → magazyn_obcy', function () {
    [$k] = produkcja();
    Magazyn::inicjuj($k->baza, false, T0);
    file_put_contents($k->baza . '.instalacja', str_repeat('0', 32) . "\n");
    rowne('magazyn_obcy', kodNiedostepnosci(fn () => new Magazyn($k->baza, true)), 'inny identyfikator');
    file_put_contents($k->baza . '.instalacja', 'nie-identyfikator');
    rowne('magazyn_obcy', kodNiedostepnosci(fn () => new Magazyn($k->baza, true)), 'błędny znacznik');
    gc_collect_cycles();
    prawda(@unlink($k->baza . '.instalacja'));
    rowne('magazyn_obcy', kodNiedostepnosci(fn () => Aplikacja::endpoint($k, new AtrapaTransport())), 'brak znacznika przy istniejącej bazie');
    rowne('plik_bazy_istnieje', kodOdmowy(fn () => Magazyn::inicjuj($k->baza, false, T0 + 10)), 'baza bez znacznika nie jest nadpisywana');
    // Baza ze środowiska testowego (tryb nieścisły) nie ma identyfikatora instalacji.
    [$k2] = produkcja();
    new Magazyn($k2->baza);
    rowne('magazyn_obcy', kodNiedostepnosci(fn () => new Magazyn($k2->baza, true)));
});

test('tryb ścisły: przywrócenie kopii bazy TEJ instalacji → otwiera się; ochrona crona działa jak dotychczas (503 do crona)', function () {
    [$k] = produkcja();
    Magazyn::inicjuj($k->baza, false, T0);
    (new Magazyn($k->baza, true))->czyscTeraz(T0);
    gc_collect_cycles();
    prawda(copy($k->baza, $k->baza . '.kopia'));
    $teraz = T0 + 90000;
    (new Magazyn($k->baza, true))->czyscTeraz($teraz - 30);
    gc_collect_cycles();
    prawda(copy($k->baza . '.kopia', $k->baza), 'przywrócenie kopii');
    $m = new Magazyn($k->baza, true);
    $l = new Limity($m, $k->limity);
    wyjatek(fn () => $l->dopuscZadanie(['b'], $teraz, false), CronNieaktywny::class, 'znacznik crona z kopii – fail closed');
    $m->czyscTeraz($teraz + 5);
    prawda($l->dopuscZadanie(['b'], $teraz + 6, false)->ok, 'po cronie działa');
});

test('środowisko testowe: baza nadal tworzona automatycznie (tryb nieścisły) i odnotowana', function () {
    $katalog = katalogTmp();
    $k = konfig([], $katalog);
    prawda($k->jestTest());
    Aplikacja::endpoint($k, new AtrapaTransport());
    prawda(is_file($k->baza), 'baza utworzona');
    prawda(!file_exists($k->baza . '.instalacja'), 'bez znacznika instalacji');
    prawda(str_contains(dziennikTekst($k->dziennikKatalog), 'magazyn_utworzony'));
});

test('tryb ścisły: punkt wejścia (produkcja) – brak lub utrata bazy → 503 „awaria” bez szczegółów; baza nie powstaje', function () {
    $katalog = katalogTmp();
    $w = tablicaProdukcyjna($katalog);
    mkdir($katalog . '/config', 0777, true);
    symlink_lub_kopia($katalog);
    file_put_contents($katalog . '/config/konfiguracja.php', '<?php return ' . var_export($w, true) . ';');
    $post = function () use ($katalog): string {
        $d = [0 => ['pipe', 'r'], 1 => ['pipe', 'w'], 2 => ['pipe', 'w']];
        $p = proc_open([PHP_BINARY, __DIR__ . '/../public/kontakt-wyslij.php'], $d, $rury, null, ['KD_KORZEN' => $katalog, 'REQUEST_METHOD' => 'POST',
            'CONTENT_TYPE' => 'application/x-www-form-urlencoded', 'HTTP_ORIGIN' => 'https://strona-produkcyjna.pl', 'REMOTE_ADDR' => '203.0.113.10',
            'SystemRoot' => (string) getenv('SystemRoot')]);
        fclose($rury[0]);
        $o = (string) stream_get_contents($rury[1]);
        $b = (string) stream_get_contents($rury[2]);
        proc_close($p);
        prawda(!str_contains($o . $b, $katalog), 'ścieżka w odpowiedzi');
        return trim($o);
    };
    rowne('{"ok":false,"blad":"awaria"}', $post(), 'przed inicjalizacją');
    prawda(!file_exists($w['baza']), 'baza nie powstała');
    Magazyn::inicjuj($w['baza'], false, time());
    gc_collect_cycles();
    prawda(@unlink($w['baza']), 'utrata bazy');
    rowne('{"ok":false,"blad":"awaria"}', $post(), 'po utracie');
    prawda(!file_exists($w['baza']), 'baza nie odtworzona automatycznie');
    prawda(str_contains(dziennikTekst($katalog . '/prywatne'), 'magazyn_utracony'));
});

test('blokada wysyłki (D-297): tylko test; produkcja odrzuca; transport bez połączenia', function () {
    $z = konfigTablicaTest();
    $z['smtp']['zablokowana'] = 'tak';
    odrzuca($z, 'smtp.zablokowana');
    $katalog = katalogTmp();
    $p = tablicaProdukcyjna($katalog);
    $p['smtp']['zablokowana'] = true;
    odrzuca($p, 'smtp.zablokowana');
    $p['smtp']['zablokowana'] = false;
    prawda(Konfiguracja::z($p, fn () => true)->smtp['zablokowana'] === false, 'produkcja z jawnym false');
    rowne(false, konfig()->smtp['zablokowana'], 'domyślnie wyłączona');
    // serwer nasłuchujący: zablokowany transport nie może się z nim połączyć
    $gniazdo = stream_socket_server('tcp://127.0.0.1:0', $nr, $opis);
    $port = (int) substr(strrchr(stream_socket_get_name($gniazdo, false), ':'), 1);
    $k = konfig(['smtp' => ['port' => $port, 'zablokowana' => true]]);
    $e = Aplikacja::endpoint($k);
    wyjatek(fn () => (new TransportZablokowany())->wyslij('t', 'x', 'a@example.invalid'), BladWysylki::class);
    $z = new Zegar();
    $e = Aplikacja::endpoint($k, null, $z->fn());
    $zn = (new Znacznik($k->tajneKlucze))->wystaw($z->t);
    $z->t += 10;
    $cialo = http_build_query(['imie' => 'Jan Testowy', 'email' => 'jan@example.invalid', 'telefon' => '500 000 000',
        'wiadomosc' => 'Test blokady – dane fikcyjne.', 'znacznik' => $zn, 'adres_www' => '']);
    $o = $e->obsluz(new Zadanie('POST', 'application/x-www-form-urlencoded', strlen($cialo), $cialo, 'http://127.0.0.1', null, '192.0.2.10'));
    rowne(503, $o->status, 'zgłoszenie kończy się błędem wysyłki');
    stream_set_blocking($gniazdo, false);
    prawda(@stream_socket_accept($gniazdo, 0) === false, 'brak próby połączenia z serwerem SMTP');
    fclose($gniazdo);
});
