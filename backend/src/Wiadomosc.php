<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/**
 * Temat i treść wiadomości e-mail (D-269, D-277). Plain text, bez HTML i załączników.
 * Temat stały, bez danych osobowych; oznaczenie TEST wynika z konfiguracji serwera, nie z parametru przeglądarki.
 */
final class Wiadomosc
{
    public const TEMAT = 'Formularz kontaktowy – dr KASIA DENT';
    public const TEMAT_TEST = '[TEST] ' . self::TEMAT;
    public const OZNACZENIE_TEST = '[TEST] Wiadomość z formularza testowego. To nie jest zgłoszenie pacjenta.';
    /** Wersja angielska strony (D-300): treść wiadomości po polsku, z oznaczeniem języka formularza. */
    public const OZNACZENIE_EN = 'Wersja językowa formularza: angielska (EN).';

    /** @param array{imie:string,email:string,telefon:string,wiadomosc:string} $dane już zwalidowane */
    public static function zbuduj(bool $test, array $dane, int $czas, string $jezyk = 'pl'): array
    {
        $kiedy = (new \DateTimeImmutable('@' . $czas))->setTimezone(new \DateTimeZone('Europe/Warsaw'));
        $tresc = self::czysc($dane['wiadomosc']);
        $linie = [];
        if ($test) {
            $linie[] = self::OZNACZENIE_TEST;
            $linie[] = '';
        }
        array_push(
            $linie,
            'Nowa wiadomość z formularza kontaktowego.',
            '',
        );
        if ($jezyk === 'en') {
            array_push($linie, self::OZNACZENIE_EN, '');
        }
        array_push(
            $linie,
            'Imię: ' . self::jedenWiersz($dane['imie']),
            '',
            'E-mail: ' . self::jedenWiersz($dane['email']),
            '',
            'Telefon: ' . self::jedenWiersz($dane['telefon']),
            '',
            'Data: ' . $kiedy->format('d.m.Y, H:i'),
            '',
            'Wiadomość:',
            '',
            $tresc,
            '',
            'Wiadomość wysłana z formularza na stronie kasiadent.pl.',
        );
        return [$test ? self::TEMAT_TEST : self::TEMAT, implode("\n", $linie) . "\n"];
    }

    private static function jedenWiersz(string $v): string
    {
        return trim((string) preg_replace('/[\x00-\x1F\x7F]+/', ' ', $v));
    }

    private static function czysc(string $v): string
    {
        $v = str_replace(["\r\n", "\r"], "\n", $v);
        return trim((string) preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/', '', $v));
    }
}
