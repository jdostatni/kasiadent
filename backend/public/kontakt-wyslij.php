<?php
declare(strict_types=1);

/*
 * Punkt wejścia formularza kontaktowego (POST). Plik publiczny – cała logika, konfiguracja, baza i vendor/ leżą POZA katalogiem
 * publicznym. Katalog główny aplikacji: zmienna środowiskowa KD_KORZEN (np. SetEnv w .htaccess) albo katalog nadrzędny (praca lokalna).
 * Każdy błąd inicjalizacji = 503 bez szczegółów (fail closed). Wersja NIEWDROŻONA – bez zgody właściciela nie kopiować na serwer.
 */

$korzen = getenv('KD_KORZEN') ?: dirname(__DIR__);

try {
    require $korzen . '/vendor/autoload.php';
    $konfiguracja = KasiaDent\Kontakt\Aplikacja::konfiguracja($korzen);
    $endpoint = KasiaDent\Kontakt\Aplikacja::endpoint($konfiguracja);
    $odpowiedz = $endpoint->obsluz(KasiaDent\Kontakt\Zadanie::zSerwera((int) $konfiguracja->limity['max_rozmiar_zadania_b']));
} catch (Throwable) {
    $odpowiedz = null;
}

if ($odpowiedz === null) {
    http_response_code(503);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    echo '{"ok":false,"blad":"awaria"}';
    exit;
}
$odpowiedz->wyslij();
