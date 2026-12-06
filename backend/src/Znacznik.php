<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/** Podpisany znacznik czasu (D-263): serwer kontroluje minimalny czas wypełnienia; bez cookies i bez stanu po stronie serwera. */
final class Znacznik
{
    /** @param list<string> $tajneKlucze surowe bajty; pierwszy – bieżący */
    public function __construct(private readonly array $tajneKlucze)
    {
    }

    public function wystaw(int $teraz): string
    {
        return $teraz . '.' . $this->podpis($teraz, $this->tajneKlucze[0]);
    }

    /** @return string|null null = poprawny; w przeciwnym razie kod: brak|format|podpis|przyszlosc|za_szybko|wygasl */
    public function sprawdz(mixed $z, int $teraz, int $minimalnyWiek, int $maksymalnyWiek): ?string
    {
        if (!is_string($z) || $z === '') {
            return 'brak';
        }
        if (!preg_match('/^(\d{1,12})\.([0-9a-f]{64})$/', $z, $m)) {
            return 'format';
        }
        $t = (int) $m[1];
        $ok = false;
        foreach ($this->tajneKlucze as $klucz) {
            if (hash_equals($this->podpis($t, $klucz), $m[2])) {
                $ok = true;
                break;
            }
        }
        if (!$ok) {
            return 'podpis';
        }
        if ($t > $teraz) {
            return 'przyszlosc';
        }
        $wiek = $teraz - $t;
        if ($wiek < $minimalnyWiek) {
            return 'za_szybko';
        }
        if ($wiek > $maksymalnyWiek) {
            return 'wygasl';
        }
        return null;
    }

    private function podpis(int $t, string $klucz): string
    {
        return hash_hmac('sha256', 'znacznik:' . $t, hash_hmac('sha256', 'kd-znacznik-v1', $klucz, true));
    }
}
