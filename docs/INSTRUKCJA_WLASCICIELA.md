# Czynności właściciela do uruchomienia (stan: 2026-12-16)

Hasła zostają u Ciebie – nie wklejaj ich do czatu. Nazwy w menu DirectAdmin mogą się nieznacznie różnić.

**Zrobione:** skrzynka `formularz@kasiadent.pl`, przekierowanie `kontakt@` → `drkasiadent@gmail.com` bez skrzynki, DKIM, PHP 8.3, izolacja PHP (sprawdzona sondą – zostaje włączona). DNS i DNSSEC bez zmian.

## A. Teraz – nic nie zmienia się publicznie

**1. Nowe hasło skrzynki `formularz`** (poprzednie było ujawnione): DirectAdmin → Konta e-mail → `formularz@kasiadent.pl` → zmień hasło na nowe, silne, znane tylko Tobie. Starego nigdzie nie używaj.

**2. Konfiguracja SMTP, bazy i crona – jedno polecenie w PowerShell:**

```powershell
& 'C:\Program Files\Git\bin\bash.exe' C:\Kuguar\Strona\kasiadent\wydanie\prod\sesja-wiadomosci.sh
```

Dwa razy wpisujesz (albo wklejasz prawym przyciskiem) **nowe** hasło; znaków nie widać. Skrypt sprawdza logowanie bez wysyłania, zakłada bazę, włącza cron i po ok. 2 minutach pisze **GOTOWE**. Przy nieudanym logowaniu wycofuje konfigurację – uruchom ponownie. Autoryzacja jest po nim usuwana, także po błędzie. Formularz pozostaje niepubliczny do publikacji strony.

**3. Rekordy w DirectAdmin → Zarządzanie DNS** (strefy Hostido nie są jeszcze publiczne):

| Strefa | Rekord | Ma być |
|---|---|---|
| `kasiadent.pl` | TXT `_dmarc` | `v=DMARC1; p=reject; adkim=s; aspf=s` |
| `drkasiadent.pl` | TXT `_dmarc` | `v=DMARC1; p=reject; adkim=s; aspf=s` |
| `drkasiadent.pl` | TXT z SPF (`v=spf1 …`) | `v=spf1 -all` |
| `drkasiadent.pl` | MX | usuń `mail.kasiadent.pl`, dodaj MX o priorytecie `0` i wartości `.` (domena bez poczty) |

Jeśli panel nie przyjmie MX `.`, zostaw stary MX i napisz – wtedy sprawdzimy, czy poczta na `…@drkasiadent.pl` nie trafia do Gmaila. W `kasiadent.pl` pozostałe rekordy bez zmian (MX `mail.kasiadent.pl`, SPF `v=spf1 a mx include:spf.hostido.pl -all`, DKIM, A i `www` na serwer Hostido).

Napisz „gotowe” – sprawdzę wynik sesji i strefy.

## B. DNSSEC i serwery nazw – każde po Twojej osobnej zgodzie

Nie wiadomo, czy „Wyłącz DNSSEC” w AfterMarket tylko usuwa DS z rejestru `.pl`, czy od razu przestaje też podpisywać strefę (pomoc AfterMarket nie jest dostępna automatycznie, opisów brak). Dlatego o każdym kroku decyduje kontrola, a nie zegar:

1. Zrzut ekranu rekordów DNS obu domen w AfterMarket.
2. Wyłącz **DNSSEC** dla obu domen i napisz od razu – uruchomię `kontrola-dns.py`. Pokaże, czy DS zniknął z rejestru i czy AfterMarket nadal podpisuje strefę.
   - Jeśli podpisywanie zniknęło przed wygaśnięciem DS, część resolverów może przez pewien czas (do doby) nie odnajdywać domen. Dotyczy to tylko obecnej, starej strony i pustej poczty (`blackhole`), więc przed publikacją jest to bezpieczne. Nic wtedy nie zmieniamy – czekamy.
3. Serwery nazw zmieniasz dopiero, gdy kontrola napisze **„DS wygasł – można zmieniać serwery nazw”** (DS nieobecny na wszystkich serwerach `.pl` i w resolverach przez co najmniej 24 h). Nowe: **`ns1.hostido.net.pl`, `ns2.hostido.net.pl`, `ns3.hostido.net.pl`**; parkowanie wyłączone; starej strefy nie usuwaj.

## C. Certyfikaty i próba poczty – po przełączeniu serwerów nazw

1. Gdy kontrola potwierdzi, że cztery nazwy wskazują serwer Hostido: DirectAdmin → Certyfikaty SSL → Let's Encrypt dla `kasiadent.pl`, `www.kasiadent.pl`, `drkasiadent.pl`, `www.drkasiadent.pl`.
2. Zapisz licznik „e-maile wysłane dzisiaj”. W poczcie webowej skrzynki `formularz` wyślij na `kontakt@kasiadent.pl` wiadomość o fikcyjnej treści.
3. W Gmailu → „Pokaż oryginał”: **DKIM: PASS (kasiadent.pl)** i **DMARC: PASS**. Dodaj filtr „nigdy nie oznaczaj jako spam” dla `formularz@kasiadent.pl`.
4. Odczytaj licznik ponownie i podaj, o ile wzrósł (1 albo 2) – od tego zależy zatwierdzenie limitu formularza (propozycja 8 na dobę).

Niedostarczone wiadomości wracają do skrzynki `formularz` – warto ją raz na jakiś czas sprawdzić.

## D. Powrót, gdyby coś nie działało

W AfterMarket wpisz z powrotem serwery `ns1.aftermarket.pl` i `ns2.aftermarket.pl` (stare rekordy tam zostają). Powrót trwa do 48 h. DNSSEC włącz ponownie dopiero, gdy domeny odpowiadają. Po publikacji ten krok wyłącza też dostęp do strony – wtedy najpierw napisz.

## E. Publikacja

Osobna zgoda (D-296) po: akceptacji zdania o znieczuleniu, decyzji o limicie formularza (i ponownym wgraniu aplikacji), certyfikatach i próbie poczty. Polecenie `strona …` z gotowymi wartościami dostaniesz w chwili uruchomienia; wpisujesz słowo `PUBLIKUJ`.
