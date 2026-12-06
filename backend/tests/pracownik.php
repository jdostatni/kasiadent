<?php
declare(strict_types=1);

/*
 * Pracownik testu współbieżności: o ustalonej chwili próbuje zarezerwować limit w tej samej bazie SQLite.
 * Argumenty: baza, tryb (wysylka|zadanie), identyfikator IP (hex), czas „teraz” (s), chwila startu (mikrosekundy).
 * Wypisuje OK albo ODMOWA (lub BLAD przy wyjątku).
 */

use KasiaDent\Kontakt\Konfiguracja;
use KasiaDent\Kontakt\Limity;
use KasiaDent\Kontakt\Magazyn;

require __DIR__ . '/../vendor/autoload.php';

[, $baza, $tryb, $ip, $teraz, $start] = $argv;
if ($tryb === 'endpoint') {      // pełny endpoint z atrapą transportu: argument 7 = znacznik
    $znacznik = $argv[6];
    require __DIR__ . '/bootstrap.php';
    $k = \KasiaDent\Kontakt\Testy\konfig([], dirname($baza));
    $e = new KasiaDent\Kontakt\Endpoint($k, new Limity(new Magazyn($baza), $k->limity), new KasiaDent\Kontakt\Znacznik($k->tajneKlucze), new KasiaDent\Kontakt\Testy\AtrapaTransport(), new KasiaDent\Kontakt\Dziennik(null), fn () => (int) $teraz);
    while (microtime(true) * 1e6 < (float) $start) {
        usleep(200);
    }
    $p = KasiaDent\Kontakt\Testy\poprawnePola($k, (int) $teraz, 10, ['znacznik' => $znacznik]);
    echo $e->obsluz(KasiaDent\Kontakt\Testy\zadanie($p, ['adres' => $ip]))->status, "\n";
    exit;
}
while (microtime(true) * 1e6 < (float) $start) {
    usleep(200);
}
try {
    $limity = new Limity(new Magazyn($baza), Konfiguracja::ZATWIERDZONE + Konfiguracja::PROPOZYCJE);
    $d = $tryb === 'wysylka' ? $limity->zarezerwujWysylke([$ip], (int) $teraz) : $limity->dopuscZadanie([$ip], (int) $teraz, false);
    echo $d->ok ? "OK\n" : "ODMOWA\n";
} catch (Throwable $e) {
    echo 'BLAD ' . get_class($e) . ' ' . $e->getMessage() . "\n";
}
