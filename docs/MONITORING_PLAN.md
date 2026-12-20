# Plan monitorowania i utrzymania po publikacji

**Aktualizacja 2026-12-20 (D-344):** dostępność, certyfikaty, przekierowania, DNS, sitemapę i formularz (bez wysyłki) sprawdza automatycznie prywatne repozytorium `jdostatni/kasiadent-monitoring` (instrukcja w jego `README.md`). Zastępuje to ręczne wiersze „Dostępność strony” i „Certyfikat HTTPS”. Pozostałe wiersze to nadal **propozycja** (stan 2026-12-14). Bez nowych płatnych usług (D-221). Odpowiedzialny „Claude” oznacza kontrolę wykonywaną w sesji na polecenie właściciela albo jako zadanie zaplanowane, jeśli właściciel je zatwierdzi.

| Co | Jak często | Jak | Nieprawidłowość | Działanie | Kto |
|---|---|---|---|---|---|
| Dostępność strony | raz w tygodniu i po każdym zgłoszeniu | otworzyć `https://www.kasiadent.pl/` i `/en/` | brak odpowiedzi, błąd 5xx, pusta strona | status Hostido; `porownaj`; wycofanie według `docs/archiwum/WDROZENIE_PRODUKCYJNE.md` | właściciel; diagnoza Claude |
| Certyfikat HTTPS | raz w miesiącu | `kontrola-prod.py` (dni do wygaśnięcia) | mniej niż 14 dni albo ostrzeżenie w przeglądarce | odnowienie w panelu | Claude / właściciel |
| Domeny | 90, 60 i 30 dni przed terminem | przypomnienia w kalendarzu (SEO.md 3) | brak automatycznego odnowienia | przedłużyć w AfterMarket | właściciel |
| Cron formularza | po wdrożeniu po 24 h, potem raz w miesiącu | `php bin/czyszczenie.php --status` | `cron_ostatni` starszy niż kilka minut | sprawdzić crontab i dziennik błędów; formularz sam blokuje wysyłkę (503) | Claude |
| Błędy formularza | raz w miesiącu i gdy pacjent zgłosi problem | dziennik zdarzeń (kody); raz na kwartał wiadomość próbna | dużo `smtp`/`awaria`, brak wiadomości próbnej | SMTP, hasło, limity; w razie potrzeby telefon i e-mail pozostają na stronie | Claude; wiadomość próbna – właściciel |
| Limit 100 wysyłek / 24 h | jak wyżej | dziennik (odmowy limitu) | limit wyczerpany przez spam | decyzja o dodatkowym zabezpieczeniu (ryzyko D-263) | właściciel |
| Aktualizacje bezpieczeństwa | raz na kwartał | wydania PHPMailer i obsługiwana wersja PHP | ogłoszona luka, koniec wsparcia PHP | aktualizacja osobnym PR i wdrożeniem za zgodą | Claude; zgoda właściciela |
| Kopie zapasowe | raz na kwartał | jest kopia w panelu; zatwierdzone wydanie i manifest są lokalnie | brak kopii lub wydania | kontakt z Hostido; odbudowa z Git | właściciel / Claude |
| Logi hostingu | raz w miesiącu | błędy w panelu | powtarzające się 5xx, 404 na ważnych adresach | poprawka lub przekierowanie | Claude |
| Korespondencja | raz w miesiącu (D-262) | skrzynka, archiwum, wysłane, kosz, kopie na Hostido | wiadomości starsze niż 180 dni po zakończeniu sprawy | usunąć ręcznie (z wyjątkami) | właściciel |
| Search Console | co tydzień przez pierwszy miesiąc, potem raz w miesiącu | indeksowanie, sitemap, błędy | brak indeksacji, błędy, ostrzeżenia bezpieczeństwa | diagnoza i poprawka | właściciel udostępnia; Claude analizuje |
| Bing Webmaster Tools | raz na kwartał | jak wyżej | jak wyżej | jak wyżej | jak wyżej |

**Reakcja na awarię (kolejność):** 1) ustalić, czy to strona, formularz czy poczta; 2) formularz nie działa – strona i telefon działają dalej, naprawa bez pośpiechu; 3) strona uszkodzona – `porownaj`, potem `wycofaj`; 4) podejrzenie włamania lub wycieku – zmiana haseł (właściciel), zachowanie logów, ocena obowiązku zgłoszenia (RODO, 72 godziny) z prawnikiem.
