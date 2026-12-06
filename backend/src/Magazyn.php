<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/**
 * Magazyn liczników antyspamowych w SQLite (poza katalogiem publicznym; plik 0600 w katalogu 0700 – wdrożenie).
 * Tryb DELETE (bez pliku WAL), secure_delete=ON, synchronous=FULL (D-274 – szczegóły: propozycja).
 * Przechowuje wyłącznie: typ zdarzenia, pseudonimizowany identyfikator IP (lub NULL) i czas – bez treści wiadomości.
 */
final class Magazyn
{
    /** Najdłuższe okno limitów = granica usuwania (D-278): usuwane są dopiero wpisy, które wyszły z okna. */
    public const RETENCJA_S = 86400;

    private \PDO $pdo;
    private bool $utworzona = false;

    /**
     * @param bool $scisle tryb ścisły (produkcja): baza NIE jest tworzona automatycznie. Otwierana jest wyłącznie istniejąca baza
     *   tej instalacji (identyfikator w bazie = identyfikator w pliku znacznika obok bazy); w każdym innym przypadku MagazynNiedostepny
     *   i blokada wysyłki do świadomej interwencji (Magazyn::inicjuj). Tryb nieścisły (środowisko testowe) tworzy schemat sam
     *   i odnotowuje to (utworzona()).
     */
    public function __construct(string $sciezka, bool $scisle = false)
    {
        if ($scisle) {
            $znacznik = self::znacznikInstalacji($sciezka);
            if (!is_file($sciezka) || filesize($sciezka) === 0) {
                throw new MagazynNiedostepny($znacznik === null ? 'magazyn_niezainicjowany' : 'magazyn_utracony');
            }
            $this->pdo = self::polacz($sciezka, false);
            if (!self::maSchemat($this->pdo)) {
                throw new MagazynNiedostepny($znacznik === null ? 'magazyn_niezainicjowany' : 'magazyn_utracony');
            }
            $id = self::metaPobierz($this->pdo, 'instalacja');
            if ($znacznik === null || $id === null || !hash_equals($znacznik, $id)) {
                throw new MagazynNiedostepny('magazyn_obcy');
            }
            return;
        }
        $this->pdo = self::polacz($sciezka, true);
        // Brak schematu = baza nowa, pusta (plik 0 B) albo odtworzona po utracie: liczniki limitów i stan crona zaczynają się od zera.
        // Odnotowujemy to (meta „utworzono”, zdarzenie w dzienniku – Aplikacja, bin/czyszczenie.php), aby odtworzenie nie przeszło bez śladu.
        $this->utworzona = !self::maSchemat($this->pdo);
        self::utworzSchemat($this->pdo);
        if ($this->utworzona) {
            self::metaUstaw($this->pdo, 'utworzono', (string) time());
            @chmod($sciezka, 0600);
        }
    }

    /**
     * Świadoma inicjalizacja bazy (wyłącznie CLI: bin/czyszczenie.php --inicjuj [--po-utracie]). Tworzy schemat, losowy identyfikator
     * instalacji w bazie i ten sam identyfikator w pliku znacznika `<baza>.instalacja` (bez danych osobowych). Odmawia (wyjątek z kodem), gdy:
     * baza tej instalacji już działa (`juz_zainicjowana`); znacznik istnieje, a nie potwierdzono utraty (`utrata_wymaga_potwierdzenia`);
     * plik bazy istnieje i nie jest pusty (`plik_bazy_istnieje` – usunięcie lub przeniesienie starego pliku to decyzja administratora).
     * @return 'magazyn_zainicjowany'|'magazyn_odtworzony_po_utracie'
     */
    public static function inicjuj(string $sciezka, bool $poUtracie, int $teraz): string
    {
        $znacznik = self::znacznikInstalacji($sciezka);
        $plik = is_file($sciezka) && filesize($sciezka) > 0;
        if ($plik && $znacznik !== null) {
            $dziala = false;
            try {
                new self($sciezka, true);
                $dziala = true;
            } catch (\Throwable) {           // utracona, obca lub uszkodzona – dalej decydują warunki poniżej
            }
            if ($dziala) {
                throw new \RuntimeException('juz_zainicjowana');
            }
        }
        if ($znacznik !== null && !$poUtracie) {
            throw new \RuntimeException('utrata_wymaga_potwierdzenia');
        }
        if ($plik) {
            throw new \RuntimeException('plik_bazy_istnieje');
        }
        $id = bin2hex(random_bytes(16));
        $pdo = self::polacz($sciezka, true);
        self::utworzSchemat($pdo);
        self::metaUstaw($pdo, 'instalacja', $id);
        self::metaUstaw($pdo, 'zainicjowano', (string) $teraz);
        self::metaUstaw($pdo, 'tryb_inicjalizacji', $poUtracie ? 'po_utracie' : 'nowa');
        unset($pdo);
        @chmod($sciezka, 0600);
        $tmp = $sciezka . '.instalacja.tmp';
        if (file_put_contents($tmp, $id . "\n", LOCK_EX) === false || !rename($tmp, $sciezka . '.instalacja')) {
            throw new \RuntimeException('zapis_znacznika');
        }
        @chmod($sciezka . '.instalacja', 0600);
        return $poUtracie ? 'magazyn_odtworzony_po_utracie' : 'magazyn_zainicjowany';
    }

    private static function znacznikInstalacji(string $sciezka): ?string
    {
        $p = $sciezka . '.instalacja';
        if (!is_file($p)) {
            return null;
        }
        $v = trim((string) file_get_contents($p));
        return preg_match('/^[0-9a-f]{32}$/', $v) ? $v : null;
    }

    private static function polacz(string $sciezka, bool $tworz): \PDO
    {
        $opcje = [\PDO::ATTR_ERRMODE => \PDO::ERRMODE_EXCEPTION, \PDO::ATTR_DEFAULT_FETCH_MODE => \PDO::FETCH_NUM];
        if (!$tworz) {
            $opcje[\PDO::SQLITE_ATTR_OPEN_FLAGS] = \PDO::SQLITE_OPEN_READWRITE;   // bez SQLITE_OPEN_CREATE – brak pliku = wyjątek
        }
        $pdo = new \PDO('sqlite:' . $sciezka, null, null, $opcje);
        $pdo->exec('PRAGMA busy_timeout=2000');
        $pdo->exec('PRAGMA journal_mode=DELETE');
        $pdo->exec('PRAGMA secure_delete=ON');
        $pdo->exec('PRAGMA synchronous=FULL');
        return $pdo;
    }

    private static function maSchemat(\PDO $p): bool
    {
        return (int) $p->query("SELECT COUNT(*) FROM sqlite_master WHERE type = 'table' AND name IN ('zdarzenia', 'meta')")->fetchColumn() === 2;
    }

    private static function utworzSchemat(\PDO $p): void
    {
        $p->exec('CREATE TABLE IF NOT EXISTS zdarzenia (id INTEGER PRIMARY KEY, typ TEXT NOT NULL, ip TEXT, ts INTEGER NOT NULL)');
        $p->exec('CREATE INDEX IF NOT EXISTS zd_ts ON zdarzenia(ts)');
        $p->exec('CREATE INDEX IF NOT EXISTS zd_typ_ip_ts ON zdarzenia(typ, ip, ts)');
        $p->exec('CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT NOT NULL)');
    }

    /** Czy przy otwarciu utworzono schemat (baza nowa, pusta lub odtworzona po utracie – limity i stan crona od zera). */
    public function utworzona(): bool
    {
        return $this->utworzona;
    }

    /** Krótka, atomowa transakcja (BEGIN IMMEDIATE) – serializuje równoległe żądania; SMTP wykonuje się poza nią (D-270). */
    public function transakcja(callable $f): mixed
    {
        $this->pdo->exec('BEGIN IMMEDIATE');
        try {
            $wynik = $f($this->pdo);
            $this->pdo->exec('COMMIT');
            return $wynik;
        } catch (\Throwable $e) {
            try {
                $this->pdo->exec('ROLLBACK');
            } catch (\Throwable) {
            }
            throw $e;
        }
    }

    /**
     * Usuwa wpisy, które wyszły z najdłuższego okna (ts <= teraz − 24 h) – nigdy wcześniej, więc okna liczone są w pełni.
     * Zapisuje czas czyszczenia oraz największy wiek wpisu przed usunięciem (pomiar retencji operacyjnej, D-278).
     * @return array{usuniete:int, max_wiek_s:int}
     */
    public static function czysc(\PDO $p, int $teraz): array
    {
        $min = $p->query('SELECT MIN(ts) FROM zdarzenia')->fetchColumn();
        $wiek = ($min === null || $min === false) ? 0 : max(0, $teraz - (int) $min);
        $st = $p->prepare('DELETE FROM zdarzenia WHERE ts <= ?');
        $st->execute([$teraz - self::RETENCJA_S]);
        $usuniete = $st->rowCount();
        self::metaUstaw($p, 'ostatnie_czyszczenie', (string) $teraz);
        self::metaUstaw($p, 'max_wiek_s', (string) $wiek);
        $maks = (int) (self::metaPobierz($p, 'max_wiek_s_maks') ?? 0);
        if ($wiek > $maks) {
            self::metaUstaw($p, 'max_wiek_s_maks', (string) $wiek);
        }
        return ['usuniete' => $usuniete, 'max_wiek_s' => $wiek];
    }

    public static function metaPobierz(\PDO $p, string $k): ?string
    {
        $st = $p->prepare('SELECT v FROM meta WHERE k = ?');
        $st->execute([$k]);
        $v = $st->fetchColumn();
        return $v === false ? null : (string) $v;
    }

    public static function metaUstaw(\PDO $p, string $k, string $v): void
    {
        $p->prepare('INSERT INTO meta(k, v) VALUES(?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v')->execute([$k, $v]);
    }

    /** Czyszczenie jako osobna transakcja (cron). */
    public function czyscTeraz(int $teraz): array
    {
        return $this->transakcja(function (\PDO $p) use ($teraz) {
            $w = self::czysc($p, $teraz);
            self::metaUstaw($p, 'cron_ostatni', (string) $teraz);   // znacznik życia crona – tylko tu (nie przy żądaniach)
            return $w;
        });
    }

    /** Stan do przeglądu miesięcznego (D-262) – wyłącznie liczby, bez danych osobowych. */
    public function status(int $teraz): array
    {
        return $this->transakcja(function (\PDO $p) use ($teraz) {
            $n = (int) $p->query('SELECT COUNT(*) FROM zdarzenia')->fetchColumn();
            $min = $p->query('SELECT MIN(ts) FROM zdarzenia')->fetchColumn();
            return [
                'wpisow' => $n,
                'najstarszy_wiek_s' => ($min === null || $min === false) ? 0 : max(0, $teraz - (int) $min),
                'ostatnie_czyszczenie' => self::metaPobierz($p, 'ostatnie_czyszczenie'),
                'cron_ostatni' => self::metaPobierz($p, 'cron_ostatni'),
                'pierwsze_uruchomienie' => self::metaPobierz($p, 'pierwsze_uruchomienie'),
                'utworzono' => self::metaPobierz($p, 'utworzono'),
                'zainicjowano' => self::metaPobierz($p, 'zainicjowano'),
                'tryb_inicjalizacji' => self::metaPobierz($p, 'tryb_inicjalizacji'),
                'max_wiek_s_ostatni' => self::metaPobierz($p, 'max_wiek_s'),
                'max_wiek_s_maks' => self::metaPobierz($p, 'max_wiek_s_maks'),
            ];
        });
    }
}
