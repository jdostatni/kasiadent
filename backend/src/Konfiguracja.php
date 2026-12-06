<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/**
 * Konfiguracja backendu formularza. Rzeczywiste wartości (hasła, klucze) trzymane są poza repozytorium
 * i poza katalogiem publicznym (config/konfiguracja.php – ignorowany przez Git); w repozytorium jest tylko
 * config/konfiguracja.przyklad.php z fikcyjnymi wartościami (D-265).
 */
final class Konfiguracja
{
    /** Parametry ZATWIERDZONE przez właściciela (D-118, D-263, D-270, D-278). */
    public const ZATWIERDZONE = [
        'min_czas_wypelnienia_s' => 3,          // D-263
        'wysylki_ip_60min' => 3,                // D-263
        'wysylki_ip_24h' => 5,                  // D-263
        'wysylki_globalnie_24h' => 100,         // D-263
        'wiadomosc_max_znakow' => 2000,         // D-118
    ];

    /**
     * Parametry NIEZATWIERDZONE – wyłącznie konfigurowalne PROPOZYCJE (D-274, D-279: progi do akceptacji).
     * Nie są ustawieniami produkcyjnymi ani decyzjami właściciela.
     */
    public const PROPOZYCJE = [
        'max_rozmiar_zadania_b' => 16384,
        'zadania_ip_10min' => 20,
        'zadania_ip_24h' => 60,
        'niepoprawne_ip_60min' => 10,
        'presja_zadan_na_min' => 120,
        'tryb_obnizony_s' => 300,
        'tryb_obnizony_zadania_ip_10min' => 3,
        'bez_origin_wspolczynnik' => 0.5,
        'znacznik_max_wiek_s' => 7200,
        'ipv6_prefiks' => 64,
        'imie_max_znakow' => 100,
        'email_max_znakow' => 254,
        'telefon_max_znakow' => 40,
        'logi_retencja_dni' => 30,
    ];

    /** @param list<string> $tajneKlucze surowe bajty; pierwszy – bieżący, kolejne – poprzednie (rotacja, okno nakładania ≤ 24 h) */
    private function __construct(
        public readonly string $srodowisko,
        public readonly array $tajneKlucze,
        public readonly string $baza,
        public readonly ?string $dziennikKatalog,
        public readonly array $dozwoloneHosty,
        public readonly array $smtp,
        public readonly array $limity,
    ) {
    }

    public static function zPliku(string $sciezka): self
    {
        if (!is_file($sciezka)) {
            throw new \RuntimeException('brak_konfiguracji');
        }
        $w = require $sciezka;
        if (!is_array($w)) {
            throw new \RuntimeException('konfiguracja_niepoprawna');
        }
        return self::z($w);
    }

    public static function z(array $w): self
    {
        $srodowisko = $w['srodowisko'] ?? null;
        if (!in_array($srodowisko, ['test', 'produkcja'], true)) {
            throw new \InvalidArgumentException('srodowisko');
        }

        $klucze = [];
        foreach ((array) ($w['tajne_klucze'] ?? []) as $k) {
            $bin = is_string($k) ? base64_decode($k, true) : false;
            // co najmniej 32 bajty i minimalna różnorodność (odrzuca puste i wzorcowe klucze z przykładu)
            if ($bin === false || strlen($bin) < 32 || strlen(count_chars($bin, 3)) < 16) {
                throw new \InvalidArgumentException('tajne_klucze');
            }
            $klucze[] = $bin;
        }
        if ($klucze === []) {
            throw new \InvalidArgumentException('tajne_klucze');
        }

        $baza = $w['baza'] ?? null;
        if (!is_string($baza) || $baza === '') {
            throw new \InvalidArgumentException('baza');
        }

        $hosty = [];
        foreach ((array) ($w['dozwolone_hosty'] ?? []) as $h) {
            if (!is_string($h) || $h === '' || preg_match('/[\s\/:@]/', $h)) {
                throw new \InvalidArgumentException('dozwolone_hosty');
            }
            $hosty[] = strtolower($h);
        }
        if ($hosty === []) {
            throw new \InvalidArgumentException('dozwolone_hosty');
        }

        $smtp = (array) ($w['smtp'] ?? []);
        foreach (['host', 'od', 'do'] as $k) {
            if (!isset($smtp[$k]) || !is_string($smtp[$k]) || $smtp[$k] === '') {
                throw new \InvalidArgumentException('smtp.' . $k);
            }
        }
        foreach (['od', 'do'] as $k) {
            if (!filter_var($smtp[$k], FILTER_VALIDATE_EMAIL)) {
                throw new \InvalidArgumentException('smtp.' . $k);
            }
        }
        $smtp['port'] = (int) ($smtp['port'] ?? 587);
        $smtp['secure'] = $smtp['secure'] ?? 'tls';
        $smtp['uzytkownik'] = (string) ($smtp['uzytkownik'] ?? '');
        $smtp['haslo'] = (string) ($smtp['haslo'] ?? '');
        $smtp['limit_czasu'] = (int) ($smtp['limit_czasu'] ?? 10);
        if (!in_array($smtp['secure'], ['tls', 'ssl', 'none'], true) || $smtp['port'] < 1 || $smtp['port'] > 65535) {
            throw new \InvalidArgumentException('smtp.secure');
        }
        // Produkcja: wyłącznie uwierzytelniony, szyfrowany SMTP (D-214, D-261).
        if ($srodowisko === 'produkcja' && ($smtp['secure'] === 'none' || $smtp['uzytkownik'] === '' || $smtp['haslo'] === '')) {
            throw new \InvalidArgumentException('smtp.produkcja_wymaga_szyfrowania_i_uwierzytelnienia');
        }

        $domyslne = self::ZATWIERDZONE + self::PROPOZYCJE;
        $limity = $domyslne;
        foreach ((array) ($w['limity'] ?? []) as $k => $v) {
            if (!array_key_exists($k, $domyslne) || !is_int($v) && !is_float($v) || $v < 0) {
                throw new \InvalidArgumentException('limity.' . $k);
            }
            $limity[$k] = is_float($domyslne[$k]) ? (float) $v : (int) $v;
        }
        $dz = $w['dziennik_katalog'] ?? null;

        return new self($srodowisko, $klucze, $baza, is_string($dz) && $dz !== '' ? $dz : null, $hosty, $smtp, $limity);
    }

    public function jestTest(): bool
    {
        return $this->srodowisko === 'test';
    }

    /** @return list<string> nazwy parametrów niezatwierdzonych (propozycji) */
    public static function niezatwierdzone(): array
    {
        return array_keys(self::PROPOZYCJE);
    }
}
