<?php
declare(strict_types=1);

/*
 * Konfiguracja produkcyjna formularza (WZÓR, bez sekretów). Plik config/konfiguracja.php powstaje na serwerze poleceniem
 * `wdroz-prod.sh konfiguracja` (ustaw-konfiguracje.php): klucz HMAC losowany na serwerze, hasło SMTP wpisuje właściciel
 * w ukrytym polu terminala (D-265), plik 0600, nic poufnego nie jest wypisywane ani zapisywane w Git.
 * Progi antyspamowe: zatwierdzone wartości domyślne z src/Konfiguracja.php (D-280) – tu celowo nieustawiane.
 */
return [
    'srodowisko' => 'produkcja',
    'tajne_klucze' => [__KLUCZ__],
    'baza' => __BAZA__,
    'dziennik_katalog' => __DZIENNIK__,
    'katalogi_publiczne' => __PUBLICZNE__,
    'dozwolone_hosty' => ['www.kasiadent.pl', 'kasiadent.pl'],
    'smtp' => [
        'host' => __HOST__,
        'port' => __PORT__,
        'secure' => __SECURE__,
        'uzytkownik' => __UZYTKOWNIK__,
        'haslo' => __HASLO__,
        'od' => __OD__,
        'do' => 'kontakt@kasiadent.pl',     // D-261
        'limit_czasu' => 10,
    ],
];
