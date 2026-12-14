<?php
declare(strict_types=1);

/*
 * Tworzy config/konfiguracja.php na serwerze. Uruchamia go wdroz-prod.sh:
 *   php ustaw-konfiguracje.php KATALOG_APLIKACJI WZOR HOST PORT ssl|tls UZYTKOWNIK NADAWCA   (hasło SMTP na standardowym wejściu)
 * Hasło nie trafia do argumentów, historii ani na wyjście. Najpierw sprawdzana jest konfiguracja z hasłem zastępczym
 * (reguły produkcyjne backendu); właściwe hasło jest zapisywane tylko raz, do pliku, który zostaje konfiguracją.
 */

if (PHP_SAPI !== 'cli') {
    http_response_code(404);
    exit;
}
ini_set('display_errors', '0');

function stop(string $powod): never
{
    fwrite(STDERR, "STOP: $powod\n");
    exit(9);
}

[, $korzen, $wzor, $host, $port, $secure, $uzytkownik, $od] = array_pad($argv, 8, '');
$korzen = str_replace('\\', '/', (string) realpath($korzen));
if ($korzen === '' || !is_file("$korzen/vendor/autoload.php") || !is_file($wzor)) {
    stop('brak aplikacji albo wzoru konfiguracji');
}
$haslo = (string) stream_get_contents(STDIN);
if ($haslo === '' || preg_match('/[\x00-\x1F\x7F]/', $haslo)) {
    stop('puste hasło albo znaki sterujące');
}
$cel = "$korzen/config/konfiguracja.php";
$nowa = "$korzen/config/konfiguracja.nowa";
if (file_exists($cel) || is_link($cel) || file_exists($nowa) || is_link($nowa)) {
    stop('konfiguracja już istnieje – bez nadpisywania');
}

$publiczne = ["$korzen/public_html"];
if (is_dir("$korzen/private_html") && !is_link("$korzen/private_html")) {
    $publiczne[] = "$korzen/private_html";
}
$wartosci = [
    '__KLUCZ__' => base64_encode(random_bytes(48)),
    '__BAZA__' => "$korzen/dane/limity.sqlite",
    '__DZIENNIK__' => "$korzen/dane/dziennik",
    '__PUBLICZNE__' => $publiczne,
    '__HOST__' => $host,
    '__PORT__' => (int) $port,
    '__SECURE__' => $secure,
    '__UZYTKOWNIK__' => $uzytkownik,
    '__HASLO__' => 'haslo-zastepcze-do-kontroli',
    '__OD__' => $od,
];
$szablon = (string) file_get_contents($wzor);
foreach (array_keys($wartosci) as $znacznik) {
    if (substr_count($szablon, $znacznik) !== 1) {
        stop("wzór konfiguracji niepoprawny ($znacznik)");
    }
}
$zloz = static fn (array $w): string => strtr($szablon, array_map(static fn (mixed $v): string => var_export($v, true), $w));

require "$korzen/vendor/autoload.php";
umask(0077);
$plik = fopen($nowa, 'x') ?: stop('nie można utworzyć pliku konfiguracji');
fwrite($plik, $zloz($wartosci));
fclose($plik);
chmod($nowa, 0600);
try {
    KasiaDent\Kontakt\Konfiguracja::zPliku($nowa);
} catch (Throwable $e) {
    // plik zawiera tylko hasło zastępcze; zostaje do wglądu i jest odsuwany przy następnej próbie
    stop('konfiguracja odrzucona przez backend: ' . $e->getMessage());
}
$wartosci['__HASLO__'] = $haslo;
if (file_put_contents($nowa, $zloz($wartosci)) === false || !rename($nowa, $cel)) {
    stop('nie można zapisać konfiguracji');
}
echo "konfiguracja produkcyjna utworzona (0600; klucz wylosowany na serwerze, nic poufnego nie wypisano)\n";
