<?php
declare(strict_types=1);

/*
 * Router LOKALNEGO serwera deweloperskiego (php -S 127.0.0.1:PORT -t <katalog> backend/dev/router.php) – wyłącznie do testów integracji
 * formularza z backendem. NIE jest częścią wdrożenia. Środowisko:
 *   KD_KORZEN    – katalog roboczy aplikacji z config/konfiguracja.php (testowa, fikcyjna) i vendor/autoload.php,
 *   KD_WSTRZYKNIJ – ścieżka strony, do której dodawany jest <script> modułu wysyłki (bez zmiany plików na dysku), np. /podstrony-test-p3-kontakt/kontakt.html.
 * Serwuje: /kontakt-wyslij.php i /kontakt-znacznik.php (backend/public), /kontakt-wysylka.js (backend/klient); resztę (pliki statyczne) robi serwer wbudowany.
 */

$sciezka = (string) parse_url((string) ($_SERVER['REQUEST_URI'] ?? '/'), PHP_URL_PATH);

if ($sciezka === '/kontakt-wyslij.php' || $sciezka === '/kontakt-znacznik.php') {
    require __DIR__ . '/../public/' . basename($sciezka);
    return true;
}
if ($sciezka === '/kontakt-wysylka.js') {
    header('Content-Type: text/javascript; charset=utf-8');
    header('Cache-Control: no-store');
    readfile(__DIR__ . '/../klient/kontakt-wysylka.js');
    return true;
}
$wstrzyknij = getenv('KD_WSTRZYKNIJ');
if ($wstrzyknij && $sciezka === $wstrzyknij && ($_SERVER['REQUEST_METHOD'] ?? '') === 'GET') {
    $plik = rtrim((string) ($_SERVER['DOCUMENT_ROOT'] ?? ''), '/\\') . $sciezka;
    if (is_file($plik)) {
        $html = (string) file_get_contents($plik);
        $znacznik = '<script src="/kontakt-wysylka.js" defer data-endpoint="/kontakt-wyslij.php" data-znacznik="/kontakt-znacznik.php"></script>';
        header('Content-Type: text/html; charset=utf-8');
        header('Cache-Control: no-store');
        echo str_replace('</head>', $znacznik . "\n</head>", $html);
        return true;
    }
}
return false;
