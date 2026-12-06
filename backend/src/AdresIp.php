<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/**
 * Pseudonimizacja adresu IP (HMAC-SHA256, D-263). Wyłącznie REMOTE_ADDR – nagłówki typu X-Forwarded-For
 * przesłane przez klienta nie są brane pod uwagę. IPv6 grupowane w prefiks (domyślnie /64 – propozycja).
 * Identyfikatory pseudonimizowane NIE są danymi anonimowymi.
 */
final class AdresIp
{
    /**
     * @param list<string> $tajneKlucze surowe bajty; pierwszy – bieżący, kolejne – poprzednie (rotacja)
     * @return list<string> identyfikatory (32 znaki hex) dla kolejnych kluczy; pierwszy służy do zapisu
     */
    public static function klucze(string $adres, array $tajneKlucze, int $prefiksV6 = 64): array
    {
        $bin = @inet_pton($adres);
        if ($bin === false) {
            throw new \InvalidArgumentException('adres_ip');
        }
        if (strlen($bin) === 16) {
            if (str_starts_with($bin, "\0\0\0\0\0\0\0\0\0\0\xff\xff")) {   // IPv4 odwzorowany w IPv6
                $bin = substr($bin, 12);
                $etykieta = '4:';
            } else {
                $prefiksV6 = max(1, min(128, $prefiksV6));
                $bin = self::maskuj($bin, $prefiksV6);
                $etykieta = '6/' . $prefiksV6 . ':';
            }
        } else {
            $etykieta = '4:';
        }
        $wynik = [];
        foreach ($tajneKlucze as $klucz) {
            $wynik[] = substr(hash_hmac('sha256', $etykieta . $bin, hash_hmac('sha256', 'kd-ip-v1', $klucz, true)), 0, 32);
        }
        return $wynik;
    }

    private static function maskuj(string $bin, int $bity): string
    {
        $pelne = intdiv($bity, 8);
        $reszta = $bity % 8;
        $wynik = substr($bin, 0, $pelne);
        if ($reszta > 0) {
            $wynik .= chr(ord($bin[$pelne]) & (0xFF << (8 - $reszta) & 0xFF));
        }
        return str_pad($wynik, 16, "\0");
    }
}
