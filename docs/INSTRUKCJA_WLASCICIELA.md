# Czynności właściciela do uruchomienia (stan: 2026-12-18)

Hasła zostają u Ciebie – nie wklejaj ich do czatu. Nazwy w menu mogą się nieznacznie różnić.

**Obowiązuje D-332:** DNS obu domen zostaje w AfterMarket. Serwerów nazw nie zmieniamy, DNSSEC nie włączamy. Strefa w DirectAdmin nie jest publiczna i zmiany w niej nic nie dają.

**Zrobione:** skrzynka `formularz`, przekierowanie `kontakt@` → Gmail, DKIM w Hostido, SMTP z nowym hasłem, baza i cron (sprawdzony po dobie), aplikacja formularza z limitem 8 wiadomości na dobę, DNSSEC wyłączony (rekord DS wygasł), szablon „KASIADENT – poczta Hostido” utworzony w AfterMarket (jeszcze niezastosowany).

## 1. Poprawka szablonu przed zastosowaniem (SPF)

AfterMarket → Domeny → **Szablony wpisów DNS** → przy szablonie „KASIADENT – poczta Hostido” **Zarządzaj wpisami** → usuń wpis TXT `@` i dodaj nowy:

```
v=spf1 include:spf.hostido.pl -all
```

Dlaczego bez `a` i `mx`: `a` autoryzowałoby dziś adres parkingu AfterMarket (`185.253.212.22`) do wysyłania poczty z domeny. `mx` i `a` nic nie dodają, bo serwer `185.110.48.173` mieści się w zakresie z `spf.hostido.pl` (`185.110.48.0/24`), a tylko przez niego wychodzi poczta domeny.

Pozostałe siedem wpisów bez zmian. Klucz DKIM (porównaj, jeśli panel pokazuje całą wartość; po zastosowaniu i tak sprawdzam ją w całości):

```
v=DKIM1; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAzOoa1gmE0gFtQkEjsbPQpQH1KxtAYxBY8yfoGJqM49YYa5/l7wgkZPq5/vZ1O3ymq8qBwPWWAf6ylvzgCdrf2lVydbLozFzgre28SUxXYrLq7SFMrY1Qd/W41folMpbvN4UtOgxq5mpmeXYjQJo7UhFDkLNbFjH6FeLhIJlCipPo35ZyMw8Zh26MY3QgGWCk8nwL72StILT8hWmIJD/F1g+dDakMz/3H1GaxKMAMXyI6WUofARJGFlD19qdSIH/CD29Gc9vfHWfEuRtXUI7H2iL8Y5lpbxEhEBeyFY0Gb1FZqqdiOHSQvHP7IhiyJ51Ks3MuDLX04+KHljCa6bQMOQIDAQAB
```

## 2. Zastosowanie szablonu w `kasiadent.pl`

1. Domeny → Lista Twoich domen → `kasiadent.pl` → **Przekieruj** → **Zastosuj szablon DNS** → „KASIADENT – poczta Hostido” → Zastosuj szablon DNS. Tylko dla tej jednej domeny (nie zaznaczaj obu).
2. **Przekieruj → Ustaw czas TTL wpisów DNS**: wybierz najniższą dostępną wartość, nie niższą niż 300 s. Dzięki temu w dniu publikacji i przy ewentualnym cofaniu zmiany rozejdą się szybko. TTL dotyczy wszystkich wpisów domeny.
3. Napisz „gotowe”. Sprawdzam: `python wydanie/prod/kontrola-rekordow.py` (oba serwery AfterMarket, trzy resolvery, cały klucz DKIM, strona informacyjna).

**Cofnięcie:** Przekieruj → Zastosuj szablon DNS → pierwsza pozycja **„Wyczyść wszystkie wpisy DNS”**. Domena wraca do stanu bez własnych wpisów.

**Strona informacyjna:** adresy `@`, `www` i `*` zostają te same. AfterMarket nie opisuje, czy przy własnych wpisach nadal pokazuje swoją stronę informacyjną – sprawdzę to po zapisie (dziś: kod 200, „Aftermarket.pl :: domena kasiadent.pl”).

## 3. Próba poczty (po osobnej zgodzie; skrypt uruchamiasz Ty)

Dopiero gdy kontrola rekordów jest zgodna (świeży rekord `mail` może być do 6 godzin w pamięciach podręcznych).

1. DirectAdmin: zapisz licznik wiadomości wysłanych dzisiaj.
2. PowerShell:

```powershell
& 'C:\Program Files\Git\bin\bash.exe' C:\Kuguar\Strona\kasiadent\wydanie\prod\sesja-proba-poczty.sh pl
```

Wynik w terminalu: pięć wierszy `ok`, po `WYSLIJ` komunikat `HTTP 200 wiadomość przyjęta przez serwer SMTP` (to jeszcze nie doręczenie). `HTTP 503` lub `429` – nie powtarzaj, napisz.

3. Gmail (także spam) → „Pokaż oryginał”: **DKIM** i **DMARC** = PASS, **SPF** = PASS (adres z zakresu `185.110.48.x`). Dodaj filtr „nigdy nie oznaczaj jako spam” dla `formularz@kasiadent.pl`.
4. DirectAdmin: licznik ponownie. +1 = przekierowanie nie zużywa limitu; +2 = zużywa (limit 8 to wtedy do 16 z 20 – zostaje).
5. Opcjonalnie: z innej skrzynki niż `drkasiadent@gmail.com` wyślij krótką wiadomość na `kontakt@kasiadent.pl` – sprawdza przyjmowanie poczty z internetu (MX).

## 4. Druga domena – `drkasiadent.pl` (osobna zgoda na zastosowanie)

Utworzenie szablonu nic nie zmienia publicznie. Domeny → Szablony wpisów DNS → **Dodaj nowy szablon** „DRKASIADENT – bez poczty”, sześć wpisów:

| Nazwa | Typ | Wartość |
|---|---|---|
| `*` | A | `185.253.212.22` |
| `@` | A | `185.253.212.22` |
| `www` | A | `185.253.212.22` |
| `@` | MX | priorytet `0`, wartość `.` |
| `@` | TXT | `v=spf1 -all` |
| `_dmarc` | TXT | `v=DMARC1; p=reject; adkim=s; aspf=s` |

Jeśli panel nie przyjmie MX `.`, wpisz `10 blackhole.aftermarket.pl.` (dotychczasowy: poczta jest odrzucana po stronie AfterMarket). Nie zostawiaj domeny bez MX – po przełączeniu adresu poczta trafiałaby na Hostido. Ustawienie „Poczta: Lokalne” przy aliasie nie koliduje z tymi rekordami.

Po zastosowaniu: `python wydanie/prod/kontrola-rekordow.py --domena drkasiadent.pl`.

## 5. Certyfikaty SSL

- Certyfikat Let's Encrypt wymaga, by nazwa wskazywała serwer. Przy DNS w AfterMarket DirectAdmin nie potwierdzi domeny rekordem DNS, więc przed zmianą rekordów A certyfikatu nie wydamy.
- Alias nie ma osobnego certyfikatu: nazwy `drkasiadent.pl` są dopisywane do certyfikatu `kasiadent.pl`.
- DirectAdmin może mieć włączone automatyczne wydawanie (raz na dobę); po przełączeniu i tak uruchamiasz je ręcznie.
- **Teraz (nic nie zapisuj):** DirectAdmin → `kasiadent.pl` → Certyfikaty SSL → Let's Encrypt. Zrób zrzut listy nazw: czy są wszystkie cztery?
- **Opcjonalna próba (osobna zgoda):** przełączyć tylko `drkasiadent.pl` i `www.drkasiadent.pl` na `185.110.48.173` i wydać certyfikat dla tych dwóch nazw. Nie wiadomo, czy DirectAdmin pozwoli pominąć domenę główną – próba to rozstrzygnie. Do publikacji ta domena pokazywałaby domyślną stronę Hostido.

## 6. Publikacja (po osobnej zgodzie)

1. Zapiszę decyzję, wpiszę datę artykułów, zbuduję wydanie i podam polecenie `sesja-publikacja.sh KATALOG SUMA przed-dns`. Wpisujesz `PUBLIKUJ`.
2. Sprawdzam przekierowania jeszcze przed zmianą DNS: `kontrola-witryny.py --ip 185.110.48.173` (cztery nazwy, jeden skok 301 na `https://www.kasiadent.pl/`). Bez tego nie przełączamy.
3. AfterMarket, obie domeny: rekordy A `@` i `www` na `185.110.48.173`. Wpis `*` usuń (inne nazwy nie powinny prowadzić na parking).
4. Od razu DirectAdmin → Let's Encrypt, wszystkie cztery nazwy. Do wydania certyfikatu przeglądarka może przez kilka minut ostrzegać.
5. Sprawdzam certyfikaty (z serwera), przekierowania, 404, cron i `kontrola-rekordow.py --faza po`. Ty: formularz na telefonie (PL i EN, fikcyjna treść), cennik i mapa.

**Powrót:** rekordy A z powrotem na `185.253.212.22`; poprzednią zawartość serwera przywraca `wdroz-prod.sh wycofaj`.

## Plik z hasłem po nieudanej próbie (nadal na serwerze 18.12)

DirectAdmin → Menedżer plików → katalog główny konta → `wydania` → zaznacz **tylko** `konfiguracja-wycofana-20261216-193337-760551.php` → Usuń (i opróżnij kosz, jeśli jest). Nie otwieraj pliku. Sprawdzę (`wdroz-prod.sh sekrety`, bez wyświetlania haseł), że hasło zostało tylko w działającej konfiguracji `domains/kasiadent.pl/config/konfiguracja.php`. Kopie zapasowe Hostido mogą trzymać ten plik jeszcze do 14 dni.
