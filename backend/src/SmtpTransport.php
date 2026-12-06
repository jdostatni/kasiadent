<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

use PHPMailer\PHPMailer\Exception as BladPhpMailer;
use PHPMailer\PHPMailer\PHPMailer;

/**
 * Wysyłka przez uwierzytelniony, szyfrowany SMTP (D-214, D-261). From – uwierzytelniony nadawca SMTP;
 * Reply-To – zwalidowany składniowo adres użytkownika (D-269); walidacja składni nie potwierdza własności adresu.
 * Tryb „none” (bez szyfrowania) jest dopuszczony przez Konfiguracja wyłącznie w środowisku testowym (atrapa SMTP).
 */
final class SmtpTransport implements Transport
{
    public function __construct(private readonly array $smtp)
    {
    }

    public function wyslij(string $temat, string $tresc, string $replyTo): void
    {
        $m = new PHPMailer(true);
        try {
            $m->isSMTP();
            $m->Host = $this->smtp['host'];
            $m->Port = $this->smtp['port'];
            $m->Timeout = $this->smtp['limit_czasu'];
            $m->SMTPDebug = 0;
            $m->SMTPAuth = $this->smtp['uzytkownik'] !== '';
            if ($m->SMTPAuth) {
                $m->Username = $this->smtp['uzytkownik'];
                $m->Password = $this->smtp['haslo'];
            }
            switch ($this->smtp['secure']) {
                case 'tls':
                    $m->SMTPSecure = PHPMailer::ENCRYPTION_STARTTLS;
                    break;
                case 'ssl':
                    $m->SMTPSecure = PHPMailer::ENCRYPTION_SMTPS;
                    break;
                default:
                    $m->SMTPSecure = '';
                    $m->SMTPAutoTLS = false;
            }
            $m->CharSet = PHPMailer::CHARSET_UTF8;
            $m->Encoding = PHPMailer::ENCODING_QUOTED_PRINTABLE;
            $m->XMailer = ' ';                     // bez nagłówka X-Mailer
            $m->isHTML(false);
            $m->setFrom($this->smtp['od']);
            $m->addAddress($this->smtp['do']);
            $m->addReplyTo($replyTo);
            $m->Subject = $temat;
            $m->Body = preg_replace('/\r\n|\n|\r/', "\r\n", $tresc);   // CRLF – twarde podziały wierszy w QP
            $m->send();
        } catch (BladPhpMailer) {
            throw new BladWysylki('wysylka');
        }
    }
}
