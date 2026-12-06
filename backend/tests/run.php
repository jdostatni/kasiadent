<?php
declare(strict_types=1);

/*
 * Uruchomienie:  php tests/run.php [filtr-nazwy]
 * Kod wyjścia 0 = wszystkie testy zaliczone.
 */

namespace KasiaDent\Kontakt\Testy;

require __DIR__ . '/bootstrap.php';

foreach (['JednostkoweTest', 'LimityTest', 'EndpointTest', 'IntegracjaTest', 'BezpieczenstwoTest'] as $plik) {
    require __DIR__ . '/' . $plik . '.php';
}

$filtr = $argv[1] ?? '';
$ok = 0;
$pominiete = [];
$bledy = [];
foreach (Rejestr::$testy as $nazwa => $f) {
    if ($filtr !== '' && !str_contains($nazwa, $filtr)) {
        continue;
    }
    try {
        $f();
        $ok++;
        echo "  ok   $nazwa\n";
    } catch (Pominiecie $e) {
        $pominiete[$nazwa] = $e->getMessage();
        echo "  pomin $nazwa\n";
    } catch (\Throwable $e) {
        $bledy[$nazwa] = $e->getMessage() . ' (' . basename($e->getFile()) . ':' . $e->getLine() . ')';
        echo "  BŁĄD $nazwa\n";
    }
}
echo "\nZaliczone: $ok, pominięte: " . count($pominiete) . ', niezaliczone: ' . count($bledy) . "\n";
foreach ($pominiete as $n => $m) {
    echo " - pominięty $n: $m\n";
}
foreach ($bledy as $n => $m) {
    echo " - $n: $m\n";
}
exit($bledy === [] ? 0 : 1);
