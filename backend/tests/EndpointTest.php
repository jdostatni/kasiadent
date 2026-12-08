<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt\Testy;

use KasiaDent\Kontakt\Dziennik;
use KasiaDent\Kontakt\Endpoint;
use KasiaDent\Kontakt\Konfiguracja;
use KasiaDent\Kontakt\Limity;
use KasiaDent\Kontakt\Magazyn;
use KasiaDent\Kontakt\Wiadomosc;
use KasiaDent\Kontakt\Znacznik;

/** @return array{0:Endpoint,1:AtrapaTransport,2:Zegar,3:\KasiaDent\Kontakt\Konfiguracja,4:string} */
function srodowisko(array $konf = []): array
{
    $katalog = katalogTmp();
    $k = konfig($konf, $katalog);
    $zegar = new Zegar();
    $transport = new AtrapaTransport();
    $e = new Endpoint($k, new Limity(new Magazyn($k->baza), $k->limity), new Znacznik($k->tajneKlucze), $transport, new Dziennik($k->dziennikKatalog), $zegar->fn());
    return [$e, $transport, $zegar, $k, $katalog];
}

test('endpoint: poprawne żądanie wysyła jedną wiadomość z oznaczeniem TEST', function () {
    [$e, $t, $z, $k] = srodowisko();
    $r = $e->obsluz(zadanie(poprawnePola($k, $z->t)));
    rowne(200, $r->status);
    rowne('{"ok":true}', $r->json());
    rowne(1, count($t->wyslane));
    rowne('[TEST] Formularz kontaktowy – dr KASIA DENT', $t->wyslane[0]['temat']);
    rowne('jan.testowy@example.invalid', $t->wyslane[0]['replyTo']);
});

test('endpoint: pole jezyk=en oznacza wiadomość jako EN; inne wartości ignorowane', function () {
    [$e, $t, $z, $k] = srodowisko();
    rowne(200, $e->obsluz(zadanie(poprawnePola($k, $z->t, 10, ['jezyk' => 'en'])))->status);
    rowne(200, $e->obsluz(zadanie(poprawnePola($k, $z->t, 10, ['jezyk' => 'xx'])))->status);
    rowne(200, $e->obsluz(zadanie(poprawnePola($k, $z->t)))->status);
    rowne(3, count($t->wyslane));
    prawda(str_contains($t->wyslane[0]['tresc'], Wiadomosc::OZNACZENIE_EN));
    prawda(!str_contains($t->wyslane[1]['tresc'], Wiadomosc::OZNACZENIE_EN));
    rowne($t->wyslane[1]['tresc'], $t->wyslane[2]['tresc']);
    rowne($t->wyslane[0]['temat'], $t->wyslane[2]['temat']);
});

test('endpoint: 405 dla GET, 415 dla multipart i JSON, 413 dla zbyt dużego ciała', function () {
    [$e, $t, $z, $k] = srodowisko();
    $p = poprawnePola($k, $z->t);
    $r = $e->obsluz(zadanie($p, ['metoda' => 'GET']));
    rowne(405, $r->status);
    rowne('POST', $r->naglowki['Allow']);
    rowne(415, $e->obsluz(zadanie($p, ['typ' => 'multipart/form-data; boundary=x']))->status);
    rowne(415, $e->obsluz(zadanie($p, ['typ' => 'application/json']))->status);
    rowne(415, $e->obsluz(zadanie($p, ['typ' => '']))->status);
    rowne(413, $e->obsluz(zadanie($p, ['cialo' => str_repeat('a', 32769), 'dlugosc' => 32769]))->status);
    rowne(413, $e->obsluz(zadanie($p, ['dlugosc' => 99999999]))->status, 'deklarowana długość');
    rowne(0, count($t->wyslane));
});

test('endpoint: Origin – obcy host odrzucony (403), http dozwolony tylko w teście, brak nagłówka akceptowany', function () {
    [$e, $t, $z, $k] = srodowisko();
    $p = poprawnePola($k, $z->t);
    rowne(403, $e->obsluz(zadanie($p, ['origin' => 'https://zly.example']))->status);
    rowne(403, $e->obsluz(zadanie($p, ['origin' => 'https://strona.example.zly.example']))->status);
    rowne(403, $e->obsluz(zadanie($p, ['origin' => 'null']))->status);
    rowne(200, $e->obsluz(zadanie($p, ['origin' => 'https://STRONA.example']))->status);
    [$e2, , $z2, $k2] = srodowisko();
    rowne(200, $e2->obsluz(zadanie(poprawnePola($k2, $z2->t), ['origin' => null]))->status);
    $k3 = Konfiguracja::z(tablicaProdukcyjna(katalogTmp()));
    $z3 = new Zegar();
    $e3 = new Endpoint($k3, new Limity(new Magazyn($k3->baza), $k3->limity), new Znacznik($k3->tajneKlucze), new AtrapaTransport(), new Dziennik($k3->dziennikKatalog), $z3->fn());
    $e3->obsluz(zadanie(poprawnePola($k3, $z3->t), ['origin' => 'https://strona-produkcyjna.pl']));   // pierwsze uruchomienie (cron wymagany)
    rowne(403, $e3->obsluz(zadanie(poprawnePola($k3, $z3->t), ['origin' => 'http://strona-produkcyjna.pl']))->status, 'http w produkcji');
    rowne(200, $e3->obsluz(zadanie(poprawnePola($k3, $z3->t), ['origin' => 'https://strona-produkcyjna.pl']))->status);
});

test('endpoint: Referer zastępuje brakujący Origin', function () {
    [$e, , $z, $k] = srodowisko();
    $p = poprawnePola($k, $z->t);
    rowne(403, $e->obsluz(zadanie($p, ['origin' => null, 'referer' => 'https://zly.example/x']))->status);
    rowne(200, $e->obsluz(zadanie($p, ['origin' => null, 'referer' => 'https://strona.example/kontakt.html']))->status);
});

test('endpoint: honeypot, brak/za szybki/sfałszowany znacznik → 422 bez wysyłki', function () {
    [$e, $t, $z, $k] = srodowisko();
    rowne(422, $e->obsluz(zadanie(poprawnePola($k, $z->t, 10, ['adres_www' => 'http://spam'])))->status);
    rowne(422, $e->obsluz(zadanie(poprawnePola($k, $z->t, 2)))->status, '2 s < 3 s');
    rowne(422, $e->obsluz(zadanie(poprawnePola($k, $z->t, 10, ['znacznik' => ''])))->status);
    rowne(422, $e->obsluz(zadanie(poprawnePola($k, $z->t, 10, ['znacznik' => ($z->t - 10) . '.' . str_repeat('a', 64)])))->status);
    rowne(422, $e->obsluz(zadanie(poprawnePola($k, $z->t, 8000)))->status, 'wygasły');
    rowne(0, count($t->wyslane));
    $r = $e->obsluz(zadanie(poprawnePola($k, $z->t, 3)));
    rowne(200, $r->status, 'dokładnie 3 s');
});

test('endpoint: walidacja 422 z listą pól, bez zużycia limitu wysyłek', function () {
    [$e, $t, $z, $k] = srodowisko(['limity' => ['niepoprawne_ip_60min' => 100]]);
    $r = $e->obsluz(zadanie(poprawnePola($k, $z->t, 10, ['email' => 'zly', 'imie' => ''])));
    rowne(422, $r->status);
    rowne(['imie' => 'brak', 'email' => 'format'], $r->dane['pola']);
    for ($i = 0; $i < 5; $i++) {
        $e->obsluz(zadanie(poprawnePola($k, $z->t, 10, ['email' => 'zly'])));
    }
    for ($i = 0; $i < 3; $i++) {
        rowne(200, $e->obsluz(zadanie(poprawnePola($k, $z->t)))->status, "wysyłka $i");
    }
    rowne(429, $e->obsluz(zadanie(poprawnePola($k, $z->t)))->status);
    rowne(3, count($t->wyslane));
});

test('endpoint: czwarta wysyłka z IP w ciągu godziny → 429 z Retry-After; inny IP przechodzi', function () {
    [$e, $t, $z, $k] = srodowisko();
    for ($i = 0; $i < 3; $i++) {
        rowne(200, $e->obsluz(zadanie(poprawnePola($k, $z->t)))->status);
    }
    $r = $e->obsluz(zadanie(poprawnePola($k, $z->t)));
    rowne(429, $r->status);
    prawda((int) $r->naglowki['Retry-After'] > 0);
    rowne(200, $e->obsluz(zadanie(poprawnePola($k, $z->t), ['adres' => '198.51.100.7']))->status);
    $z->t += 3600;
    rowne(200, $e->obsluz(zadanie(poprawnePola($k, $z->t)))->status, 'po godzinie');
    rowne(5, count($t->wyslane));
});

test('endpoint: błąd SMTP → 503 „wysylka”, rezerwacja limitu zostaje (D-270)', function () {
    [$e, $t, $z, $k] = srodowisko();
    $t->zawiedz = true;
    for ($i = 0; $i < 3; $i++) {
        $r = $e->obsluz(zadanie(poprawnePola($k, $z->t)));
        rowne(503, $r->status);
        rowne('wysylka', $r->dane['blad']);
    }
    $t->zawiedz = false;
    rowne(429, $e->obsluz(zadanie(poprawnePola($k, $z->t)))->status, 'nieudane próby zużyły limit');
});

test('endpoint: fail closed – awaria magazynu → 503, brak wysyłki', function () {
    [$e, $t, $z, $k] = srodowisko();
    (new \PDO('sqlite:' . $k->baza))->exec('DROP TABLE zdarzenia');
    $r = $e->obsluz(zadanie(poprawnePola($k, $z->t)));
    rowne(503, $r->status);
    rowne('awaria', $r->dane['blad']);
    rowne(0, count($t->wyslane));
});

test('endpoint: nieprawidłowy REMOTE_ADDR → fail closed; nagłówki typu X-Forwarded-For nie istnieją w modelu żądania', function () {
    [$e, $t, $z, $k] = srodowisko();
    $r = $e->obsluz(zadanie(poprawnePola($k, $z->t), ['adres' => '']));
    rowne(503, $r->status);
    rowne(0, count($t->wyslane));
    $pola = array_map(fn ($w) => $w->getName(), (new \ReflectionClass(\KasiaDent\Kontakt\Zadanie::class))->getProperties());
    rowne(['metoda', 'typTresci', 'dlugosc', 'cialo', 'origin', 'referer', 'adres'], $pola);
});

test('endpoint: limit żądań per IP 429 zanim dojdzie do analizy danych', function () {
    [$e, $t, $z, $k] = srodowisko(['limity' => ['zadania_ip_10min' => 4, 'niepoprawne_ip_60min' => 100]]);
    for ($i = 0; $i < 4; $i++) {
        $e->obsluz(zadanie(poprawnePola($k, $z->t, 10, ['email' => 'zly'])));
    }
    $r = $e->obsluz(zadanie(poprawnePola($k, $z->t)));
    rowne(429, $r->status);
    rowne('limit', $r->dane['blad']);
});

test('endpoint: dziennik i odpowiedzi nie zawierają danych osobowych ani adresu IP', function () {
    [$e, , $z, $k, $katalog] = srodowisko();
    $e->obsluz(zadanie(poprawnePola($k, $z->t)));
    $e->obsluz(zadanie(poprawnePola($k, $z->t, 10, ['email' => 'zly@']), ['adres' => '203.0.113.99']));
    $r = $e->obsluz(zadanie(poprawnePola($k, $z->t, 10, ['adres_www' => 'x'])));
    $log = '';
    foreach (glob($katalog . '/kontakt-*.log') as $plik) {
        $log .= file_get_contents($plik);
    }
    prawda($log !== '', 'dziennik zapisany');
    foreach (['Jan', 'jan.testowy', '123 456', '203.0.113', 'wiadomość próbna'] as $zakazane) {
        prawda(!str_contains($log, $zakazane), "dziennik zawiera $zakazane");
        prawda(!str_contains($r->json(), $zakazane));
    }
    prawda(preg_match('/^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ [a-z0-9_]+\n)+$/', $log) === 1, 'format: czas + kod');
    $baza = (string) file_get_contents($k->baza);
    prawda(!str_contains($baza, 'jan.testowy') && !str_contains($baza, '203.0.113'));
});

test('endpoint: komunikaty błędów nie ujawniają szczegółów technicznych', function () {
    [$e, $t, $z, $k] = srodowisko();
    (new \PDO('sqlite:' . $k->baza))->exec('DROP TABLE zdarzenia');
    $json = $e->obsluz(zadanie(poprawnePola($k, $z->t)))->json();
    foreach (['SQLSTATE', 'PDO', 'zdarzenia', 'sqlite', '.php', 'Stack'] as $zakazane) {
        prawda(!str_contains($json, $zakazane), $zakazane);
    }
});

test('endpoint: znacznik – GET wystawia podpisany znacznik, inne metody 405', function () {
    [$e, , $z, $k] = srodowisko();
    $r = $e->wystawZnacznik('GET');
    rowne(200, $r->status);
    rowne(null, (new Znacznik($k->tajneKlucze))->sprawdz($r->dane['znacznik'], $z->t + 3, 3, 7200));
    rowne(405, $e->wystawZnacznik('POST')->status);
});
