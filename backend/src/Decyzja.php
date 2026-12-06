<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

final class Decyzja
{
    private function __construct(
        public readonly bool $ok,
        public readonly ?string $kod,
        public readonly int $retryAfter,
    ) {
    }

    public static function ok(): self
    {
        return new self(true, null, 0);
    }

    public static function odmowa(string $kod, int $retryAfter): self
    {
        return new self(false, $kod, max(1, $retryAfter));
    }
}
