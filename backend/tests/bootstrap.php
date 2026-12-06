<?php
declare(strict_types=1);

/*
 * Minimalne środowisko testowe bez dodatkowych zależności (bez PHPUnit – nowa zależność wymagałaby osobnej zgody).
 * Wszystkie testy używają fikcyjnych danych, atrapy transportu lub lokalnej atrapy SMTP (127.0.0.1) – żadna wiadomość
 * nie opuszcza komputera. Pliki tymczasowe: tests/tmp/ (ignorowane przez Git; można usuwać ręcznie).
 */

namespace KasiaDent\Kontakt\Testy;

use KasiaDent\Kontakt\BladWysylki;
use KasiaDent\Kontakt\Konfiguracja;
use KasiaDent\Kontakt\Transport;
use KasiaDent\Kontakt\Zadanie;
use KasiaDent\Kontakt\Znacznik;

require __DIR__ . '/../vendor/autoload.php';

final class Rejestr
{
    /** @var array<string, callable> */
    public static array $testy = [];
    public static int $licznik = 0;
}

final class Pominiecie extends \RuntimeException
{
}

function test(string $nazwa, callable $f): void
{
    Rejestr::$testy[$nazwa] = $f;
}

function rowne(mixed $oczekiwane, mixed $wartosc, string $opis = ''): void
{
    if ($oczekiwane !== $wartosc) {
        throw new \AssertionError(($opis !== '' ? $opis . ': ' : '') . 'oczekiwano ' . var_export($oczekiwane, true) . ', jest ' . var_export($wartosc, true));
    }
}

function prawda(bool $warunek, string $opis = ''): void
{
    if (!$warunek) {
        throw new \AssertionError($opis !== '' ? $opis : 'warunek niespełniony');
    }
}

function wyjatek(callable $f, string $klasa = \Throwable::class, string $opis = ''): void
{
    try {
        $f();
    } catch (\Throwable $e) {
        if (!($e instanceof $klasa)) {
            throw new \AssertionError(($opis !== '' ? $opis . ': ' : '') . 'inny wyjątek: ' . get_class($e) . ' ' . $e->getMessage());
        }
        return;
    }
    throw new \AssertionError(($opis !== '' ? $opis . ': ' : '') . 'oczekiwano wyjątku ' . $klasa);
}

/** Nowy, pusty katalog roboczy w tests/tmp/<przebieg>/<nr>. */
function katalogTmp(): string
{
    static $przebieg = null;
    $przebieg ??= date('Ymd-His') . '-' . bin2hex(random_bytes(3));
    $katalog = __DIR__ . '/tmp/' . $przebieg . '/' . (++Rejestr::$licznik);
    mkdir($katalog, 0777, true);
    return $katalog;
}

const KLUCZ_A = 'S0FTYXRrYXNpYWRlbnQtdGVzdC1rbHVjei1BLTAxMjM0NTY3ODk=';   // fikcyjne klucze testowe (base64, ≥ 32 bajty)
const KLUCZ_B = 'dGVzdG93eS1rbHVjei1CLTk4NzY1NDMyMTAtYWJjZGVmZ2hpams=';

function konfig(array $nadpisania = [], ?string $katalog = null): Konfiguracja
{
    $katalog ??= katalogTmp();
    $podstawa = [
        'srodowisko' => 'test',
        'tajne_klucze' => [KLUCZ_A],
        'baza' => $katalog . '/limity.sqlite',
        'dziennik_katalog' => $katalog,
        'dozwolone_hosty' => ['strona.example', '127.0.0.1'],
        'smtp' => ['host' => '127.0.0.1', 'port' => 2525, 'secure' => 'none', 'od' => 'nadawca@example.invalid', 'do' => 'odbiorca@example.invalid', 'limit_czasu' => 5],
        'limity' => [],
    ];
    $w = array_replace_recursive($podstawa, $nadpisania);
    if (isset($nadpisania['tajne_klucze'])) {
        $w['tajne_klucze'] = $nadpisania['tajne_klucze'];
    }
    return Konfiguracja::z($w);
}

/** Sterowany zegar. */
final class Zegar
{
    public function __construct(public int $t = 1_800_000_000)
    {
    }

    public function fn(): \Closure
    {
        return fn (): int => $this->t;
    }
}

final class AtrapaTransport implements Transport
{
    /** @var list<array{temat:string,tresc:string,replyTo:string}> */
    public array $wyslane = [];
    public bool $zawiedz = false;

    public function wyslij(string $temat, string $tresc, string $replyTo): void
    {
        if ($this->zawiedz) {
            throw new BladWysylki('wysylka');
        }
        $this->wyslane[] = ['temat' => $temat, 'tresc' => $tresc, 'replyTo' => $replyTo];
    }
}

/** Poprawne pola formularza ze znacznikiem wystawionym $wiek sekund przed $teraz. */
function poprawnePola(Konfiguracja $k, int $teraz, int $wiek = 10, array $nadpisania = []): array
{
    $znacznik = (new Znacznik($k->tajneKlucze))->wystaw($teraz - $wiek);
    return array_replace([
        'imie' => 'Jan Testowy',
        'email' => 'jan.testowy@example.invalid',
        'telefon' => '+48 123 456 789',
        'wiadomosc' => "Dzień dobry,\nto jest wiadomość próbna (dane fikcyjne).",
        'znacznik' => $znacznik,
        'adres_www' => '',
    ], $nadpisania);
}

function zadanie(array $pola, array $nadpisania = []): Zadanie
{
    $cialo = $nadpisania['cialo'] ?? http_build_query($pola);
    return new Zadanie(
        $nadpisania['metoda'] ?? 'POST',
        $nadpisania['typ'] ?? 'application/x-www-form-urlencoded; charset=UTF-8',
        $nadpisania['dlugosc'] ?? strlen($cialo),
        $cialo,
        array_key_exists('origin', $nadpisania) ? $nadpisania['origin'] : 'http://127.0.0.1:8080',
        array_key_exists('referer', $nadpisania) ? $nadpisania['referer'] : null,
        $nadpisania['adres'] ?? '203.0.113.10',
    );
}

/** Wolny port lokalny dla atrapy SMTP uruchamianej jako osobny proces; zwraca [proces, port, plikWyjsciowy]. */
function uruchomAtrapeSmtp(string $katalog): array
{
    $plik = $katalog . '/smtp-odebrane.jsonl';
    $deskryptory = [0 => ['pipe', 'r'], 1 => ['pipe', 'w'], 2 => ['pipe', 'w']];
    $proces = proc_open([PHP_BINARY, __DIR__ . '/serwer-testowy-poczty.php', $plik], $deskryptory, $rury);
    if (!is_resource($proces)) {
        throw new \RuntimeException('nie uruchomiono atrapy SMTP');
    }
    $port = (int) trim((string) fgets($rury[1]));
    if ($port < 1) {
        throw new \RuntimeException('atrapa SMTP nie podała portu');
    }
    return [$proces, $port, $plik, $rury];
}
