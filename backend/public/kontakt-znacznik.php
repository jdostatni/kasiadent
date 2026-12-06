<?php
declare(strict_types=1);

/*
 * Wystawianie podpisanego znacznika czasu (GET) dla modułu JS formularza – D-263. Bez stanu, bez cookies, bez zapisu w bazie.
 * Wersja NIEWDROŻONA – bez zgody właściciela nie kopiować na serwer.
 */

$korzen = getenv('KD_KORZEN') ?: dirname(__DIR__);

try {
    require $korzen . '/vendor/autoload.php';
    $konfiguracja = KasiaDent\Kontakt\Aplikacja::konfiguracja($korzen);
    if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'GET') {
        $odpowiedz = KasiaDent\Kontakt\Odpowiedz::blad(405, 'metoda', [], ['Allow' => 'GET']);
    } else {
        $odpowiedz = KasiaDent\Kontakt\Odpowiedz::ok(['znacznik' => (new KasiaDent\Kontakt\Znacznik($konfiguracja->tajneKlucze))->wystaw(time())]);
    }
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
