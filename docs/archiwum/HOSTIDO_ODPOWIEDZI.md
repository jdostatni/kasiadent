# Hostido – co wysłać, jakie odpowiedzi są potrzebne i co można zrobić bez nich

> **ARCHIWALNE (D-307–D-309, 2026-12-14):** zapytania nie wysyłamy, na odpowiedź nie czekamy. Obowiązują decyzje w rejestrze i `docs/archiwum/DECYZJE_PRZED_PUBLIKACJA.md`.

**Stan:** 2026-12-14. Zapytanie **nie zostało wysłane**.

## 1. Tekst gotowy do wysłania

`docs/archiwum/HOSTIDO_ZAPYTANIE_KOPIE.md` – 9 pytań, aktualne, żadne nie ma jeszcze odpowiedzi. Brakuje tylko podpisu. Wysłanie: właściciel przez Panel Klienta (zalecane) albo z adresu przypisanego do konta. Pytanie 9 (umowa powierzenia) zostaje – bez niej nie da się zamknąć części RODO.

## 2. Zamknięcie warunku PP-2 (kopie standardowe)

| Otwarty punkt PP-2 | Pytania | Potrzebna odpowiedź |
|---|---|---|
| rzeczywista retencja w naszym pakiecie | 3 (i nazwa pakietu) | liczba dni dla kopii dziennych i tygodniowych |
| zakres danych w kopiach | 3, 5, 8 | czy obejmują pliki poza `public_html`, logi, skrzynki |
| miejsce i zabezpieczenia | 3, 4 | kraj, EOG, szyfrowanie, dostęp |
| usuwanie i wyłączenie z kopii | 1, 2 | czy to możliwe i po jakim czasie dane znikają same |
| ocena prawna | — | `docs/archiwum/PYTANIA_DO_PRAWNIKA.md` pkt D |

## 3. Znaczniki w polityce prywatności

| Znacznik | Treść | Źródło odpowiedzi |
|---|---|---|
| H1 | pełna nazwa dostawcy i miejsce serwerów | pytania 4 i 9 |
| H2 | retencja kopii [liczba] | pytania 3 i 8 oraz nazwa pakietu |
| H3 | retencja logów | pytania 5 i 6 |

## 4. Odpowiedzi wpływające na konfigurację produkcyjną

| Odpowiedź | Wpływ |
|---|---|
| 1: można wyłączyć katalog z kopii | baza limitów w `~/domains/kasiadent.pl/dane/` – do wyłączenia tego katalogu (wymagałoby też zmiany PP-2) |
| 6: zapora zapisuje treść pól formularza | wyłączyć to dla konta przed uruchomieniem formularza albo uwzględnić w polityce |
| 7: przekierowanie zostawia kopię / nie zostawia | czy `kontakt@` ma być skrzynką, czy samym przekierowaniem (D-261 pkt 4) |
| 4, 9: poza Polską lub podwykonawcy spoza EOG | zmiana sekcji 6 i 7 polityki |

## 5. Co można zrobić bez czekania na odpowiedź

- Odczytać w panelu nazwę pakietu (potrzebna do H2) i sprawdzić, czy jest zakładka umowy powierzenia (według publicznych materiałów: Panel Klienta → RODO). Zawarcie umowy to czynność właściciela.
- Dodać domeny do konta, wybrać PHP 8.3, przygotować certyfikaty (osobne zgody).
- Narzędzia połączenia i aplikacji dla produkcji są gotowe (`docs/archiwum/WDROZENIE_PRODUKCYJNE.md`); czekają na zgody właściciela.
- Przekazać prawnikowi pytania, które nie zależą od Hostido (A, B, C, E, F).
