<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/** Składanie obiektów z katalogu głównego aplikacji (poza katalogiem publicznym): config/konfiguracja.php, baza, dziennik. */
final class Aplikacja
{
    public static function konfiguracja(string $korzen): Konfiguracja
    {
        return Konfiguracja::zPliku(rtrim($korzen, '/\\') . '/config/konfiguracja.php');
    }

    public static function endpoint(Konfiguracja $k, ?Transport $transport = null, ?\Closure $zegar = null): Endpoint
    {
        $zegar ??= static fn (): int => time();
        return new Endpoint(
            $k,
            new Limity(new Magazyn($k->baza), $k->limity),
            new Znacznik($k->tajneKlucze),
            $transport ?? new SmtpTransport($k->smtp),
            new Dziennik($k->dziennikKatalog),
            $zegar,
        );
    }
}
