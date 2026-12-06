<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt\Testy;

use KasiaDent\Kontakt\Konfiguracja;
use KasiaDent\Kontakt\Limity;
use KasiaDent\Kontakt\Magazyn;

function limity(?string $baza = null, array $nadpisania = []): array
{
    $baza ??= katalogTmp() . '/l.sqlite';
    $m = new Magazyn($baza);
    return [new Limity($m, $nadpisania + Konfiguracja::ZATWIERDZONE + Konfiguracja::PROPOZYCJE), $m, $baza];
}

function liczWpisy(string $baza, string $warunek = '1=1'): int
{
    return (int) (new \PDO('sqlite:' . $baza))->query('SELECT COUNT(*) FROM zdarzenia WHERE ' . $warunek)->fetchColumn();
}

const T0 = 1_800_000_000;

test('limity: 3 wysyłki / 60 min z IP, czwarta odrzucona z Retry-After', function () {
    [$l] = limity();
    foreach ([0, 10, 20] as $dt) {
        prawda($l->zarezerwujWysylke(['a'], T0 + $dt)->ok);
    }
    $d = $l->zarezerwujWysylke(['a'], T0 + 30);
    prawda(!$d->ok);
    rowne('limit_wysylek', $d->kod);
    rowne(3600 - 30, $d->retryAfter, 'Retry-After do zwolnienia najstarszego wpisu');
});

test('limity: okno 60 min – granica dokładna (ts > teraz − okno)', function () {
    [$l] = limity();
    foreach ([0, 10, 20] as $dt) {
        $l->zarezerwujWysylke(['a'], T0 + $dt);
    }
    prawda(!$l->zarezerwujWysylke(['a'], T0 + 3599)->ok, 'jeszcze w oknie');
    prawda($l->zarezerwujWysylke(['a'], T0 + 3600)->ok, 'wpis z T0 wyszedł z okna dokładnie po 3600 s');
});

test('limity: 5 wysyłek / 24 h z IP – granica pełnego okna', function () {
    [$l] = limity();
    foreach ([0, 4000, 8000, 12000, 16000] as $dt) {
        prawda($l->zarezerwujWysylke(['a'], T0 + $dt)->ok, "dt=$dt");
    }
    $d = $l->zarezerwujWysylke(['a'], T0 + 20000);
    prawda(!$d->ok);
    rowne(86400 - 20000, $d->retryAfter);
    prawda(!$l->zarezerwujWysylke(['a'], T0 + 86399)->ok, 'okno 24 h nie jest skrócone');
    prawda($l->zarezerwujWysylke(['a'], T0 + 86400)->ok, 'po pełnych 24 h');
});

test('limity: limit globalny 100 / 24 h obejmuje różne IP, wiersz globalny bez IP', function () {
    [$l, , $baza] = limity();
    for ($i = 0; $i < 100; $i++) {
        prawda($l->zarezerwujWysylke(['ip' . $i], T0 + $i)->ok, "i=$i");
    }
    $d = $l->zarezerwujWysylke(['nowe'], T0 + 200);
    prawda(!$d->ok);
    rowne('limit_wysylek', $d->kod);
    rowne(100, liczWpisy($baza, "typ='wys_g' AND ip IS NULL"));
    rowne(0, liczWpisy($baza, "typ='wys_g' AND ip IS NOT NULL"));
    prawda($l->zarezerwujWysylke(['nowe'], T0 + 86400)->ok, 'okno globalne też pełne 24 h; wpis T0 wygasł');
});

test('limity: różne IP mają osobne liczniki', function () {
    [$l] = limity();
    foreach (['a', 'b'] as $ip) {
        for ($i = 0; $i < 3; $i++) {
            prawda($l->zarezerwujWysylke([$ip], T0 + $i)->ok);
        }
        prawda(!$l->zarezerwujWysylke([$ip], T0 + 10)->ok);
    }
});

test('limity: poprzedni identyfikator IP (rotacja klucza) liczy się do limitu', function () {
    [$l] = limity();
    for ($i = 0; $i < 3; $i++) {
        $l->zarezerwujWysylke(['stary'], T0 + $i);
    }
    $d = $l->zarezerwujWysylke(['nowy', 'stary'], T0 + 5);
    prawda(!$d->ok);
});

test('limity: błędy walidacji nie zużywają limitu wysyłek (D-270)', function () {
    [$l] = limity(null, ['niepoprawne_ip_60min' => 1000]);
    for ($i = 0; $i < 9; $i++) {
        $l->zapiszNiepoprawne('a', T0 + $i);
    }
    for ($i = 0; $i < 3; $i++) {
        prawda($l->zarezerwujWysylke(['a'], T0 + 20 + $i)->ok);
    }
});

test('limity: niepoprawne żądania mają własny limit (10 / 60 min – propozycja)', function () {
    [$l] = limity();
    for ($i = 0; $i < 10; $i++) {
        prawda($l->dopuscZadanie(['a'], T0 + $i, false)->ok);
        $l->zapiszNiepoprawne('a', T0 + $i);
    }
    $d = $l->dopuscZadanie(['a'], T0 + 11, false);
    prawda(!$d->ok);
    rowne('limit_zadan', $d->kod);
});

test('limity: limit żądań 20 / 10 min i bez nagłówka Origin współczynnik 0,5', function () {
    [$l] = limity();
    for ($i = 0; $i < 20; $i++) {
        prawda($l->dopuscZadanie(['a'], T0 + $i, false)->ok);
    }
    prawda(!$l->dopuscZadanie(['a'], T0 + 30, false)->ok);
    [$l2] = limity();
    for ($i = 0; $i < 10; $i++) {
        prawda($l2->dopuscZadanie(['b'], T0 + $i, true)->ok, "bez origin i=$i");
    }
    prawda(!$l2->dopuscZadanie(['b'], T0 + 30, true)->ok);
});

test('limity: presja globalna włącza tryb obniżony, który po czasie wygasa', function () {
    [$l] = limity(null, ['presja_zadan_na_min' => 5, 'zadania_ip_10min' => 100, 'zadania_ip_24h' => 1000]);
    for ($i = 0; $i < 5; $i++) {
        prawda($l->dopuscZadanie(['ip' . $i], T0, false)->ok);
    }
    // tryb obniżony: 3 żądania / 10 min na IP
    for ($i = 0; $i < 3; $i++) {
        prawda($l->dopuscZadanie(['x'], T0 + 1 + $i, false)->ok, "x$i");
    }
    prawda(!$l->dopuscZadanie(['x'], T0 + 10, false)->ok, 'tryb obniżony ogranicza IP');
    prawda($l->dopuscZadanie(['y'], T0 + 400, false)->ok, 'po 300 s tryb wygasa');
});

test('czyszczenie: wpisy usuwane dopiero po wyjściu z okna 24 h (ts <= teraz − 86400)', function () {
    [$l, $m, $baza] = limity();
    $l->zarezerwujWysylke(['a'], T0);
    $w = $m->czyscTeraz(T0 + 86399);
    rowne(0, $w['usuniete'], 'nie wolno usuwać przed upływem pełnych 24 h');
    rowne(2, liczWpisy($baza));
    $w = $m->czyscTeraz(T0 + 86400);
    rowne(2, $w['usuniete']);
    rowne(86400, $w['max_wiek_s'], 'pomiar maksymalnego wieku wpisu');
    rowne(0, liczWpisy($baza));
});

test('czyszczenie: przy każdym żądaniu (dopuscZadanie i zarezerwujWysylke czyszczą wygasłe wpisy)', function () {
    [$l, , $baza] = limity();
    $l->zarezerwujWysylke(['a'], T0);
    $l->dopuscZadanie(['b'], T0 + 86400, false);
    rowne(0, liczWpisy($baza, 'ts = ' . T0), 'wpisy z T0 usunięte przy żądaniu');
});

test('czyszczenie: retencja operacyjna <= 24 h + 90 s przy crone co minutę', function () {
    [$l, $m] = limity();
    $l->zarezerwujWysylke(['a'], T0);
    $maks = 0;
    for ($t = T0 + 60; $t <= T0 + 86400 + 120; $t += 60) {      // cron co minutę, bez ruchu na stronie
        $w = $m->czyscTeraz($t);
        $maks = max($maks, $w['max_wiek_s']);
    }
    prawda($maks <= 86400 + 90, "max wiek $maks s");
    rowne($maks, (int) $m->status(T0 + 90000)['max_wiek_s_maks']);
});

test('magazyn: nie zapisuje surowych adresów ani treści; zapisuje tylko typ, skrót IP i czas', function () {
    [$l, , $baza] = limity();
    $l->zarezerwujWysylke(['0123456789abcdef0123456789abcdef'], T0);
    $pdo = new \PDO('sqlite:' . $baza);
    $kolumny = array_column($pdo->query("PRAGMA table_info(zdarzenia)")->fetchAll(\PDO::FETCH_NUM), 1);
    rowne(['id', 'typ', 'ip', 'ts'], $kolumny);
    prawda(!str_contains((string) file_get_contents($baza), '203.0.113'));
});

test('magazyn: usunięcie tabel powoduje wyjątek (podstawa fail closed)', function () {
    [$l, , $baza] = limity();
    (new \PDO('sqlite:' . $baza))->exec('DROP TABLE zdarzenia');
    wyjatek(fn () => $l->zarezerwujWysylke(['a'], T0), \Throwable::class);
});

test('współbieżność: 12 równoległych procesów, limit 3 / 60 min – dokładnie 3 przyjęte', function () {
    $katalog = katalogTmp();
    $baza = $katalog . '/l.sqlite';
    new Magazyn($baza);
    $start = (microtime(true) + 1.5) * 1e6;
    $procesy = [];
    for ($i = 0; $i < 12; $i++) {
        $d = [1 => ['pipe', 'w'], 2 => ['pipe', 'w']];
        $p = proc_open([PHP_BINARY, __DIR__ . '/pracownik.php', $baza, 'wysylka', 'wspolny', (string) T0, sprintf('%.0f', $start)], $d, $rury);
        $procesy[] = [$p, $rury];
    }
    $wyniki = [];
    foreach ($procesy as [$p, $rury]) {
        $wyniki[] = trim((string) stream_get_contents($rury[1]));
        proc_close($p);
    }
    $liczby = array_count_values($wyniki);
    rowne(3, $liczby['OK'] ?? 0, 'wyniki: ' . json_encode($liczby));
    rowne(9, $liczby['ODMOWA'] ?? 0, 'wyniki: ' . json_encode($liczby));
    rowne(3, liczWpisy($baza, "typ='wys'"));
    rowne(3, liczWpisy($baza, "typ='wys_g'"));
});
