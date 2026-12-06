<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/**
 * Dziennik zdarzeń technicznych (D-058): wyłącznie czas i kod zdarzenia – bez IP, treści, imienia, telefonu i e-maila.
 * Błąd zapisu dziennika nie przerywa obsługi żądania. Pliki dzienne (kontakt-RRRR-MM-DD.log, UTC), więc retencja `logi_retencja_dni`
 * jest dotrzymana z dokładnością do doby (przy plikach miesięcznych wpis mógł żyć do ok. 61 dni); usuwanie – bin/czyszczenie.php.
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
        $plik = rtrim($this->katalog, '/\\') . '/kontakt-' . gmdate('Y-m-d', $teraz) . '.log';
        @file_put_contents($plik, gmdate('Y-m-d\TH:i:s\Z', $teraz) . ' ' . $kod . "\n", FILE_APPEND | LOCK_EX);
    }

    /**
     * Usuwa pliki dzienne, których doba (UTC) w całości wyszła z okna retencji: plik dnia D – gdy koniec doby D <= teraz − dni.
     * Najstarszy wpis ma więc najwyżej `dni` dni (+ odstęp między uruchomieniami crona). Inne pliki kontakt-*.log (dawne miesięczne) – wg mtime.
     * Zwraca liczbę usuniętych.
     */
    public function czysc(int $dni, int $teraz): int
    {
        if ($this->katalog === null || !is_dir($this->katalog)) {
            return 0;
        }
        $granica = $teraz - $dni * 86400;
        $usuniete = 0;
        foreach (glob(rtrim($this->katalog, '/\\') . '/kontakt-*.log') ?: [] as $plik) {
            if (preg_match('/kontakt-(\d{4})-(\d{2})-(\d{2})\.log$/', $plik, $m)) {
                $stary = gmmktime(0, 0, 0, (int) $m[2], (int) $m[3], (int) $m[1]) + 86400 <= $granica;
            } else {
                $stary = filemtime($plik) < $granica;
            }
            if ($stary && @unlink($plik)) {
                $usuniete++;
            }
        }
        return $usuniete;
    }
}
