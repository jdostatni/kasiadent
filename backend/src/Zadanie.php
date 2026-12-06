<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/** Żądanie HTTP w postaci niezależnej od superglobali (testowalne). */
final class Zadanie
{
    public function __construct(
        public readonly string $metoda,
        public readonly string $typTresci,
        public readonly ?int $dlugosc,
        public readonly string $cialo,
        public readonly ?string $origin,
        public readonly ?string $referer,
        public readonly string $adres,
    ) {
    }

    /** Odczyt z serwera; ciało czytane z ograniczeniem (nigdy więcej niż $maxRozmiar + 1 bajtów). */
    public static function zSerwera(int $maxRozmiar): self
    {
        $dlugosc = isset($_SERVER['CONTENT_LENGTH']) && ctype_digit((string) $_SERVER['CONTENT_LENGTH']) ? (int) $_SERVER['CONTENT_LENGTH'] : null;
        $cialo = '';
        if ($dlugosc === null || $dlugosc <= $maxRozmiar) {
            $strumien = fopen('php://input', 'rb');
            $cialo = $strumien === false ? '' : (string) stream_get_contents($strumien, $maxRozmiar + 1);
        }
        return new self(
            (string) ($_SERVER['REQUEST_METHOD'] ?? ''),
            (string) ($_SERVER['CONTENT_TYPE'] ?? ''),
            $dlugosc,
            $cialo,
            isset($_SERVER['HTTP_ORIGIN']) ? (string) $_SERVER['HTTP_ORIGIN'] : null,
            isset($_SERVER['HTTP_REFERER']) ? (string) $_SERVER['HTTP_REFERER'] : null,
            (string) ($_SERVER['REMOTE_ADDR'] ?? ''),   // wyłącznie REMOTE_ADDR – bez zaufania do X-Forwarded-For
        );
    }
}
