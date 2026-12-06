<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/**
 * Atomowe liczniki i limity. Okna są ruchome i pełne: zliczane są zdarzenia z ts > teraz − okno (D-278).
 *
 * Semantyka D-270:
 *  - błędy walidacji nie zużywają limitu wysyłek (zapisują się tylko jako zdarzenia „nie”, osobny licznik);
 *  - poprawnie zwalidowana próba przyjęta do wysyłki zużywa limit (rezerwacja przed SMTP);
 *  - błąd SMTP po rezerwacji limitu nie zwalnia rezerwacji;
 *  - kontrola i rezerwacja są atomowe (jedna krótka transakcja BEGIN IMMEDIATE), SMTP poza transakcją;
 *  - żaden wyjątek mechanizmu nie jest połykany – wywołujący stosuje fail closed.
 */
final class Limity
{
    public const OKNO_10MIN = 600;
    public const OKNO_60MIN = 3600;
    public const OKNO_24H = 86400;

    public function __construct(private readonly Magazyn $magazyn, private readonly array $limity)
    {
    }

    /**
     * Wszystkie dopuszczone żądania POST z IP (niezależnie od limitu wysyłek), niepoprawne żądania z IP,
     * tryb obniżony przy presji globalnej (propozycje D-274/D-279; progi konfigurowalne).
     * @param list<string> $ipy
     */
    public function dopuscZadanie(array $ipy, int $teraz, bool $bezOrigin): Decyzja
    {
        $c = $this->limity;
        return $this->magazyn->transakcja(function (\PDO $p) use ($ipy, $teraz, $bezOrigin, $c): Decyzja {
            Magazyn::czysc($p, $teraz);
            self::sprawdzCron($p, $teraz, $c);
            $obnizony = (int) (Magazyn::metaPobierz($p, 'tryb_obnizony_do') ?? 0) > $teraz;
            $l10 = $obnizony ? (int) $c['tryb_obnizony_zadania_ip_10min'] : (int) $c['zadania_ip_10min'];
            $l24 = (int) $c['zadania_ip_24h'];
            $ln = (int) $c['niepoprawne_ip_60min'];
            if ($bezOrigin) {
                $w = (float) $c['bez_origin_wspolczynnik'];
                $l10 = max(1, (int) floor($l10 * $w));
                $l24 = max(1, (int) floor($l24 * $w));
                $ln = max(1, (int) floor($ln * $w));
            }
            $retry = 0;
            foreach ([['zad', self::OKNO_10MIN, $l10], ['zad', self::OKNO_24H, $l24], ['nie', self::OKNO_60MIN, $ln]] as [$typ, $okno, $max]) {
                $n = self::licz($p, $typ, $ipy, $okno, $teraz);
                if ($n >= $max) {
                    $retry = max($retry, self::retryPo($p, $typ, $ipy, $okno, $max, $n, $teraz));
                }
            }
            if ($retry > 0) {
                return Decyzja::odmowa('limit_zadan', $retry);
            }
            self::dodaj($p, 'zad', $ipy[0], $teraz);
            // Presja globalna liczy wyłącznie żądania dopuszczone przez limity per IP (jeden IP nie wypełni licznika).
            if (self::licz($p, 'zad', null, 60, $teraz) >= (int) $c['presja_zadan_na_min']) {
                // Tryb obniżony ma ograniczony czas i obowiązkową przerwę – rozproszony atak nie utrzyma go bez końca.
                // Nie blokuje nikogo całkowicie (dolna granica 3 żądania / 10 min na IP) i nie dotyka limitów wysyłek.
                $do = (int) (Magazyn::metaPobierz($p, 'tryb_obnizony_do') ?? 0);
                $przerwaDo = (int) (Magazyn::metaPobierz($p, 'tryb_obnizony_przerwa_do') ?? 0);
                if ($teraz >= $do && $teraz >= $przerwaDo) {
                    $nowyDo = $teraz + (int) $c['tryb_obnizony_s'];
                    Magazyn::metaUstaw($p, 'tryb_obnizony_do', (string) $nowyDo);
                    Magazyn::metaUstaw($p, 'tryb_obnizony_przerwa_do', (string) ($nowyDo + (int) $c['tryb_obnizony_przerwa_s']));
                }
            }
            return Decyzja::ok();
        });
    }

    /** Zapis żądania odrzuconego jako niepoprawne (walidacja, honeypot, znacznik) – osobny licznik, nie limit wysyłek. */
    public function zapiszNiepoprawne(string $ip, int $teraz): void
    {
        $this->magazyn->transakcja(function (\PDO $p) use ($ip, $teraz): void {
            self::dodaj($p, 'nie', $ip, $teraz);
        });
    }

    /**
     * Atomowa kontrola i rezerwacja limitu wysyłek (D-263): z IP 3/60 min i 5/24 h, globalnie 100/24 h.
     * Rezerwacja przed rozpoczęciem SMTP; globalny wiersz bez identyfikatora IP.
     * @param list<string> $ipy
     */
    public function zarezerwujWysylke(array $ipy, int $teraz): Decyzja
    {
        $c = $this->limity;
        return $this->magazyn->transakcja(function (\PDO $p) use ($ipy, $teraz, $c): Decyzja {
            Magazyn::czysc($p, $teraz);
            self::sprawdzCron($p, $teraz, $c);
            $retry = 0;
            $sprawdzenia = [
                ['wys', $ipy, self::OKNO_60MIN, (int) $c['wysylki_ip_60min']],
                ['wys', $ipy, self::OKNO_24H, (int) $c['wysylki_ip_24h']],
                ['wys_g', null, self::OKNO_24H, (int) $c['wysylki_globalnie_24h']],
            ];
            foreach ($sprawdzenia as [$typ, $ip, $okno, $max]) {
                $n = self::licz($p, $typ, $ip, $okno, $teraz);
                if ($n >= $max) {
                    $retry = max($retry, self::retryPo($p, $typ, $ip, $okno, $max, $n, $teraz));
                }
            }
            if ($retry > 0) {
                return Decyzja::odmowa('limit_wysylek', $retry);
            }
            self::dodaj($p, 'wys', $ipy[0], $teraz);
            self::dodaj($p, 'wys_g', null, $teraz);
            return Decyzja::ok();
        });
    }

    /**
     * Kontrola ostatniego uruchomienia crona czyszczenia (D-278, fail closed). Obecność czyszczenia przy żądaniach nie dowodzi,
     * że cron działa – dowodem jest znacznik czasu zapisywany wyłącznie przez bin/czyszczenie.php. Pierwsze uruchomienie
     * aplikacji ma ograniczoną tolerancję (od pierwszego żądania), potem brak crona = wyjątek (503, brak wysyłki).
     */
    private static function sprawdzCron(\PDO $p, int $teraz, array $c): void
    {
        if (empty($c['cron_wymagany'])) {
            return;
        }
        $pierwsze = Magazyn::metaPobierz($p, 'pierwsze_uruchomienie');
        if ($pierwsze === null) {
            Magazyn::metaUstaw($p, 'pierwsze_uruchomienie', (string) $teraz);
            $pierwsze = (string) $teraz;
        }
        $cron = Magazyn::metaPobierz($p, 'cron_ostatni');
        $cisza = $cron === null ? $teraz - (int) $pierwsze : $teraz - (int) $cron;
        $maks = $cron === null ? (int) $c['cron_start_tolerancja_s'] : (int) $c['cron_max_cisza_s'];
        if ($cisza > $maks) {
            throw new CronNieaktywny('cron_nieaktywny');
        }
    }

    private static function dodaj(\PDO $p, string $typ, ?string $ip, int $teraz): void
    {
        $p->prepare('INSERT INTO zdarzenia(typ, ip, ts) VALUES(?, ?, ?)')->execute([$typ, $ip, $teraz]);
    }

    /** @param list<string>|null $ipy null = bez filtra IP (licznik globalny) */
    private static function licz(\PDO $p, string $typ, ?array $ipy, int $okno, int $teraz): int
    {
        [$sql, $par] = self::warunek($typ, $ipy, $okno, $teraz);
        $st = $p->prepare('SELECT COUNT(*) FROM zdarzenia WHERE ' . $sql);
        $st->execute($par);
        return (int) $st->fetchColumn();
    }

    /** Czas (s) do zwolnienia miejsca w oknie: wpis, który musi wyjść z okna, aby liczba spadła poniżej limitu. */
    private static function retryPo(\PDO $p, string $typ, ?array $ipy, int $okno, int $max, int $liczba, int $teraz): int
    {
        [$sql, $par] = self::warunek($typ, $ipy, $okno, $teraz);
        $st = $p->prepare('SELECT ts FROM zdarzenia WHERE ' . $sql . ' ORDER BY ts ASC LIMIT 1 OFFSET ' . max(0, $liczba - $max));
        $st->execute($par);
        $ts = $st->fetchColumn();
        return $ts === false ? 1 : max(1, (int) $ts + $okno - $teraz);
    }

    /** @return array{0:string,1:list<int|string>} */
    private static function warunek(string $typ, ?array $ipy, int $okno, int $teraz): array
    {
        $sql = 'typ = ? AND ts > ?';
        $par = [$typ, $teraz - $okno];
        if ($ipy !== null) {
            $sql .= ' AND ip IN (' . implode(',', array_fill(0, count($ipy), '?')) . ')';
            array_push($par, ...$ipy);
        } elseif ($typ === 'wys_g') {
            $sql .= ' AND ip IS NULL';
        }
        return [$sql, $par];
    }
}
