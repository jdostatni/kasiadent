<?php
declare(strict_types=1);

/*
 * Czyszczenie danych limitów (D-278) – uruchamiane z crona CO MINUTĘ (cron co minutę na Hostido: warunek wdrożenia, niepotwierdzony):
 *   * * * * * /ścieżka/do/php /ścieżka/do/aplikacji/bin/czyszczenie.php
 * Usuwa wpisy, które wyszły z pełnego okna 24 h, zapisuje pomiar największego wieku wpisu i czas czyszczenia,
 * a raz na uruchomienie usuwa stare pliki dziennika. Opcja --status wypisuje stan do przeglądu miesięcznego (D-262).
 * Wyjście zawiera wyłącznie liczby i kody (bez danych osobowych i ścieżek).
 *
 * Produkcja (tryb ścisły): cron NIE tworzy bazy. Świadoma interwencja administratora:
 *   php bin/czyszczenie.php --inicjuj               – nowa instalacja (brak bazy i znacznika instalacji),
 *   php bin/czyszczenie.php --inicjuj --po-utracie  – po utracie bazy (znacznik istnieje); stary plik bazy, jeśli jest, trzeba wcześniej
 *                                                     usunąć lub przenieść poza aplikację (decyzja administratora).
 * Kody wyjścia: 0 – OK; 1 – awaria; 3 – baza niedostępna (niezainicjowana, utracona lub obca – wysyłka zablokowana); 4 – odmowa inicjalizacji.
 */

ini_set('display_errors', '0');

if (PHP_SAPI !== 'cli') {
    http_response_code(404);
    exit;
}

$korzen = dirname(__DIR__);
require $korzen . '/vendor/autoload.php';

use KasiaDent\Kontakt\Dziennik;
use KasiaDent\Kontakt\Magazyn;
use KasiaDent\Kontakt\MagazynNiedostepny;

try {
    $konf = KasiaDent\Kontakt\Konfiguracja::zPliku(getenv('KD_KONFIGURACJA') ?: $korzen . '/config/konfiguracja.php');
    $teraz = time();
    $dziennik = new Dziennik($konf->dziennikKatalog);
    if (in_array('--inicjuj', $argv, true)) {
        try {
            $kod = Magazyn::inicjuj($konf->baza, in_array('--po-utracie', $argv, true), $teraz);
        } catch (RuntimeException $e) {
            fwrite(STDERR, 'czyszczenie: odmowa inicjalizacji (' . $e->getMessage() . ")\n");
            exit(4);
        }
        $dziennik->zdarzenie($kod, $teraz);
        echo $kod . "\n";
        exit(0);
    }
    try {
        $magazyn = new Magazyn($konf->baza, !$konf->jestTest());
    } catch (MagazynNiedostepny $e) {
        if (!in_array('--status', $argv, true)) {   // przegląd stanu niczego nie zapisuje
            $dziennik->zdarzenie($e->getMessage(), $teraz);
        }
        fwrite(STDERR, 'czyszczenie: baza niedostepna (' . $e->getMessage() . ") – wysylka zablokowana, wymagana interwencja (--inicjuj)\n");
        exit(3);
    }
    if ($magazyn->utworzona()) {
        $dziennik->zdarzenie('magazyn_utworzony', $teraz);   // środowisko testowe: pierwsze uruchomienie albo utrata bazy – limity od zera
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
