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

## 6. Publikacja (zatwierdzona, D-335)

### 6a. Wgranie na serwer – uruchamiasz Ty (PowerShell), 18.12

```powershell
& 'C:\Program Files\Git\bin\bash.exe' C:\Kuguar\Strona\kasiadent\wydanie\prod\sesja-publikacja.sh C:/Kuguar/Strona/kasiadent-witryna/kandydat-publikacja-2026-12-18-181032/wydanie c6439ca1effc902700068f2c9fbfb744ed38ad586c3260052b043f3e4d646cea przed-dns
```

Na pytanie wpisz `PUBLIKUJ`. Koniec powinien brzmieć `ZGODNE: pliki na serwerze = wydanie` i `OPUBLIKOWANO`. Skrypt sam robi kopię poprzedniej zawartości (`~/wydania/prod-poprzednie-…`). Przy `AWARIA` lub `STOP` nie ponawiaj – przekaż komunikat.

Po publikacji sprawdzam: `kontrola-witryny.py --ip 185.110.48.173`, `kontrola-po-publikacji.py --ip 185.110.48.173`, sumy, uprawnienia, cron i SMTP. **Inny dzień niż 18.12 = nowe wydanie i nowe polecenie.**

### 6b. Rekordy A – dopiero po moim potwierdzeniu

AfterMarket, **obie domeny**: Przekieruj → Ustaw wpisy DNS. Tylko sześć zmian:

| Domena | Wpis A | Nowa wartość |
|---|---|---|
| `kasiadent.pl` | `@` | `185.110.48.173` |
| `kasiadent.pl` | `www` | `185.110.48.173` |
| `kasiadent.pl` | `*` | `185.110.48.173` |
| `drkasiadent.pl` | `@` | `185.110.48.173` |
| `drkasiadent.pl` | `www` | `185.110.48.173` |
| `drkasiadent.pl` | `*` | `185.110.48.173` |

Nie zmieniaj `mail`, MX, TXT, `_dmarc`, `x._domainkey`, TTL, DNSSEC ani serwerów nazw. Nie stosuj ponownie szablonów (zawierają stare adresy).

Termin: najlepiej po wygaśnięciu pamięci serwerów AfterMarket (pomiar 18.12: 22:52; sprawdzam przed przełączeniem).

### 6c. Certyfikat – zaraz po zmianie

DirectAdmin → `kasiadent.pl` → Certyfikaty SSL → Let's Encrypt → dokładnie: `kasiadent.pl`, `www.kasiadent.pl`, `drkasiadent.pl`, `www.drkasiadent.pl` → Pobierz. Błąd – nie ponawiaj więcej niż raz, prześlij komunikat.

### 6d. Kontrola po przełączeniu

Ja: `kontrola-rekordow.py --faza po` (obie domeny), certyfikaty z serwera (`tls-sprawdz`), `kontrola-witryny.py`, `kontrola-po-publikacji.py`, strony w szerokości telefonu i komputera, cron. Ty na telefonie: strona PL i EN, cennik, mapa i dane kontaktowe, menu. Próba formularza z Gmailem (SPF, DKIM, DMARC = PASS) – po osobnej zgodzie.

### Wycofanie

- **Pierwsza publikacja:** rekordy A z powrotem na `185.253.212.22` (strona informacyjna AfterMarket). Strony zastępczej hostingu narzędzie nie przywraca – nie spełnia wymagań wydania; jej kopia zostaje w `~/wydania`.
- **Kolejne wydania:** `sesja-publikacja.sh wycofaj prod-poprzednie-…` (wymaga zatwierdzonej decyzji publikacji; nazwę kopii pokazuje dziennik publikacji).

## Plik z hasłem po nieudanej próbie – usunięty 18.12

Odczyt 18.12: hasło tylko w działającej konfiguracji `domains/kasiadent.pl/config/konfiguracja.php`. Kopie zapasowe Hostido mogą trzymać usunięty plik jeszcze do 14 dni.
