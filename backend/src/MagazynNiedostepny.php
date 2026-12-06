<?php
declare(strict_types=1);

namespace KasiaDent\Kontakt;

/**
 * Baza limitów nie jest świadomie zainicjowaną bazą tej instalacji (tryb ścisły – produkcja). Wysyłka jest zablokowana
 * (503, fail closed) do czasu świadomej interwencji: `php bin/czyszczenie.php --inicjuj` (nowa instalacja) albo
 * `--inicjuj --po-utracie` (po utracie bazy). Kod (getMessage) trafia do dziennika – bez ścieżek i danych osobowych:
 *  - magazyn_niezainicjowany – brak bazy i brak znacznika instalacji (nowa instalacja przed inicjalizacją),
 *  - magazyn_utracony        – znacznik instalacji istnieje, a baza zniknęła, jest pusta lub nie ma schematu,
 *  - magazyn_obcy            – baza nie należy do tej instalacji (inny identyfikator) albo brak znacznika przy istniejącej bazie.
 */
final class MagazynNiedostepny extends \RuntimeException
{
}
