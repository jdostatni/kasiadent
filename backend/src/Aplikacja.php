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
        $dziennik = new Dziennik($k->dziennikKatalog);
        try {
            // Produkcja: tryb ścisły – bez automatycznego tworzenia bazy; utrata bazy blokuje wysyłkę do świadomej interwencji.
            $magazyn = new Magazyn($k->baza, !$k->jestTest());
        } catch (MagazynNiedostepny $e) {
            $dziennik->zdarzenie($e->getMessage(), $zegar());   // kod bez ścieżek i danych osobowych
            throw $e;                                            // punkt wejścia: 503 bez szczegółów (fail closed)
        }
        if ($magazyn->utworzona()) {
            $dziennik->zdarzenie('magazyn_utworzony', $zegar());   // nowa lub odtworzona baza – limity od zera (przegląd D-262)
        }
        return new Endpoint(
            $k,
            new Limity($magazyn, $k->limity),
            new Znacznik($k->tajneKlucze),
            $transport ?? ($k->smtp['zablokowana'] ? new TransportZablokowany() : new SmtpTransport($k->smtp)),
            $dziennik,
            $zegar,
        );
    }
}
