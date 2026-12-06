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
        $magazyn = new Magazyn($k->baza);
        $dziennik = new Dziennik($k->dziennikKatalog);
        if ($magazyn->utworzona()) {
            $dziennik->zdarzenie('magazyn_utworzony', $zegar());   // nowa lub odtworzona baza – limity od zera (przegląd D-262)
        }
        return new Endpoint(
            $k,
            new Limity($magazyn, $k->limity),
            new Znacznik($k->tajneKlucze),
            $transport ?? new SmtpTransport($k->smtp),
            $dziennik,
            $zegar,
        );
    }
}
