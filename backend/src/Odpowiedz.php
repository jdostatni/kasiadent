<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/** Odpowiedź HTTP (JSON, bez szczegółów technicznych). Komunikaty dla użytkownika pozostają w zatwierdzonym JS formularza. */
final class Odpowiedz
{
    /** @param array<string,string> $naglowki */
    private function __construct(
        public readonly int $status,
        public readonly array $dane,
        public readonly array $naglowki,
    ) {
    }

    public static function ok(array $dane = []): self
    {
        return new self(200, ['ok' => true] + $dane, []);
    }

    public static function blad(int $status, string $blad, array $dodatki = [], array $naglowki = []): self
    {
        return new self($status, ['ok' => false, 'blad' => $blad] + $dodatki, $naglowki);
    }

    public function json(): string
    {
        return json_encode($this->dane, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_THROW_ON_ERROR);
    }

    public function wyslij(): void
    {
        http_response_code($this->status);
        header('Content-Type: application/json; charset=utf-8');
        header('Cache-Control: no-store');
        header('X-Content-Type-Options: nosniff');
        foreach ($this->naglowki as $k => $v) {
            header($k . ': ' . $v);
        }
        echo $this->json();
    }
}
