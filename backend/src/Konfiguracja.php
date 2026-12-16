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
    /** Parametry ZATWIERDZONE przez właściciela: D-118, D-263, D-270 (limity wysyłek) oraz D-280 (17 parametrów zabezpieczeń). */
    public const ZATWIERDZONE = [
        'min_czas_wypelnienia_s' => 3,          // D-263
        'wysylki_ip_60min' => 3,                // D-263
        'wysylki_ip_24h' => 5,                  // D-263
        'wysylki_globalnie_24h' => 8,           // D-263; limit Hostido 20 wiadomości dziennie dla konta – PROPOZYCJA, wymaga decyzji
        'wiadomosc_max_znakow' => 2000,         // D-118
        'max_rozmiar_zadania_b' => 32768,       // D-280
        'zadania_ip_10min' => 20,               // D-280
        'zadania_ip_24h' => 60,                 // D-280
        'niepoprawne_ip_60min' => 10,           // D-280
        'presja_zadan_na_min' => 120,           // D-280
        'tryb_obnizony_s' => 300,               // D-280
        'tryb_obnizony_zadania_ip_10min' => 3,  // D-280
        'tryb_obnizony_przerwa_s' => 300,       // D-280 (po trybie obniżonym obowiązkowa przerwa przed ponownym włączeniem)
        'bez_origin_wspolczynnik' => 0.5,       // D-280
        'znacznik_max_wiek_s' => 7200,          // D-280
        'ipv6_prefiks' => 64,                   // D-280
        'imie_max_znakow' => 100,               // D-280
        'email_max_znakow' => 254,              // D-280
        'telefon_max_znakow' => 40,             // D-280
        'logi_retencja_dni' => 30,              // D-280 (ustawienie projektowe; weryfikacja prawna – warunek produkcji)
        'cron_max_cisza_s' => 180,              // D-280 WARUNKOWO: wymaga potwierdzenia crona co minutę na Hostido
        'cron_start_tolerancja_s' => 300,       // D-280 WARUNKOWO: jw.
    ];

    /** Zatwierdzone warunkowo (D-280): ważność zależy od potwierdzenia crona co minutę na Hostido. */
    public const WARUNKOWE = ['cron_max_cisza_s', 'cron_start_tolerancja_s'];

    /**
     * Parametry NIEZATWIERDZONE – wyłącznie konfigurowalne propozycje; obecnie brak (wszystkie progi zatwierdza D-280).
     * Mechanizm pozostaje: nowy próg dodany tutaj nie uruchomi produkcji bez jawnej wartości w konfiguracji.
     */
    public const PROPOZYCJE = [];

    /** Dopuszczalne zakresy [min, max] wszystkich progów (walidacja także dla wartości zatwierdzonych). */
    private const ZAKRESY = [
        'min_czas_wypelnienia_s' => [0, 3600],
        'wysylki_ip_60min' => [1, 1000],
        'wysylki_ip_24h' => [1, 10000],
        'wysylki_globalnie_24h' => [1, 100000],
        'wiadomosc_max_znakow' => [1, 10000],
        'max_rozmiar_zadania_b' => [1024, 1048576],
        'zadania_ip_10min' => [1, 10000],
        'zadania_ip_24h' => [1, 100000],
        'niepoprawne_ip_60min' => [1, 10000],
        'presja_zadan_na_min' => [1, 100000],
        'tryb_obnizony_s' => [1, 86400],
        'tryb_obnizony_zadania_ip_10min' => [3, 10000],   // dolna granica 3: tryb obniżony nie może zablokować pojedynczej wysyłki
        'bez_origin_wspolczynnik' => [0.1, 1.0],
        'znacznik_max_wiek_s' => [60, 86400],
        'ipv6_prefiks' => [32, 128],
        'imie_max_znakow' => [1, 1000],
        'email_max_znakow' => [6, 254],
        'telefon_max_znakow' => [7, 100],
        'logi_retencja_dni' => [1, 3650],
        'tryb_obnizony_przerwa_s' => [0, 86400],
        'cron_max_cisza_s' => [60, 86400],
        'cron_start_tolerancja_s' => [60, 86400],
    ];

    /** Rozszerzenia PHP wymagane przez backend. */
    public const ROZSZERZENIA = ['mbstring', 'openssl', 'pdo_sqlite'];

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

    /** Wczytanie z pliku: w produkcji plik nie może leżeć w katalogu publicznym ani być czytelny dla „innych” (POSIX). */
    public static function zPliku(string $sciezka, ?\Closure $czyRozszerzenie = null): self
    {
        if (!is_file($sciezka)) {
            throw new \RuntimeException('brak_konfiguracji');
        }
        $w = require $sciezka;
        if (!is_array($w)) {
            throw new \RuntimeException('konfiguracja_niepoprawna');
        }
        $k = self::z($w, $czyRozszerzenie);
        if ($k->srodowisko === 'produkcja') {
            $prawdziwa = realpath($sciezka) ?: $sciezka;
            foreach (self::katalogiPubliczne($w) as $kat) {
                if (self::wKatalogu($prawdziwa, $kat)) {
                    throw new \InvalidArgumentException('plik_konfiguracji_w_katalogu_publicznym');
                }
            }
            if (DIRECTORY_SEPARATOR === '/' && (fileperms($sciezka) & 0007) !== 0) {
                throw new \InvalidArgumentException('plik_konfiguracji_czytelny_dla_wszystkich');
            }
        }
        return $k;
    }

    /**
     * @param \Closure(string):bool|null $czyRozszerzenie podmiana extension_loaded (testy)
     */
    public static function z(array $w, ?\Closure $czyRozszerzenie = null, ?array $propozycje = null): self
    {
        $czyRozszerzenie ??= static fn (string $r): bool => extension_loaded($r);
        foreach (self::ROZSZERZENIA as $r) {
            if (!$czyRozszerzenie($r)) {
                throw new \RuntimeException('brak_rozszerzenia_' . $r);
            }
        }
        if (PHP_VERSION_ID < 80300) {
            throw new \RuntimeException('wymagany_php_8_3');
        }

        $srodowisko = $w['srodowisko'] ?? null;
        if (!in_array($srodowisko, ['test', 'produkcja'], true)) {
            throw new \InvalidArgumentException('srodowisko');
        }
        $prod = $srodowisko === 'produkcja';

        $klucze = [];
        foreach ((array) ($w['tajne_klucze'] ?? []) as $k) {
            $bin = is_string($k) ? base64_decode($k, true) : false;
            // co najmniej 32 bajty i minimalna różnorodność (odrzuca puste i wzorcowe klucze z przykładu)
            if ($bin === false || strlen($bin) < 32 || strlen(count_chars($bin, 3)) < 16) {
                throw new \InvalidArgumentException('tajne_klucze');
            }
            $klucze[] = $bin;
        }
        if ($klucze === [] || count($klucze) > 2 || count(array_unique($klucze)) !== count($klucze)) {
            throw new \InvalidArgumentException('tajne_klucze');
        }

        $publiczne = self::katalogiPubliczne($w);
        if ($prod && $publiczne === []) {
            throw new \InvalidArgumentException('katalogi_publiczne');   // produkcja musi wskazać, czego nie wolno używać na dane prywatne
        }
        $baza = $w['baza'] ?? null;
        $dz = $w['dziennik_katalog'] ?? null;
        self::sciezka($baza, $publiczne, 'baza');
        if ($dz !== null && $dz !== '') {
            self::sciezka($dz, $publiczne, 'dziennik_katalog');
        }
        if ($prod) {
            if (!is_dir(dirname($baza))) {
                throw new \InvalidArgumentException('baza_katalog_nie_istnieje');
            }
            if (!is_string($dz) || $dz === '' || !is_dir($dz)) {
                throw new \InvalidArgumentException('dziennik_katalog');
            }
        }

        $hosty = [];
        foreach ((array) ($w['dozwolone_hosty'] ?? []) as $h) {
            if (!is_string($h) || $h === '' || preg_match('/[\s\/:@]/', $h)) {
                throw new \InvalidArgumentException('dozwolone_hosty');
            }
            $h = strtolower($h);
            if ($prod && ($h === 'localhost' || str_ends_with($h, '.localhost') || filter_var($h, FILTER_VALIDATE_IP) !== false || str_ends_with($h, '.invalid') || str_ends_with($h, '.example'))) {
                throw new \InvalidArgumentException('dozwolone_hosty_produkcja');
            }
            $hosty[] = $h;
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
            if (!filter_var($smtp[$k], FILTER_VALIDATE_EMAIL) || preg_match('/[\x00-\x1F\x7F]/', $smtp[$k])) {
                throw new \InvalidArgumentException('smtp.' . $k);
            }
        }
        if (preg_match('/[\s\x00-\x1F\x7F]/', $smtp['host'])) {
            throw new \InvalidArgumentException('smtp.host');
        }
        $smtp['port'] = (int) ($smtp['port'] ?? 587);
        $smtp['secure'] = $smtp['secure'] ?? 'tls';
        $smtp['uzytkownik'] = (string) ($smtp['uzytkownik'] ?? '');
        $smtp['haslo'] = (string) ($smtp['haslo'] ?? '');
        $smtp['limit_czasu'] = (int) ($smtp['limit_czasu'] ?? 10);
        if (!in_array($smtp['secure'], ['tls', 'ssl', 'none'], true) || $smtp['port'] < 1 || $smtp['port'] > 65535
            || $smtp['limit_czasu'] < 1 || $smtp['limit_czasu'] > 60) {
            throw new \InvalidArgumentException('smtp.secure');
        }
        // Blokada wysyłki (środowisko przedprodukcyjne, D-297): żadne połączenie SMTP nie jest nawiązywane. Tylko test.
        $smtp['zablokowana'] = $smtp['zablokowana'] ?? false;
        if (!is_bool($smtp['zablokowana']) || ($prod && $smtp['zablokowana'])) {
            throw new \InvalidArgumentException('smtp.zablokowana');
        }
        // Produkcja: wyłącznie uwierzytelniony, szyfrowany SMTP na zdalnym hoście (D-214, D-261).
        if ($prod) {
            $h = strtolower($smtp['host']);
            if ($smtp['secure'] === 'none' || $smtp['uzytkownik'] === '' || $smtp['haslo'] === '') {
                throw new \InvalidArgumentException('smtp.produkcja_wymaga_szyfrowania_i_uwierzytelnienia');
            }
            if ($h === 'localhost' || str_ends_with($h, '.localhost') || str_starts_with($h, '127.') || $h === '::1' || str_ends_with($h, '.invalid')) {
                throw new \InvalidArgumentException('smtp.host_produkcja');
            }
        }

        $propozycje ??= self::PROPOZYCJE;
        $domyslne = self::ZATWIERDZONE + $propozycje;
        $podane = $w['limity'] ?? [];
        if (!is_array($podane)) {
            throw new \InvalidArgumentException('limity');
        }
        $limity = $domyslne;
        foreach ($podane as $k => $v) {
            if (!is_string($k) || !array_key_exists($k, $domyslne)) {
                throw new \InvalidArgumentException('limity.nieznany_klucz');
            }
            $limity[$k] = $v;
        }
        foreach ($limity as $k => $v) {
            self::sprawdzLimit($k, $v, $domyslne);
        }
        if ($prod) {
            // Produkcja nie uruchomi się z niezatwierdzonymi domyślnymi progami: każdą propozycję należy ustawić jawnie
            // (po akceptacji właściciela); wartości zatwierdzone (D-118, D-263, D-280) nie mogą być nadpisane.
            foreach (array_keys($propozycje) as $k) {
                if (!array_key_exists($k, $podane)) {
                    throw new \InvalidArgumentException('limity.brak_jawnej_wartosci.' . $k);
                }
            }
            foreach (self::ZATWIERDZONE as $k => $v) {
                if (array_key_exists($k, $podane) && $podane[$k] !== $v) {
                    throw new \InvalidArgumentException('limity.zatwierdzona_wartosc_zmieniona.' . $k);
                }
            }
        }
        foreach ([['wysylki_ip_60min', 'wysylki_ip_24h'], ['wysylki_ip_24h', 'wysylki_globalnie_24h'], ['zadania_ip_10min', 'zadania_ip_24h'],
                     ['tryb_obnizony_zadania_ip_10min', 'zadania_ip_10min'], ['min_czas_wypelnienia_s', 'znacznik_max_wiek_s']] as [$mniejszy, $wiekszy]) {
            if ($limity[$mniejszy] > $limity[$wiekszy]) {
                throw new \InvalidArgumentException('limity.niespojne.' . $mniejszy);
            }
        }

        // Kontrola ostatniego uruchomienia crona czyszczenia (D-278): w produkcji obowiązkowa.
        $cron = $w['cron_wymagany'] ?? $prod;
        if (!is_bool($cron) || ($prod && !$cron)) {
            throw new \InvalidArgumentException('cron_wymagany');
        }
        $limity['cron_wymagany'] = $cron;

        return new self($srodowisko, $klucze, $baza, is_string($dz) && $dz !== '' ? $dz : null, $hosty, $smtp, $limity);
    }

    public function jestTest(): bool
    {
        return $this->srodowisko === 'test';
    }

    /** Dopuszczalne zakresy [min, max] progów. */
    public static function zakresy(): array
    {
        return self::ZAKRESY;
    }

    /** @return list<string> nazwy parametrów niezatwierdzonych (propozycji) */
    public static function niezatwierdzone(): array
    {
        return array_keys(self::PROPOZYCJE);
    }

    private static function sprawdzLimit(string $k, mixed $v, array $domyslne): void
    {
        [$min, $max] = self::ZAKRESY[$k] ?? [PHP_INT_MIN, PHP_INT_MAX];
        $typOk = is_float($domyslne[$k]) ? (is_int($v) || is_float($v)) : is_int($v);
        if (!$typOk || $v < $min || $v > $max) {
            throw new \InvalidArgumentException('limity.' . $k);
        }
    }

    /** @return list<string> */
    private static function katalogiPubliczne(array $w): array
    {
        $wynik = [];
        foreach ((array) ($w['katalogi_publiczne'] ?? []) as $k) {
            if (!is_string($k) || !self::bezwzgledna($k)) {
                throw new \InvalidArgumentException('katalogi_publiczne');
            }
            $wynik[] = $k;
        }
        return $wynik;
    }

    private static function sciezka(mixed $s, array $publiczne, string $nazwa): void
    {
        if (!is_string($s) || $s === '' || !self::bezwzgledna($s) || str_contains($s, "\0") || preg_match('#(^|[/\\\\])\.\.([/\\\\]|$)#', $s)) {
            throw new \InvalidArgumentException($nazwa);
        }
        foreach ($publiczne as $kat) {
            if (self::wKatalogu($s, $kat)) {
                throw new \InvalidArgumentException($nazwa . '_w_katalogu_publicznym');
            }
        }
    }

    private static function bezwzgledna(string $s): bool
    {
        return (bool) preg_match('#^(/|[A-Za-z]:[/\\\\])#', $s);
    }

    private static function normalizuj(string $s): string
    {
        $r = rtrim(strtr($s, '\\', '/'), '/');
        return DIRECTORY_SEPARATOR === '\\' ? strtolower($r) : $r;
    }

    private static function wKatalogu(string $sciezka, string $katalog): bool
    {
        $s = self::normalizuj(realpath($sciezka) ?: $sciezka);
        $k = self::normalizuj(realpath($katalog) ?: $katalog);
        return $s === $k || str_starts_with($s, $k . '/');
    }
}
