<?php
declare(strict_types=1);

/*
 * PRZYKŁADOWA konfiguracja – wyłącznie FIKCYJNE wartości. Rzeczywisty plik config/konfiguracja.php (hasło SMTP, klucze HMAC)
 * tworzy i wypełnia samodzielnie właściciel na serwerze; jest ignorowany przez Git i NIE może trafić do repozytorium,
 * do katalogu publicznego, poleceń, raportów ani zrzutów ekranu (D-265). Osobna konfiguracja dla testu i produkcji.
 *
 * Klucze generuje się lokalnie, np.:  php -r "echo base64_encode(random_bytes(32)), PHP_EOL;"
 */
return [
    'srodowisko' => 'test',                     // 'test' (tryb [TEST] w temacie i treści, D-264/D-269/D-277) albo 'produkcja'

    // pierwszy klucz – bieżący; drugi (opcjonalnie) – poprzedni, tylko na czas rotacji (okno nakładania ≤ 24 h, D-274)
    'tajne_klucze' => [
        'ZASTAP-WLASNYM-KLUCZEM-BASE64-MIN-32-BAJTY-0000000000=',
    ],

    // baza SQLite POZA katalogiem publicznym (katalog 0700, plik 0600); w produkcji tworzona wyłącznie przez
    // `php bin/czyszczenie.php --inicjuj` (obok powstaje znacznik <baza>.instalacja) – osobny katalog ułatwia wyłączenie z kopii
    'baza' => '/sciezka/poza/public_html/kontakt/limity.sqlite',
    'dziennik_katalog' => '/sciezka/poza/public_html/kontakt/dziennik',

    // Katalogi serwowane przez WWW (np. public_html). Wymagane w produkcji: baza, dziennik i plik konfiguracji nie mogą w nich leżeć.
    'katalogi_publiczne' => ['/sciezka/poza/public_html-to-jest-katalog-publiczny'],

    // 'cron_wymagany' => true,                 // w produkcji zawsze true (kontrola ostatniego uruchomienia crona czyszczenia, fail closed)

    // dozwolone hosty dla kontroli Origin/Referer (dodatkowa kontrola, nie jedyne zabezpieczenie)
    'dozwolone_hosty' => ['host-testowy.example'],

    'smtp' => [
        'host' => 'smtp.example.invalid',
        'port' => 587,
        'secure' => 'tls',                      // 'tls' | 'ssl'; 'none' wyłącznie w środowisku testowym (atrapa SMTP)
        'uzytkownik' => 'uzytkownik@example.invalid',
        'haslo' => 'FIKCYJNE-HASLO',
        'od' => 'nadawca@example.invalid',      // uwierzytelniony nadawca SMTP (From)
        'do' => 'odbiorca@example.invalid',     // docelowo kontakt@kasiadent.pl (D-261) – dopiero po konfiguracji poczty
        'limit_czasu' => 10,
    ],

    // Progi: wszystkie zatwierdzone (D-118, D-263, D-270, D-280) i mają wartości domyślne w src/Konfiguracja.php – zwykle
    // nie trzeba nic ustawiać. W produkcji wartości zatwierdzonych NIE wolno nadpisać (konfiguracja zostanie odrzucona).
    // W środowisku 'test' nadpisania są dozwolone wyłącznie do lokalnych testów. Zatwierdzenie progów nie jest zgodą na
    // uruchomienie produkcyjne (RODO, Gmail, retencja, SMTP, Hostido – README, warunki przed wdrożeniem).
    'limity' => [
        // przykład (tylko test): 'wysylki_ip_60min' => 2,
    ],
];
