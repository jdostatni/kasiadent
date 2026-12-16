# Czynności właściciela do uruchomienia (stan: 2026-12-16, 21:00)

Hasła zostają u Ciebie – nie wklejaj ich do czatu. Nazwy w menu AfterMarket i DirectAdmin mogą się nieznacznie różnić.

**Zrobione:** skrzynka `formularz`, przekierowanie `kontakt@` → Gmail, DKIM w Hostido, PHP 8.3 z izolacją, SMTP z nowym hasłem, baza, cron, aplikacja formularza z limitem 8 wiadomości na dobę (D-329).

## Obowiązuje: DNS zostaje w AfterMarket (D-332)

- **DNS edytujemy wyłącznie w AfterMarket.** Strefa w DirectAdmin nie jest publiczna i zmiany w niej nic nie dają.
- Serwerów nazw nie zmieniamy.
- DNSSEC: wyłączony w obu domenach (rejestr, 16.12 ok. 20:31 i 20:37); nie włączaj go ponownie. Kopie rekordu DS mogą żyć w resolverach do ok. 17.12, 21:00. Nic to nie psuje, dopóki AfterMarket nadal podpisuje strefę; kontrola DNS ostrzeże, gdyby przestał wcześniej.

Po każdym etapie sprawdzam wynik (`kontrola-dns.py`).

## Etap 0. Obejrzyj obecne rekordy (nic nie zapisuj)

AfterMarket → **Domeny → Lista Twoich domen** → przy domenie **Przekieruj** → **Ustaw wpisy DNS**. Zrób zrzut listy dla obu domen.

Publicznie widać dziś w każdej domenie:

| Nazwa | Typ | Wartość |
|---|---|---|
| `@`, `www`, `mail` i każda inna (wpis `*`) | A | `185.253.212.22` |
| `@` | MX | `10 blackhole.aftermarket.pl` |
| `@` | TXT | `v=spf1 mx -all` |
| `_dmarc` | TXT | `v=DMARC1; p=reject; adkim=s; aspf=s` |

**Ważne:** domeny pokazują dziś stronę informacyjną AfterMarket. **Jeśli lista wpisów jest pusta**, pierwszy własny wpis może wyłączyć te domyślne rekordy (domena przestałaby wskazywać cokolwiek) – nie zapisuj nic i prześlij zrzut.

## Etap 1. AfterMarket – poczta (strona się nie zmienia)

Rekordów A dla `@`, `www` i `*` na tym etapie nie zmieniaj ani nie usuwaj.

`kasiadent.pl`:

| Typ | Nazwa (host) | Wartość | Uwaga |
|---|---|---|---|
| TXT | `x._domainkey` | wartość z ramki niżej | nowy |
| A | `mail` | `185.110.48.173` | nowy wpis (obecnie obejmuje go `*`) |
| MX | `@` (pusta) | priorytet `10`, `mail.kasiadent.pl` | zastępuje `blackhole.aftermarket.pl` |
| TXT | `@` (pusta) | `v=spf1 a mx include:spf.hostido.pl -all` | zastępuje `v=spf1 mx -all` |

`drkasiadent.pl` (domena bez poczty):

| Typ | Nazwa (host) | Wartość | Uwaga |
|---|---|---|---|
| TXT | `@` | `v=spf1 -all` | zastępuje `v=spf1 mx -all` |
| MX | `@` | priorytet `0`, wartość `.` | jeśli panel nie przyjmie – zostaw obecny |

DMARC (`p=reject`) w obu domenach jest już poprawny – nie zmieniaj.

DKIM (klucz publiczny, jedna linia; panel może sam podzielić długą wartość):

```
v=DKIM1; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAzOoa1gmE0gFtQkEjsbPQpQH1KxtAYxBY8yfoGJqM49YYa5/l7wgkZPq5/vZ1O3ymq8qBwPWWAf6ylvzgCdrf2lVydbLozFzgre28SUxXYrLq7SFMrY1Qd/W41folMpbvN4UtOgxq5mpmeXYjQJo7UhFDkLNbFjH6FeLhIJlCipPo35ZyMw8Zh26MY3QgGWCk8nwL72StILT8hWmIJD/F1g+dDakMz/3H1GaxKMAMXyI6WUofARJGFlD19qdSIH/CD29Gc9vfHWfEuRtXUI7H2iL8Y5lpbxEhEBeyFY0Gb1FZqqdiOHSQvHP7IhiyJ51Ks3MuDLX04+KHljCa6bQMOQIDAQAB
```

## Etap 2. Próba poczty (po osobnej zgodzie; uruchomienie skryptu przez Ciebie)

1. DirectAdmin: zapisz licznik wiadomości wysłanych dzisiaj.
2. PowerShell:

```powershell
& 'C:\Program Files\Git\bin\bash.exe' C:\Kuguar\Strona\kasiadent\wydanie\prod\sesja-proba-poczty.sh pl
```

Skrypt sprawdza zabezpieczenia formularza (bez wysyłania), pyta o `WYSLIJ` i wysyła **jedną** fikcyjną wiadomość tą samą drogą co formularz.

Odczyt wyniku: pięć wierszy `ok` (zabezpieczenia), potem `HTTP 200 wiadomość przyjęta przez serwer SMTP`. To jeszcze nie jest doręczenie. `HTTP 503` = błąd wysyłki, `HTTP 429` = limit; w obu przypadkach nie powtarzaj, tylko napisz.

3. Gmail: wiadomość „Formularz kontaktowy – dr KASIA DENT” (sprawdź też spam) → „Pokaż oryginał”: **SPF**, **DKIM** (`kasiadent.pl`) i **DMARC** = PASS. Dodaj filtr „nigdy nie oznaczaj jako spam” dla `formularz@kasiadent.pl`.
4. DirectAdmin: licznik ponownie. Wzrost o 1 = przekierowanie nie zużywa limitu; o 2 = zużywa. Przy 2 limit 8 to do 16 z 20 wiadomości – zostaje; przy 1 można go później rozważyć wyżej. Decydujące jest **DMARC: PASS**; SPF może wskazywać inną domenę niż `kasiadent.pl`.

## Certyfikaty SSL – co sprawdzić przed publikacją

Let's Encrypt wyda certyfikat dopiero, gdy nazwa wskazuje serwer, więc pełne potwierdzenie jest możliwe dopiero po zmianie rekordów A. Sprawdzone wcześniej (16.12): serwer odpowiada na wszystkie cztery nazwy, ścieżka `/.well-known/acme-challenge/` jest dostępna, brak rekordów CAA i AAAA, DS znika z rejestru. Dzisiaj serwer ma tylko ogólny certyfikat Hostido.

**Twoje sprawdzenie (nic nie zapisuj):** DirectAdmin → `kasiadent.pl` → Certyfikaty SSL → Let's Encrypt. Czy na liście nazw do zaznaczenia są wszystkie cztery: `kasiadent.pl`, `www.kasiadent.pl`, `drkasiadent.pl`, `www.drkasiadent.pl`? Zrób zrzut.

**Opcjonalna próba (osobna zgoda, bo zmienia rekord A):** przed publikacją przełączyć tylko `drkasiadent.pl` i `www.drkasiadent.pl` i wydać certyfikat dla tych dwóch nazw. Potwierdza, że DirectAdmin wystawia certyfikaty przy DNS w AfterMarket, bez dotykania domeny głównej. Skutek: `drkasiadent.pl` zamiast strony informacyjnej AfterMarket pokazuje domyślną stronę Hostido do czasu publikacji.

## Etap 3. Publikacja na serwer (po Twojej zgodzie; jeszcze niewidoczna pod domeną)

Po zgodzie zapiszę decyzję, wpiszę datę artykułów, zbuduję wydanie i podam gotowe polecenie w tej postaci (z katalogiem i sumą):

```
sesja-publikacja.sh KATALOG SUMA przed-dns
```

Wpisujesz `PUBLIKUJ`. Skrypt sam sprawdza stan serwera, publikuje, porównuje pliki i usuwa autoryzację.

**Potem sprawdzam przekierowania jeszcze przed zmianą DNS** (`kontrola-witryny.py --ip 185.110.48.173`): cztery nazwy, HTTP i HTTPS, jeden skok 301 na `https://www.kasiadent.pl/` z zachowaniem adresu strony. Rekordów A nie przełączamy, dopóki kontrola nie przejdzie.

## Etap 4. Przełączenie adresu i certyfikat (od razu jedno po drugim)

1. AfterMarket, obie domeny: rekordy A dla `@` i `www` = `185.110.48.173` (zamiast `185.253.212.22`). Jeśli dziś obejmuje je tylko wpis `*`, dodaj osobne wpisy `@` i `www`.
2. Od razu DirectAdmin → Certyfikaty SSL → Let's Encrypt: wszystkie cztery nazwy.

Przez kilka minut (do wydania certyfikatu) przeglądarka może ostrzegać o certyfikacie. Osoby ze starym adresem w pamięci jeszcze do 6 godzin zobaczą to co dziś.

## Etap 5. Po publikacji

Sprawdzam certyfikaty (z serwera), przekierowania, 404 i cron. Ty: formularz na telefonie w wersji PL i EN (fikcyjna treść), cennik i mapa.

## Alias `drkasiadent.pl`

Zostaje w Hostido bez zmian (alias, poczta „Lokalne”). Dziś pokazuje tę samą stronę co `kasiadent.pl`, bez przekierowania; po publikacji `.htaccess` przekierowuje go kodem 301 na `https://www.kasiadent.pl/`. Rekordy `v=spf1 -all` i MX `0 .` w AfterMarket nie kolidują z aliasem: dotyczą tylko poczty z internetu, której ta domena nie ma.

## Plik z hasłem po nieudanej próbie

DirectAdmin → Menedżer plików → katalog główny konta → `wydania` → zaznacz **tylko** `konfiguracja-wycofana-20261216-193337-760551.php` → Usuń (i opróżnij kosz, jeśli jest). Nie otwieraj pliku. Sprawdzę (`wdroz-prod.sh sekrety`, bez wyświetlania haseł), że hasło zostało tylko w działającej konfiguracji. Kopie zapasowe Hostido mogą trzymać ten plik jeszcze do 14 dni.

## Powrót, gdyby coś nie działało

W AfterMarket przywróć rekordy A na `185.253.212.22` (pełny skutek do 6 godzin). Poprzednią zawartość serwera przywraca `wdroz-prod.sh wycofaj` – polecenie podam w razie potrzeby.
