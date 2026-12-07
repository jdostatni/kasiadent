<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/**
 * Transport bez wysyłki (konfiguracja `smtp.zablokowana`, tylko środowisko testowe – D-297): każda próba kończy się
 * błędem wysyłki, zanim powstanie jakiekolwiek połączenie sieciowe. Formularz pokazuje zatwierdzony komunikat błędu.
 */
final class TransportZablokowany implements Transport
{
    public function wyslij(string $temat, string $tresc, string $replyTo): void
    {
        throw new BladWysylki('wysylka');
    }
}
