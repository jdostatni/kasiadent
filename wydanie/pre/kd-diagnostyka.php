<?php
declare(strict_types=1);

/*
 * Diagnostyka środowiska /pre/ (TYMCZASOWA, za hasłem katalogu /pre/). Włączana i wyłączana przez wdroz-pre.sh
 * (diagnostyka-wlacz / diagnostyka-wylacz – plik przenoszony do ~/wydania). Zwraca wyłącznie wersje i wartości logiczne:
 * bez ścieżek, adresów IP, nagłówków żądania i danych konfiguracji.
 */
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex, nofollow');

$env = getenv('KD_KORZEN');
$korzen = is_string($env) && $env !== '' ? $env : dirname(__DIR__);   // ta sama reguła co w kontakt-wyslij.php
$ip = (string) ($_SERVER['REMOTE_ADDR'] ?? '');
$dok = realpath((string) ($_SERVER['DOCUMENT_ROOT'] ?? '')) ?: '';
$rk = realpath($korzen) ?: '';

echo json_encode([
    'php' => PHP_VERSION,
    'php_8_3' => PHP_VERSION_ID >= 80300,
    'sapi' => PHP_SAPI,
    'serwer_litespeed' => stripos((string) ($_SERVER['SERVER_SOFTWARE'] ?? ''), 'litespeed') !== false,
    'rozszerzenia' => array_combine(['pdo_sqlite', 'mbstring', 'openssl'], array_map('extension_loaded', ['pdo_sqlite', 'mbstring', 'openssl'])),
    'kd_korzen_getenv' => is_string($env) && $env !== '',
    'kd_korzen_w_server' => isset($_SERVER['KD_KORZEN']),
    'kd_korzen_redirect' => isset($_SERVER['REDIRECT_KD_KORZEN']),
    'korzen_autoload' => is_file($korzen . '/vendor/autoload.php'),
    'korzen_konfiguracja' => is_file($korzen . '/config/konfiguracja.php'),
    'korzen_poza_katalogiem_www' => $rk !== '' && $dok !== '' && !str_starts_with($rk . '/', rtrim($dok, '/') . '/'),
    'open_basedir_ustawione' => ini_get('open_basedir') !== '' && ini_get('open_basedir') !== false,
    'display_errors' => in_array(strtolower((string) ini_get('display_errors')), ['1', 'on', 'stdout'], true),
    'https' => ($_SERVER['HTTPS'] ?? '') !== '' && strtolower((string) $_SERVER['HTTPS']) !== 'off',
    'remote_addr' => filter_var($ip, FILTER_VALIDATE_IP, FILTER_FLAG_IPV4) ? 'ipv4' : (filter_var($ip, FILTER_VALIDATE_IP, FILTER_FLAG_IPV6) ? 'ipv6' : 'brak'),
    'remote_addr_publiczny' => filter_var($ip, FILTER_VALIDATE_IP, FILTER_FLAG_NO_PRIV_RANGE | FILTER_FLAG_NO_RES_RANGE) !== false,
    'naglowek_x_forwarded_for' => isset($_SERVER['HTTP_X_FORWARDED_FOR']),
], JSON_UNESCAPED_UNICODE);
