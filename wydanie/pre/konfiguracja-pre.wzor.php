<?php
declare(strict_types=1);

/*
 * Konfiguracja środowiska przedprodukcyjnego /pre/ (WZÓR). Na serwerze plik powstaje jako config/konfiguracja.php
 * poleceniem `wdroz-pre.sh konfiguracja`: klucz HMAC losowany na serwerze, plik 0600, nic nie jest wypisywane.
 * Środowisko TEST: osobna baza, temat [TEST]. Wysyłka zablokowana na dwa sposoby: `smtp.zablokowana` (żadne połączenie nie powstaje)
 * oraz host, nadawca i odbiorca w domenie .invalid (RFC 6761 – nie istnieje w DNS). Formularz zawsze kończy się błędem wysyłki.
 */
return [
    'srodowisko' => 'test',
    'tajne_klucze' => ['__KLUCZ__'],
    'baza' => '__KORZEN__/dane/limity.sqlite',
    'dziennik_katalog' => '__KORZEN__/dane/dziennik',
    'katalogi_publiczne' => ['__PUBLICZNY__'],
    'cron_wymagany' => __CRON__,
    'dozwolone_hosty' => ['__HOST__'],
    'smtp' => [
        'zablokowana' => true,                  // brak połączenia SMTP (TransportZablokowany); produkcja tej opcji nie przyjmie
        'host' => 'smtp.example.invalid',
        'port' => 587,
        'secure' => 'tls',
        'uzytkownik' => 'uzytkownik@example.invalid',
        'haslo' => 'brak',
        'od' => 'nadawca@example.invalid',
        'do' => 'odbiorca@example.invalid',
        'limit_czasu' => 5,
    ],
];
