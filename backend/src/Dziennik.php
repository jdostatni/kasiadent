<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/**
 * Dziennik zdarzeń technicznych (D-058): wyłącznie czas i kod zdarzenia – bez IP, treści, imienia, telefonu i e-maila.
 * Błąd zapisu dziennika nie przerywa obsługi żądania. Rotacja miesięczna; usuwanie starych plików – bin/czyszczenie.php.
 */
final class Dziennik
{
    public function __construct(private readonly ?string $katalog)
    {
    }

    public function zdarzenie(string $kod, int $teraz): void
    {
        if ($this->katalog === null || !preg_match('/^[a-z0-9_]{1,40}$/', $kod)) {
            return;
        }
        $plik = rtrim($this->katalog, '/\\') . '/kontakt-' . gmdate('Y-m', $teraz) . '.log';
        @file_put_contents($plik, gmdate('Y-m-d\TH:i:s\Z', $teraz) . ' ' . $kod . "\n", FILE_APPEND | LOCK_EX);
    }

    /** Usuwa pliki dzienników starsze niż podana liczba dni (wg daty modyfikacji). Zwraca liczbę usuniętych. */
    public function czysc(int $dni, int $teraz): int
    {
        if ($this->katalog === null || !is_dir($this->katalog)) {
            return 0;
        }
        $usuniete = 0;
        foreach (glob(rtrim($this->katalog, '/\\') . '/kontakt-*.log') ?: [] as $plik) {
            if (filemtime($plik) < $teraz - $dni * 86400 && @unlink($plik)) {
                $usuniete++;
            }
        }
        return $usuniete;
    }
}
