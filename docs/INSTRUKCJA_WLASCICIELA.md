# Czynności właściciela do uruchomienia (stan: 2026-12-18)

Hasła zostają u Ciebie – nie wklejaj ich do czatu. Nazwy w menu mogą się nieznacznie różnić.

**Obowiązuje D-332:** DNS obu domen zostaje w AfterMarket. Serwerów nazw nie zmieniamy, DNSSEC nie włączamy. Strefa w DirectAdmin nie jest publiczna i zmiany w niej nic nie dają.

**Zrobione:** skrzynka `formularz`, przekierowanie `kontakt@` → Gmail, DKIM w Hostido, SMTP z nowym hasłem, baza i cron (sprawdzony po dobie), aplikacja formularza z limitem 8 wiadomości na dobę, DNSSEC wyłączony (rekord DS wygasł), szablon „KASIADENT – poczta Hostido” utworzony w AfterMarket (jeszcze niezastosowany).

## 1–2. DNS `kasiadent.pl` – wykonane 18.12

Szablon „KASIADENT – poczta Hostido” (SPF `v=spf1 include:spf.hostido.pl -all`) zastosowany, TTL 300 s. Kontrola 18.12 ok. 17:10: MX, SPF, DMARC, `mail` i strona informacyjna poprawne. Stare odpowiedzi rekordów A (TTL 6 h) żyją w pamięciach, także na serwerach AfterMarket po UDP, do ok. 23:00.

**DKIM:** klucz z DirectAdmin nie pasuje do podpisu serwera – patrz „DKIM – naprawa” w punkcie 3.

**Cofnięcie:** Przekieruj → Zastosuj szablon DNS → „Wyczyść wszystkie wpisy DNS”.

## 3. Próba poczty (po osobnej zgodzie; skrypt uruchamiasz Ty)

Pamięć podręczna rekordów A nie przeszkadza w tej próbie (wiadomość nie idzie przez publiczny MX). Próba liczy się do limitu 8 wiadomości na dobę.

1. DirectAdmin: zapisz licznik wiadomości wysłanych dzisiaj.
2. PowerShell:

```powershell
& 'C:\Program Files\Git\bin\bash.exe' C:\Kuguar\Strona\kasiadent\wydanie\prod\sesja-proba-poczty.sh pl
```

Wynik w terminalu: pięć wierszy `ok`, po `WYSLIJ` komunikat `HTTP 200 wiadomość przyjęta przez serwer SMTP` (to jeszcze nie doręczenie). `HTTP 503` lub `429` – nie powtarzaj, napisz.

3. Gmail (także spam) → „Pokaż oryginał”: **DKIM** (`s=x`, `d=kasiadent.pl`) i **DMARC** = PASS, **SPF** = PASS (adres z zakresu `185.110.48.x`). Przy DKIM = FAIL nie wysyłaj ponownie – przekaż nagłówki `Authentication-Results` i `DKIM-Signature` (bez treści i adresów prywatnych). Dodaj filtr „nigdy nie oznaczaj jako spam” dla `formularz@kasiadent.pl`.
4. DirectAdmin: licznik ponownie. +1 = przekierowanie nie zużywa limitu; +2 = zużywa (limit 8 to wtedy do 16 z 20 – zostaje).
5. Opcjonalnie: z innej skrzynki niż `drkasiadent@gmail.com` wyślij krótką wiadomość na `kontakt@kasiadent.pl` – sprawdza przyjmowanie poczty z internetu (MX).

**Wynik 18.12:** doręczona; SPF PASS, **DKIM FAIL**, DMARC PASS; licznik 0 → 2 (limit formularza 8 zostaje, D-333). Kolejnej próby nie uruchamiaj przed zakończeniem diagnostyki DKIM.

### DKIM – naprawa (wymaga Twojej zgody)

Ustalone 18.12 na podpisie wiadomości próbnej: serwer podpisuje kluczem, który publikują NS Hostido (`…MOQIDAQAB`), nie tym z DirectAdmin (`…cq1wIDAQAB`). Treść i nagłówki nienaruszone, temat bez `[SPAM]`.

AfterMarket → `kasiadent.pl` → Przekieruj → **Ustaw wpisy DNS** → tylko wpis TXT `x._domainkey`: podmień wartość na poniższą i zapisz. Tę samą wartość popraw w szablonie „KASIADENT – poczta Hostido” (bez ponownego stosowania), żeby nie wrócił stary klucz.

```
v=DKIM1; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAzOoa1gmE0gFtQkEjsbPQpQH1KxtAYxBY8yfoGJqM49YYa5/l7wgkZPq5/vZ1O3ymq8qBwPWWAf6ylvzgCdrf2lVydbLozFzgre28SUxXYrLq7SFMrY1Qd/W41folMpbvN4UtOgxq5mpmeXYjQJo7UhFDkLNbFjH6FeLhIJlCipPo35ZyMw8Zh26MY3QgGWCk8nwL72StILT8hWmIJD/F1g+dDakMz/3H1GaxKMAMXyI6WUofARJGFlD19qdSIH/CD29Gc9vfHWfEuRtXUI7H2iL8Y5lpbxEhEBeyFY0Gb1FZqqdiOHSQvHP7IhiyJ51Ks3MuDLX04+KHljCa6bQMOQIDAQAB
```

Po zapisie (TTL 300 s) sprawdzam `dkim-weryfikacja.py` na tym samym pliku `proba.eml` – bez nowej wysyłki. Cofnięcie: wpisać poprzednią wartość z DirectAdmin.

**Wiadomość do Hostido** (wysyłasz Ty; nie blokuje naprawy):

> Temat: niezgodne klucze DKIM dla kasiadent.pl (konto host126812)
>
> Dzień dobry, Exim na rheab.hostido.net.pl (185.110.48.173) podpisuje pocztę domeny kasiadent.pl (selektor x) kluczem, którego część publiczna jest w ns1–ns3.hostido.net.pl (końcówka MOQIDAQAB). DirectAdmin pokazuje dla tej domeny inny klucz (końcówka cq1wIDAQAB). Sprawdziłem to kryptograficznie na wiadomości z 18.12.2026. DNS domeny obsługuje AfterMarket i opublikuję tam klucz używany przez Exim. Proszę o wyrównanie tego, co pokazuje DirectAdmin, oraz o potwierdzenie, że klucz używany do podpisywania nie zostanie zmieniony bez mojej wiedzy. Proszę nie przesyłać klucza prywatnego. Dziękuję.

## 4. Druga domena – `drkasiadent.pl` (wykonane 18.12)

Szablon „DRKASIADENT – alias Hostido” zastosowany, TTL 300; kontrola publiczna zgodna (D-334). Kontrola: `python wydanie/prod/kontrola-rekordow.py --domena drkasiadent.pl`.

## 5. Certyfikaty SSL

Let's Encrypt wymaga, by nazwa wskazywała serwer, więc certyfikat wydajemy po przełączeniu rekordów A (punkt 6). Alias nie ma osobnego certyfikatu. Osobnej próby na `drkasiadent.pl` nie robimy: wydłuża drogę, a nieudane wydanie można powtórzyć.

1. DirectAdmin → `kasiadent.pl` → Certyfikaty SSL → Let's Encrypt (bezpłatny, automatyczny).
2. Zaznacz dokładnie: `kasiadent.pl`, `www.kasiadent.pl`, `drkasiadent.pl`, `www.drkasiadent.pl` (bez wildcard i bez nazw pocztowych). Zapisz / Pobierz certyfikat.
3. Błąd? Nie ponawiaj więcej niż raz (limit Let's Encrypt), prześlij komunikat.
4. Sprawdzam certyfikat z serwera (`tls-sprawdz`).

## 6. Publikacja (po osobnej zgodzie)

1. Zapiszę decyzję, wpiszę datę artykułów, zbuduję wydanie i podam polecenie `sesja-publikacja.sh KATALOG SUMA przed-dns`. Wpisujesz `PUBLIKUJ`.
2. Sprawdzam przekierowania jeszcze przed zmianą DNS: `kontrola-witryny.py --ip 185.110.48.173` (cztery nazwy, jeden skok 301 na `https://www.kasiadent.pl/`). Bez tego nie przełączamy.
3. Dopiero gdy serwery AfterMarket przestaną oddawać z pamięci stare rekordy A (pomiar 18.12: 22:52; sprawdzam przed przełączeniem) – inaczej certyfikat nie wyda się od razu. AfterMarket, obie domeny: rekordy A `@` i `www` na `185.110.48.173`. Wpis `*` usuń (inne nazwy nie powinny prowadzić na parking).
4. Od razu DirectAdmin → Let's Encrypt, wszystkie cztery nazwy. Do wydania certyfikatu przeglądarka może przez kilka minut ostrzegać.
5. Sprawdzam certyfikaty (z serwera), przekierowania, 404, cron i `kontrola-rekordow.py --faza po`. Ty: formularz na telefonie (PL i EN, fikcyjna treść), cennik i mapa.

**Powrót:** rekordy A z powrotem na `185.253.212.22`; poprzednią zawartość serwera przywraca `wdroz-prod.sh wycofaj`.

## Plik z hasłem po nieudanej próbie (nadal na serwerze 18.12)

DirectAdmin → Menedżer plików → katalog główny konta → `wydania` → zaznacz **tylko** `konfiguracja-wycofana-20261216-193337-760551.php` → Usuń (i opróżnij kosz, jeśli jest). Nie otwieraj pliku. Sprawdzę (`wdroz-prod.sh sekrety`, bez wyświetlania haseł), że hasło zostało tylko w działającej konfiguracji `domains/kasiadent.pl/config/konfiguracja.php`. Kopie zapasowe Hostido mogą trzymać ten plik jeszcze do 14 dni.
