<?php
declare(strict_types=1);

/*
 * Atrapa serwera SMTP wyłącznie do testów: nasłuchuje na 127.0.0.1 na losowym porcie (pierwszy wiersz na STDOUT = port),
 * przyjmuje wiadomości (bez TLS; AUTH akceptuje dowolne dane) i zapisuje je jako JSON Lines do pliku podanego w argumencie.
 * Nic nie jest przekazywane dalej. Kończy po otrzymaniu wiadomości (liczba w argumencie 2, domyślnie 1) lub po bezczynności (argument 3, domyślnie 30 s).
 */

$plik = $argv[1] ?? '';
$ileWiadomosci = (int) ($argv[2] ?? 1);
$serwer = stream_socket_server('tcp://127.0.0.1:0', $kodBledu, $komunikat);
if ($serwer === false) {
    fwrite(STDERR, "bind\n");
    exit(1);
}
$nazwa = stream_socket_get_name($serwer, false);
echo (int) substr((string) strrchr($nazwa, ':'), 1), "\n";
fflush(STDOUT);

$odebrane = 0;
$bezczynnosc = (int) ($argv[3] ?? 30);
$koniec = time() + $bezczynnosc;
while ($odebrane < $ileWiadomosci && time() < $koniec) {
    $polaczenie = @stream_socket_accept($serwer, 2);
    if ($polaczenie === false) {
        continue;
    }
    stream_set_timeout($polaczenie, 5);
    $koniec = time() + $bezczynnosc;   // limit bezczynności liczony od ostatniego połączenia
    $odp = static fn (string $t) => fwrite($polaczenie, $t . "\r\n");
    $odp('220 atrapa.test ESMTP');
    $od = '';
    $do = [];
    while (($l = fgets($polaczenie)) !== false) {
        $l = rtrim($l, "\r\n");
        $komenda = strtoupper(substr($l, 0, 4));
        if ($komenda === 'EHLO' || $komenda === 'HELO') {
            fwrite($polaczenie, "250-atrapa.test\r\n250 8BITMIME\r\n");
        } elseif ($komenda === 'MAIL') {
            $od = $l;
            $odp('250 ok');
        } elseif ($komenda === 'RCPT') {
            $do[] = $l;
            $odp('250 ok');
        } elseif ($komenda === 'DATA') {
            $odp('354 koniec: <CRLF>.<CRLF>');
            $dane = '';
            while (($w = fgets($polaczenie)) !== false) {
                if ($w === ".\r\n") {
                    break;
                }
                $dane .= $w;
            }
            file_put_contents($plik, json_encode(['mail' => $od, 'rcpt' => $do, 'dane' => $dane], JSON_UNESCAPED_UNICODE) . "\n", FILE_APPEND);
            $odebrane++;
            $odp('250 ok przyjeto');
        } elseif ($komenda === 'QUIT') {
            $odp('221 do widzenia');
            break;
        } elseif ($komenda === 'RSET' || $komenda === 'NOOP') {
            $odp('250 ok');
        } else {
            $odp('502 nieobslugiwane');
        }
    }
    fclose($polaczenie);
}
