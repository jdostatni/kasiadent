# Czynności właściciela do uruchomienia (stan: 2026-12-14)

Nazwy w menu DirectAdmin mogą się nieznacznie różnić. Hasła zostają u Ciebie – nie wklejaj ich do czatu.

## A. Teraz – nic nie zmienia się publicznie

**Hostido → Panel Klienta → usługa host126812 → Zaloguj (DirectAdmin)**

1. `kasiadent.pl` → wybór wersji PHP → **8.3**.
2. E-mail → Konta e-mail (`kasiadent.pl`): nowa skrzynka **`formularz`**, hasło z menedżera haseł.
3. E-mail → Przekierowania: **`kontakt@kasiadent.pl` → `drkasiadent@gmail.com`**. Samo przekierowanie, bez zakładania skrzynki `kontakt`.
4. Zarządzanie DNS, strefa `kasiadent.pl`: w rekordzie TXT `_dmarc` ustaw `v=DMARC1; p=reject; adkim=s; aspf=s`. Pozostałych rekordów nie ruszaj.
5. Strefa `drkasiadent.pl` (domena bez poczty): TXT z SPF → `v=spf1 -all`; `_dmarc` → jak w punkcie 4. Jeśli panel nie pokazuje tej strefy, napisz, co widzisz.

**Terminal (PowerShell), po punkcie 2** – jedno polecenie (w katalogu projektu musi być aktywna gałąź `feat/konfiguracja-prod-d316` albo scalony jej PR):

```powershell
& 'C:\Program Files\Git\bin\bash.exe' C:\Kuguar\Strona\kasiadent\wydanie\prod\sesja-wiadomosci.sh
```

Dwa razy wpisujesz hasło skrzynki `formularz` (nie widać go). Skrypt sprawdza logowanie bez wysyłania, zakłada bazę, włącza cron i na końcu pisze **GOTOWE** (ok. 2 minuty). Przy błędnym haśle wycofuje konfigurację – uruchom ponownie. Po błędzie nic nie zostaje odblokowane.

## B. Migracja DNS – dopiero po Twojej osobnej zgodzie, blisko publikacji

**AfterMarket, obie domeny**

1. Zrzut ekranu rekordów DNS.
2. Wyłącz **DNSSEC** (ustawienia DNS domeny).
3. Czekamy: `kontrola-dns.py` (uruchamia Claude) musi napisać „DS wygasł” – co najmniej 24 h po zniknięciu rekordu z rejestru `.pl`.
4. Zmień serwery nazw na **`ns1.hostido.net.pl`, `ns2.hostido.net.pl`, `ns3.hostido.net.pl`**; wyłącz parkowanie, jeśli jest włączone. Starej strefy nie usuwaj.

**DirectAdmin** (po propagacji)

5. Certyfikaty SSL → Let's Encrypt dla czterech nazw: `kasiadent.pl`, `www.kasiadent.pl`, `drkasiadent.pl`, `www.drkasiadent.pl`.

**Próba poczty** (po certyfikatach, przed publikacją)

6. W poczcie webowej skrzynki `formularz` wyślij na `kontakt@kasiadent.pl` wiadomość o fikcyjnej treści.
7. W Gmailu → „Pokaż oryginał”: **DKIM: PASS (kasiadent.pl)** i **DMARC: PASS**. Dodaj filtr „nigdy nie oznaczaj jako spam” dla `formularz@kasiadent.pl`.

Niedostarczone wiadomości wracają do skrzynki `formularz` – warto ją raz na jakiś czas sprawdzić.

## C. Powrót, gdyby coś nie działało

W AfterMarket wpisz z powrotem serwery `ns1.aftermarket.pl` i `ns2.aftermarket.pl` (stare rekordy tam zostają). Powrót trwa do 48 h. DNSSEC włącz ponownie dopiero, gdy domeny odpowiadają. Po publikacji ten krok wyłącza też dostęp do strony – wtedy najpierw napisz.

## D. Publikacja

Osobna zgoda (D-296), po akceptacji treści. Polecenie `strona …` z gotowymi wartościami dostaniesz w chwili uruchomienia; wpisujesz słowo `PUBLIKUJ`.
