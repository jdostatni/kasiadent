<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/**
 * Obsługa żądania formularza. Kolejność: najtańsze kontrole najpierw (metoda, typ, rozmiar, Origin), potem limity
 * żądań per IP, honeypot, znacznik czasu, walidacja, atomowa rezerwacja limitu wysyłek, SMTP poza transakcją.
 * Każdy wyjątek mechanizmu antyspamowego/magazynu = fail closed (503, brak wysyłki) – D-270 pkt 7–8, D-278 pkt 6.
 */
final class Endpoint
{
    public const POLE_PULAPKA = 'adres_www';   // honeypot – ukryte pole, które człowiek zostawia puste
    public const POLE_ZNACZNIK = 'znacznik';

    /** @param \Closure():int $zegar */
    public function __construct(
        private readonly Konfiguracja $konf,
        private readonly Limity $limity,
        private readonly Znacznik $znacznik,
        private readonly Transport $transport,
        private readonly Dziennik $dziennik,
        private readonly \Closure $zegar,
    ) {
    }

    /** GET – wystawienie podpisanego znacznika czasu (bez stanu, bez cookies, bez zapisu danych). */
    public function wystawZnacznik(string $metoda): Odpowiedz
    {
        if ($metoda !== 'GET') {
            return Odpowiedz::blad(405, 'metoda', [], ['Allow' => 'GET']);
        }
        return Odpowiedz::ok(['znacznik' => $this->znacznik->wystaw(($this->zegar)())]);
    }

    public function obsluz(Zadanie $z): Odpowiedz
    {
        $teraz = ($this->zegar)();
        $c = $this->konf->limity;
        try {
            if ($z->metoda !== 'POST') {
                return $this->odmowa(405, 'metoda', 'metoda', $teraz, ['Allow' => 'POST']);
            }
            $typ = strtolower(trim(explode(';', $z->typTresci)[0]));
            if ($typ !== 'application/x-www-form-urlencoded') {       // multipart i inne nieobsługiwane (D-279)
                return $this->odmowa(415, 'typ', 'typ_tresci', $teraz);
            }
            $max = (int) $c['max_rozmiar_zadania_b'];
            if (($z->dlugosc !== null && $z->dlugosc > $max) || strlen($z->cialo) > $max) {
                return $this->odmowa(413, 'rozmiar', 'rozmiar', $teraz);
            }
            $origin = $this->origin($z);
            if ($origin === 'zly') {
                return $this->odmowa(403, 'origin', 'origin', $teraz);
            }
            $ipy = AdresIp::klucze($z->adres, $this->konf->tajneKlucze, (int) $c['ipv6_prefiks']);

            $d = $this->limity->dopuscZadanie($ipy, $teraz, $origin === 'brak');
            if (!$d->ok) {
                return $this->odmowa(429, 'limit', $d->kod ?? 'limit', $teraz, ['Retry-After' => (string) $d->retryAfter]);
            }

            $dane = [];
            parse_str($z->cialo, $dane);

            if (($dane[self::POLE_PULAPKA] ?? '') !== '') {
                return $this->niepoprawne($ipy[0], 'honeypot', $teraz, 422, 'odrzucone');
            }
            $kodZnacznika = $this->znacznik->sprawdz($dane[self::POLE_ZNACZNIK] ?? null, $teraz, (int) $c['min_czas_wypelnienia_s'], (int) $c['znacznik_max_wiek_s']);
            if ($kodZnacznika !== null) {
                return $this->niepoprawne($ipy[0], 'znacznik_' . $kodZnacznika, $teraz, 422, 'odrzucone');
            }
            [$wartosci, $bledy] = (new Walidator($c))->waliduj($dane);
            if ($bledy !== []) {
                return $this->niepoprawne($ipy[0], 'walidacja', $teraz, 422, 'walidacja', ['pola' => $bledy]);
            }

            $r = $this->limity->zarezerwujWysylke($ipy, $teraz);   // atomowo, przed SMTP (D-270 pkt 4–5)
            if (!$r->ok) {
                return $this->odmowa(429, 'limit', $r->kod ?? 'limit', $teraz, ['Retry-After' => (string) $r->retryAfter]);
            }
        } catch (\Throwable $e) {
            $this->dziennik->zdarzenie($e instanceof CronNieaktywny ? 'cron_nieaktywny' : 'awaria_antyspam', $teraz);
            return Odpowiedz::blad(503, 'awaria');                  // fail closed
        }

        // SMTP poza transakcją i bez blokady pliku; rezerwacja limitu zostaje także po błędzie SMTP (D-270 pkt 3).
        try {
            $jezyk = ($dane['jezyk'] ?? '') === 'en' ? 'en' : 'pl';   // tylko oznaczenie w treści; inne wartości ignorowane
            [$temat, $tresc] = Wiadomosc::zbuduj($this->konf->jestTest(), $wartosci, $teraz, $jezyk);
            $this->transport->wyslij($temat, $tresc, $wartosci['email']);
        } catch (\Throwable) {
            $this->dziennik->zdarzenie('smtp_blad', $teraz);
            return Odpowiedz::blad(503, 'wysylka');
        }
        $this->dziennik->zdarzenie('wyslano', $teraz);
        return Odpowiedz::ok();
    }

    private function niepoprawne(string $ip, string $kod, int $teraz, int $status, string $blad, array $dodatki = []): Odpowiedz
    {
        $this->limity->zapiszNiepoprawne($ip, $teraz);    // wyjątek -> fail closed w wywołującym
        $this->dziennik->zdarzenie($kod, $teraz);
        return Odpowiedz::blad($status, $blad, $dodatki);
    }

    private function odmowa(int $status, string $blad, string $kod, int $teraz, array $naglowki = []): Odpowiedz
    {
        $this->dziennik->zdarzenie($kod, $teraz);
        return Odpowiedz::blad($status, $blad, [], $naglowki);
    }

    /** @return 'ok'|'brak'|'zly' – Origin to dodatkowa kontrola; brak obu nagłówków nie jest odrzucany (inne limity) */
    private function origin(Zadanie $z): string
    {
        $zrodlo = $z->origin;
        if ($zrodlo === null || $zrodlo === '') {
            $zrodlo = $z->referer;
        }
        if ($zrodlo === null || $zrodlo === '') {
            return 'brak';
        }
        $u = parse_url($zrodlo);
        $host = strtolower((string) ($u['host'] ?? ''));
        $schemat = strtolower((string) ($u['scheme'] ?? ''));
        $schematOk = $schemat === 'https' || ($this->konf->jestTest() && $schemat === 'http');
        return $schematOk && in_array($host, $this->konf->dozwoloneHosty, true) ? 'ok' : 'zly';
    }
}
