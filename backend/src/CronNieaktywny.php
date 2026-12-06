<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/** Cron czyszczenia nie uruchamiał się w wymaganym czasie – żądania są odrzucane (fail closed, D-278). */
final class CronNieaktywny extends \RuntimeException
{
}
