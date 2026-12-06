<?php
declare(strict_types=1);

/*
 * Czyszczenie danych limitów (D-278) – uruchamiane z crona CO MINUTĘ (cron co minutę na Hostido: warunek wdrożenia, niepotwierdzony):
 *   * * * * * /ścieżka/do/php /ścieżka/do/aplikacji/bin/czyszczenie.php
 * Usuwa wpisy, które wyszły z pełnego okna 24 h, zapisuje pomiar największego wieku wpisu i czas czyszczenia,
 * a raz na uruchomienie usuwa stare pliki dziennika. Opcja --status wypisuje stan do przeglądu miesięcznego (D-262).
 * Wyjście zawiera wyłącznie liczby (bez danych osobowych). Kod wyjścia ≠ 0 = awaria czyszczenia.
 */

ini_set('display_errors', '0');

if (PHP_SAPI !== 'cli') {
    http_response_code(404);
    exit;
}

$korzen = dirname(__DIR__);
require $korzen . '/vendor/autoload.php';

use KasiaDent\Kontakt\Aplikacja;
use KasiaDent\Kontakt\Dziennik;
use KasiaDent\Kontakt\Magazyn;

try {
    $konf = KasiaDent\Kontakt\Konfiguracja::zPliku(getenv('KD_KONFIGURACJA') ?: $korzen . '/config/konfiguracja.php');
    $magazyn = new Magazyn($konf->baza);
    $teraz = time();
    $dziennik = new Dziennik($konf->dziennikKatalog);
    if ($magazyn->utworzona()) {
        $dziennik->zdarzenie('magazyn_utworzony', $teraz);   // pierwsze uruchomienie albo utrata bazy – limity od zera
        fwrite(STDERR, "czyszczenie: utworzono nowa baze limitow\n");
    }
    if (in_array('--status', $argv, true)) {
        echo json_encode($magazyn->status($teraz), JSON_UNESCAPED_UNICODE) . "\n";
        exit(0);
    }
    $wynik = $magazyn->czyscTeraz($teraz);
    $logi = $dziennik->czysc((int) $konf->limity['logi_retencja_dni'], $teraz);
    echo 'usuniete=' . $wynik['usuniete'] . ' max_wiek_s=' . $wynik['max_wiek_s'] . ' logi_usuniete=' . $logi . "\n";
    exit(0);
} catch (Throwable $e) {
    fwrite(STDERR, 'czyszczenie: awaria (' . (new ReflectionClass($e))->getShortName() . ")\n");
    exit(1);
}
