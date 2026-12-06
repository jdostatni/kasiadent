<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/** Transport wiadomości (w produkcji SMTP przez PHPMailer; w testach atrapa). Wyjątek = niepowodzenie wysyłki. */
interface Transport
{
    /** @throws BladWysylki */
    public function wyslij(string $temat, string $tresc, string $replyTo): void;
}
