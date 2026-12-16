# Czynności właściciela do uruchomienia (stan: 2026-12-16)

Hasła zostają u Ciebie – nie wklejaj ich do czatu. Nazwy w menu DirectAdmin mogą się nieznacznie różnić.

**Zrobione:** skrzynka `formularz@kasiadent.pl` (100 MB), przekierowanie `kontakt@` → `drkasiadent@gmail.com` bez skrzynki, DKIM włączony, PHP 8.3 i izolacja PHP dla obu domen. DNS i DNSSEC bez zmian.

## A. Teraz – nic nie zmienia się publicznie

**1. Konfiguracja SMTP, bazy i crona – jedno polecenie w PowerShell:**

```powershell
& 'C:\Program Files\Git\bin\bash.exe' C:\Kuguar\Strona\kasiadent\wydanie\prod\sesja-wiadomosci.sh
```

Dwa razy wpisujesz (albo wklejasz prawym przyciskiem) hasło skrzynki `formularz`; znaków nie widać. Skrypt sprawdza logowanie bez wysyłania, zakłada bazę, włącza cron i po ok. 2 minutach pisze **GOTOWE**. Przy nieudanym logowaniu wycofuje konfigurację – uruchom ponownie. Autoryzacja jest po nim usuwana, także po błędzie.

**2. Dwa rodzaje rekordów w DirectAdmin → Zarządzanie DNS** (strefy Hostido nie są jeszcze publiczne):

| Strefa | Rekord | Ma być |
|---|---|---|
| `kasiadent.pl` | TXT `_dmarc` | `v=DMARC1; p=reject; adkim=s; aspf=s` |
| `drkasiadent.pl` | TXT `_dmarc` | `v=DMARC1; p=reject; adkim=s; aspf=s` |
| `drkasiadent.pl` | TXT z SPF (`v=spf1 …`) | `v=spf1 -all` |

Pozostałych rekordów nie ruszaj (w `kasiadent.pl` zostają: MX `mail.kasiadent.pl`, SPF `v=spf1 a mx include:spf.hostido.pl -all`, DKIM). Jeśli panel nie pokazuje strefy `drkasiadent.pl`, napisz, co widzisz.

## B. Migracja DNS – dopiero po Twojej osobnej zgodzie, blisko publikacji

**AfterMarket, obie domeny**

1. Zrzut ekranu rekordów DNS.
2. Wyłącz **DNSSEC** (ustawienia DNS domeny).
3. Czekamy: `kontrola-dns.py` (uruchamia Claude, pierwszy raz od razu po wyłączeniu) musi napisać „DS wygasł” – co najmniej 24 h po zniknięciu rekordu z rejestru `.pl`.
4. Zmień serwery nazw na **`ns1.hostido.net.pl`, `ns2.hostido.net.pl`, `ns3.hostido.net.pl`**; wyłącz parkowanie, jeśli jest włączone. Starej strefy nie usuwaj.

**DirectAdmin** (po propagacji)

5. Certyfikaty SSL → Let's Encrypt dla czterech nazw: `kasiadent.pl`, `www.kasiadent.pl`, `drkasiadent.pl`, `www.drkasiadent.pl`.

**Próba poczty** (po certyfikatach, przed publikacją)

6. Zapisz licznik „e-maile wysłane dzisiaj” w DirectAdmin.
7. W poczcie webowej skrzynki `formularz` wyślij na `kontakt@kasiadent.pl` wiadomość o fikcyjnej treści.
8. W Gmailu → „Pokaż oryginał”: **DKIM: PASS (kasiadent.pl)** i **DMARC: PASS**. Dodaj filtr „nigdy nie oznaczaj jako spam” dla `formularz@kasiadent.pl`.
9. Odczytaj licznik ponownie i podaj, o ile wzrósł (1 albo 2) – od tego zależy bezpieczny limit formularza.

Niedostarczone wiadomości wracają do skrzynki `formularz` – warto ją raz na jakiś czas sprawdzić.

## C. Powrót, gdyby coś nie działało

W AfterMarket wpisz z powrotem serwery `ns1.aftermarket.pl` i `ns2.aftermarket.pl` (stare rekordy tam zostają). Powrót trwa do 48 h. DNSSEC włącz ponownie dopiero, gdy domeny odpowiadają. Po publikacji ten krok wyłącza też dostęp do strony – wtedy najpierw napisz.

## D. Publikacja

Osobna zgoda (D-296), po akceptacji treści. Polecenie `strona …` z gotowymi wartościami dostaniesz w chwili uruchomienia; wpisujesz słowo `PUBLIKUJ`.

## Izolacja PHP – na razie bez zmian

Nie wyłączaj jej teraz. Czy formularz z nią działa, pokaże jednorazowa sonda (osobna zgoda). Gdyby blokowała zaplecze, najbezpieczniej wyłączyć ją **tylko dla `kasiadent.pl`** – zaplecze zostaje poza `public_html`.
