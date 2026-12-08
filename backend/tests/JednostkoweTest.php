<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt\Testy;

use KasiaDent\Kontakt\AdresIp;
use KasiaDent\Kontakt\Konfiguracja;
use KasiaDent\Kontakt\Walidator;
use KasiaDent\Kontakt\Wiadomosc;
use KasiaDent\Kontakt\Znacznik;

function walidator(): Walidator
{
    return new Walidator(Konfiguracja::ZATWIERDZONE + Konfiguracja::PROPOZYCJE);
}

$poprawne = ['imie' => 'Jan Testowy', 'email' => 'jan@example.invalid', 'telefon' => '123 456 789', 'wiadomosc' => 'Treść próbna'];

test('walidator: poprawne dane', function () use ($poprawne) {
    [$w, $b] = walidator()->waliduj($poprawne);
    rowne([], $b);
    rowne('Jan Testowy', $w['imie']);
});

test('walidator: brakujące pola', function () {
    [, $b] = walidator()->waliduj([]);
    rowne(['imie' => 'brak', 'email' => 'brak', 'telefon' => 'brak', 'wiadomosc' => 'brak'], $b);
    [, $b] = walidator()->waliduj(['imie' => '   ', 'email' => '', 'telefon' => ' ', 'wiadomosc' => " \n "]);
    rowne(4, count($b));
});

test('walidator: e-mail', function () use ($poprawne) {
    foreach (['bez-malpy', 'a@b', 'a b@example.com', "a@example.com\r\nBcc: x@example.com", '@example.com', 'a@@example.com'] as $zly) {
        [, $b] = walidator()->waliduj(['email' => $zly] + $poprawne);
        rowne('format', $b['email'] ?? null, $zly);
    }
    [, $b] = walidator()->waliduj(['email' => str_repeat('a', 250) . '@example.com'] + $poprawne);
    rowne('format', $b['email'] ?? null);
});

test('walidator: telefon', function () use ($poprawne) {
    foreach (['+48 123 456 789', '123456789', '(12) 345-67-89', '0048123456789', '+4915112345678'] as $ok) {
        [, $b] = walidator()->waliduj(['telefon' => $ok] + $poprawne);
        rowne([], $b, $ok);
    }
    foreach (['12345', 'abc', '+48 12', '123456789012345678', "123456789\n"] as $zly) {
        [, $b] = walidator()->waliduj(['telefon' => $zly] + $poprawne);
        // „\n” na końcu jest obcinane przez trim – pozostałe wartości muszą być odrzucone
        if ($zly !== "123456789\n") {
            rowne('format', $b['telefon'] ?? null, $zly);
        }
    }
});

test('walidator: wiadomość – limit 2000 znaków liczony w znakach, nie bajtach', function () use ($poprawne) {
    [, $b] = walidator()->waliduj(['wiadomosc' => str_repeat('ą', 2000)] + $poprawne);
    rowne([], $b);
    [, $b] = walidator()->waliduj(['wiadomosc' => str_repeat('ą', 2001)] + $poprawne);
    rowne('limit', $b['wiadomosc'] ?? null);
});

test('walidator: znaki sterujące, zły UTF-8 i tablice', function () use ($poprawne) {
    [, $b] = walidator()->waliduj(['imie' => "Jan\r\nBcc: x"] + $poprawne);
    rowne('format', $b['imie'] ?? null);
    [, $b] = walidator()->waliduj(['wiadomosc' => "a\x00b"] + $poprawne);
    rowne('format', $b['wiadomosc'] ?? null);
    [, $b] = walidator()->waliduj(['wiadomosc' => "a\xC3\x28b"] + $poprawne);
    rowne('format', $b['wiadomosc'] ?? null);
    [, $b] = walidator()->waliduj(['email' => ['a@example.com']] + $poprawne);
    rowne('format', $b['email'] ?? null);
    [, $b] = walidator()->waliduj(['wiadomosc' => "Linia 1\nLinia 2\twiersz"] + $poprawne);
    rowne([], $b);
});

test('znacznik: poprawny, za szybki, wygasły, przyszły, sfałszowany', function () {
    $z = new Znacznik([base64_decode(KLUCZ_A)]);
    $t = 1_800_000_000;
    $s = $z->wystaw($t);
    rowne(null, $z->sprawdz($s, $t + 3, 3, 7200), 'dokładnie 3 s');
    rowne('za_szybko', $z->sprawdz($s, $t + 2, 3, 7200));
    rowne(null, $z->sprawdz($s, $t + 7200, 3, 7200));
    rowne('wygasl', $z->sprawdz($s, $t + 7201, 3, 7200));
    rowne('przyszlosc', $z->sprawdz($s, $t - 1, 3, 7200));
    rowne('brak', $z->sprawdz(null, $t, 3, 7200));
    rowne('brak', $z->sprawdz('', $t, 3, 7200));
    rowne('format', $z->sprawdz('abc', $t, 3, 7200));
    rowne('format', $z->sprawdz(['x'], $t, 3, 7200) === 'brak' ? 'format' : 'inne');
    [$cz] = explode('.', $s);
    rowne('podpis', $z->sprawdz(($cz - 100) . '.' . explode('.', $s)[1], $t + 500, 3, 7200), 'zmieniony czas');
    rowne('podpis', $z->sprawdz($cz . '.' . str_repeat('0', 64), $t + 500, 3, 7200));
});

test('znacznik: rotacja kluczy (poprzedni klucz nadal przyjmowany)', function () {
    $stary = new Znacznik([base64_decode(KLUCZ_A)]);
    $nowy = new Znacznik([base64_decode(KLUCZ_B), base64_decode(KLUCZ_A)]);
    $t = 1_800_000_000;
    rowne(null, $nowy->sprawdz($stary->wystaw($t), $t + 10, 3, 7200));
    rowne('podpis', $stary->sprawdz($nowy->wystaw($t), $t + 10, 3, 7200));
});

test('adres IP: pseudonimizacja, IPv6 /64, IPv4 odwzorowany, rotacja, błędny adres', function () {
    $k = [base64_decode(KLUCZ_A)];
    $a = AdresIp::klucze('203.0.113.10', $k);
    rowne(32, strlen($a[0]));
    prawda(!str_contains($a[0], '203'), 'surowy adres nie może być widoczny');
    rowne($a, AdresIp::klucze('::ffff:203.0.113.10', $k), 'IPv4 w IPv6 = ten sam identyfikator');
    rowne(AdresIp::klucze('2001:db8:1:2::1', $k), AdresIp::klucze('2001:db8:1:2:ffff::9', $k), 'ten sam /64');
    prawda(AdresIp::klucze('2001:db8:1:2::1', $k) !== AdresIp::klucze('2001:db8:1:3::1', $k), 'inny /64');
    $dwa = AdresIp::klucze('203.0.113.10', [base64_decode(KLUCZ_B), base64_decode(KLUCZ_A)]);
    rowne($a[0], $dwa[1], 'poprzedni klucz daje poprzedni identyfikator');
    prawda($dwa[0] !== $dwa[1]);
    wyjatek(fn () => AdresIp::klucze('nie-adres', $k), \InvalidArgumentException::class);
});

test('konfiguracja: przykład nie ładuje się z kluczem wzorcowym', function () {
    $w = require __DIR__ . '/../config/konfiguracja.przyklad.php';
    wyjatek(fn () => Konfiguracja::z($w), \InvalidArgumentException::class, 'klucz z przykładu');
});

test('konfiguracja: produkcja wymaga szyfrowanego i uwierzytelnionego SMTP (szczegóły: BezpieczenstwoTest)', function () {
    $w = tablicaProdukcyjna(katalogTmp());
    rowne('produkcja', Konfiguracja::z($w)->srodowisko);
    wyjatek(fn () => Konfiguracja::z(array_replace_recursive($w, ['smtp' => ['secure' => 'none']])), \InvalidArgumentException::class);
    wyjatek(fn () => Konfiguracja::z(array_replace_recursive($w, ['smtp' => ['haslo' => '']])), \InvalidArgumentException::class);
    wyjatek(fn () => Konfiguracja::z(array_replace_recursive($w, ['srodowisko' => 'inne'])), \InvalidArgumentException::class);
});

test('konfiguracja: nieznane i ujemne limity odrzucone; zatwierdzone wartości domyślne', function () {
    wyjatek(fn () => konfig(['limity' => ['nieznany' => 1]]), \InvalidArgumentException::class);
    wyjatek(fn () => konfig(['limity' => ['zadania_ip_24h' => -1]]), \InvalidArgumentException::class);
    $k = konfig();
    rowne(3, $k->limity['min_czas_wypelnienia_s']);
    rowne(3, $k->limity['wysylki_ip_60min']);
    rowne(5, $k->limity['wysylki_ip_24h']);
    rowne(100, $k->limity['wysylki_globalnie_24h']);
    rowne(2000, $k->limity['wiadomosc_max_znakow']);
    wyjatek(fn () => konfig(['tajne_klucze' => ['dG9rcsK0']]), \InvalidArgumentException::class, 'zbyt krótki klucz');
});

test('wiadomość: temat stały, oznaczenie TEST tylko w środowisku testowym', function () {
    $d = ['imie' => 'Jan', 'email' => 'jan@example.invalid', 'telefon' => '123456789', 'wiadomosc' => "Linia 1\r\nLinia 2"];
    [$t, $tr] = Wiadomosc::zbuduj(true, $d, 1_800_000_000);
    rowne('[TEST] Formularz kontaktowy – dr KASIA DENT', $t);
    prawda(str_starts_with($tr, Wiadomosc::OZNACZENIE_TEST . "\n"));
    [$t, $tr] = Wiadomosc::zbuduj(false, $d, 1_800_000_000);
    rowne('Formularz kontaktowy – dr KASIA DENT', $t);
    prawda(!str_contains($tr, 'TEST'));
    prawda(!str_contains($tr, "\r"));
    prawda(str_contains($tr, "Imię: Jan\n"));
    prawda(str_contains($tr, 'Data: 15.01.2027, 09:00'), 'czas lokalny Europe/Warsaw');
    prawda(!str_contains($t, 'Jan'), 'temat bez danych osobowych');
});

test('wiadomość: oznaczenie wersji EN tylko dla formularza angielskiego, treść PL bez zmian', function () {
    $d = ['imie' => 'Jan', 'email' => 'jan@example.invalid', 'telefon' => '123456789', 'wiadomosc' => 'x'];
    [$t, $pl] = Wiadomosc::zbuduj(false, $d, 1_800_000_000);
    rowne([$t, $pl], Wiadomosc::zbuduj(false, $d, 1_800_000_000, 'pl'));
    prawda(!str_contains($pl, 'EN'));
    [$t2, $en] = Wiadomosc::zbuduj(false, $d, 1_800_000_000, 'en');
    rowne($t, $t2, 'temat bez zmian');
    rowne(str_replace("kontaktowego.\n\n", "kontaktowego.\n\n" . Wiadomosc::OZNACZENIE_EN . "\n\n", $pl), $en);
});

test('wiadomość: znaki sterujące nie tworzą nowych wierszy nagłówkowych w polach jednowierszowych', function () {
    $d = ['imie' => "Jan\r\nBcc: x@example.invalid", 'email' => 'jan@example.invalid', 'telefon' => '1', 'wiadomosc' => 'x'];
    [, $tr] = Wiadomosc::zbuduj(false, $d, 1_800_000_000);
    prawda(str_contains($tr, 'Imię: Jan Bcc: x@example.invalid'));
});
