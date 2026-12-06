<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/** Walidacja po stronie serwera wszystkich czterech pól (reguły zgodne z kontakt-formularz.js, bez zaufania do JavaScriptu). */
final class Walidator
{
    public function __construct(private readonly array $limity)
    {
    }

    /**
     * @return array{0: array<string,string>, 1: array<string,string>} [wartości znormalizowane, błędy: pole => brak|format|limit]
     */
    public function waliduj(array $dane): array
    {
        $w = [];
        $b = [];
        foreach (['imie', 'email', 'telefon', 'wiadomosc'] as $pole) {
            $surowa = $dane[$pole] ?? '';
            if (!is_string($surowa)) {
                $b[$pole] = 'format';
                $w[$pole] = '';
                continue;
            }
            if (!mb_check_encoding($surowa, 'UTF-8')) {
                $b[$pole] = 'format';
                $w[$pole] = '';
                continue;
            }
            $wartosc = $pole === 'wiadomosc' ? $surowa : trim($surowa);
            $w[$pole] = $pole === 'wiadomosc' ? $wartosc : $wartosc;
            $blad = $this->blad($pole, $wartosc);
            if ($blad !== '') {
                $b[$pole] = $blad;
            }
        }
        if (!isset($b['wiadomosc'])) {
            $w['wiadomosc'] = trim(str_replace(["\r\n", "\r"], "\n", $w['wiadomosc']));
        }
        return [$w, $b];
    }

    private function blad(string $pole, string $v): string
    {
        $l = $this->limity;
        if ($pole === 'wiadomosc') {
            if (trim($v) === '') {
                return 'brak';
            }
            if (mb_strlen($v, 'UTF-8') > $l['wiadomosc_max_znakow']) {
                return 'limit';
            }
            // dozwolone znaki sterujące: tabulacja i podziały wierszy
            return preg_match('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/', $v) ? 'format' : '';
        }
        if ($v === '') {
            return 'brak';
        }
        if (preg_match('/[\x00-\x1F\x7F]/', $v)) {   // także CR/LF – ochrona przed wstrzykiwaniem nagłówków
            return 'format';
        }
        switch ($pole) {
            case 'imie':
                return mb_strlen($v, 'UTF-8') > $l['imie_max_znakow'] ? 'limit' : '';
            case 'email':
                if (strlen($v) > $l['email_max_znakow'] || !preg_match('/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/', $v)
                    || filter_var($v, FILTER_VALIDATE_EMAIL) === false) {
                    return 'format';
                }
                return '';
            case 'telefon':
                if (mb_strlen($v, 'UTF-8') > $l['telefon_max_znakow']) {
                    return 'format';
                }
                $n = preg_replace('/[\s\-().\/]/', '', $v);
                $ok = preg_match('/^\+\d{7,15}$/', $n) || preg_match('/^00\d{7,15}$/', $n) || preg_match('/^\d{9,15}$/', $n);
                return $ok ? '' : 'format';
        }
        return 'format';
    }
}
