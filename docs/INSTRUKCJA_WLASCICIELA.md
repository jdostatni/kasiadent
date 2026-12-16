# Czynności właściciela do uruchomienia (stan: 2026-12-16, wieczór)

Hasła zostają u Ciebie – nie wklejaj ich do czatu. Nazwy w menu AfterMarket i DirectAdmin mogą się nieznacznie różnić.

**Zrobione:** skrzynka `formularz`, przekierowanie `kontakt@` → Gmail, DKIM w Hostido, PHP 8.3 z izolacją, SMTP z nowym hasłem, baza, cron, aplikacja formularza z limitem 8 wiadomości na dobę (D-329).

## Droga zalecana: tylko rekordy w AfterMarket (bez zmiany serwerów nazw)

Serwery nazw i DNSSEC **zostają bez zmian**, więc nie ma czekania na wygaśnięcie rekordu DS i nie pokaże się domyślna strona Hostido. Zmiana serwerów nazw może nastąpić kiedyś później albo wcale. Po każdym etapie sprawdzam wynik (`kontrola-dns.py`).

### Etap 1. AfterMarket – poczta (strona się nie zmienia)

Zrób najpierw zrzut ekranu obecnych rekordów obu domen. Jeśli panel nie pozwala ich edytować (np. parkowanie domeny), napisz – przejdziemy na drogę zapasową.

`kasiadent.pl`:

| Typ | Nazwa (host) | Wartość | Uwaga |
|---|---|---|---|
| TXT | `x._domainkey` | wartość z ramki niżej | nowy |
| A | `mail` | `185.110.48.173` | nowy albo zastępuje |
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

### Etap 2. Próba poczty (Twoja zgoda = uruchomienie skryptu)

1. DirectAdmin: zapisz licznik wiadomości wysłanych dzisiaj.
2. PowerShell:

```powershell
& 'C:\Program Files\Git\bin\bash.exe' C:\Kuguar\Strona\kasiadent\wydanie\prod\sesja-proba-poczty.sh pl
```

Skrypt sprawdza zabezpieczenia formularza (bez wysyłania), pyta o `WYSLIJ` i wysyła **jedną** fikcyjną wiadomość tą samą drogą co formularz.

3. Gmail: wiadomość „Formularz kontaktowy – dr KASIA DENT” (sprawdź też spam) → „Pokaż oryginał”: **SPF**, **DKIM** (`kasiadent.pl`) i **DMARC** = PASS. Dodaj filtr „nigdy nie oznaczaj jako spam” dla `formularz@kasiadent.pl`.
4. DirectAdmin: licznik ponownie. Wzrost o 1 = przekierowanie nie zużywa limitu; o 2 = zużywa.

### Etap 3. Publikacja na serwer (po Twojej zgodzie; jeszcze niewidoczna pod domeną)

Po zgodzie zapiszę decyzję, wpiszę datę artykułów, zbuduję wydanie i podam gotowe polecenie w tej postaci (z katalogiem i sumą):

```
sesja-publikacja.sh KATALOG SUMA przed-dns
```

Wpisujesz `PUBLIKUJ`. Skrypt sam sprawdza stan serwera, publikuje, porównuje pliki i usuwa autoryzację.

### Etap 4. Przełączenie adresu i certyfikat (od razu jedno po drugim)

1. AfterMarket, rekordy A dla `@` i `www` w obu domenach: `185.110.48.173` (zamiast `185.253.212.22`).
2. Od razu DirectAdmin → Certyfikaty SSL → Let's Encrypt: `kasiadent.pl`, `www.kasiadent.pl`, `drkasiadent.pl`, `www.drkasiadent.pl`.

Przez kilka minut (do wydania certyfikatu) przeglądarka może ostrzegać o certyfikacie. Osoby ze starym adresem w pamięci jeszcze do 6 godzin zobaczą to co dziś (błąd 403).

### Etap 5. Po publikacji

Sprawdzam HTTPS, przekierowania, 404 i cron. Ty: formularz na telefonie w wersji PL i EN (fikcyjna treść), cennik i mapa.

## Plik z hasłem po nieudanej próbie

DirectAdmin → Menedżer plików → katalog główny konta → `wydania` → zaznacz **tylko** `konfiguracja-wycofana-20261216-193337-760551.php` → Usuń (i opróżnij kosz, jeśli jest). Nie otwieraj pliku. Sprawdzę, że go nie ma.

## Powrót, gdyby coś nie działało

W AfterMarket przywróć rekordy A na `185.253.212.22` (pełny skutek do 6 godzin). Poprzednią zawartość serwera przywraca `wdroz-prod.sh wycofaj` – polecenie podam w razie potrzeby.

## Droga zapasowa: przeniesienie DNS do Hostido

Tylko jeśli AfterMarket nie pozwoli edytować rekordów. Wyłączenie DNSSEC (osobna zgoda) → czekanie, aż `kontrola-dns.py` napisze „DS wygasł” (co najmniej 24 h od zniknięcia DS z rejestru `.pl`) → serwery `ns1`, `ns2`, `ns3.hostido.net.pl` (osobna zgoda). Przedtem w DirectAdmin dla `drkasiadent.pl`: TXT `v=spf1 -all` i MX `0 .`; DMARC `p=reject` w obu strefach.
