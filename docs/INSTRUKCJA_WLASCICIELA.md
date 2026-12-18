# Czynności właściciela do uruchomienia (stan: 2026-12-18)

Hasła zostają u Ciebie – nie wklejaj ich do czatu. Nazwy w menu mogą się nieznacznie różnić.

**Obowiązuje D-332:** DNS obu domen zostaje w AfterMarket. Serwerów nazw nie zmieniamy, DNSSEC nie włączamy. Strefa w DirectAdmin nie jest publiczna i zmiany w niej nic nie dają.

**Zrobione:** skrzynka `formularz`, przekierowanie `kontakt@` → Gmail, DKIM w Hostido, SMTP z nowym hasłem, baza i cron (sprawdzony po dobie), aplikacja formularza z limitem 8 wiadomości na dobę, DNSSEC wyłączony (rekord DS wygasł), szablon „KASIADENT – poczta Hostido” utworzony w AfterMarket (jeszcze niezastosowany).

## 1–2. DNS `kasiadent.pl` – wykonane 18.12

Szablon „KASIADENT – poczta Hostido” (SPF `v=spf1 include:spf.hostido.pl -all`) zastosowany, TTL 300 s. Kontrola 18.12 ok. 17:10: MX, SPF, DMARC, `mail` i strona informacyjna poprawne. Stare odpowiedzi rekordów A (TTL 6 h) żyją w pamięciach, także na serwerach AfterMarket po UDP, do ok. 23:00.

**DKIM – sprawdzone:** AfterMarket ma pełną wartość identyczną z DirectAdmin (18.12) – zostaje. Serwery `ns*.hostido.net.pl` publikują inny, nieaktualny klucz; nie są publicznym DNS domeny, więc nic w nich ani w podpisywaniu nie zmieniamy. Gdyby kiedyś przenosić DNS do Hostido, najpierw trzeba to uzgodnić z Hostido. Czy serwer podpisuje tym kluczem, pokaże próba poczty.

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

### Diagnostyka DKIM (stan 18.12)

Ustalone: rekord publiczny = DirectAdmin (także widziany z serwera); SPF i DMARC PASS; treść najpewniej nienaruszona (`bh` zgodny z ARC); konto na serwerze nie widzi plików kluczy ani konfiguracji Exima; serwery NS Hostido publikują inny klucz (ten sam dla obu domen). Filtr antyspamowy konta może dopisywać `[SPAM]` do tematu.

Następny krok (bez nowej wysyłki): Gmail → wiadomość próbna → „Pokaż oryginał” → **Pobierz oryginał** → zapisz jako `C:\Kuguar\Strona\kasiadent-raport-dkim\proba.eml` (poza repozytorium). Potem `python wydanie/prod/dkim-weryfikacja.py` z tym plikiem.

| Wynik | Naprawa |
|---|---|
| Podpisano kluczem z NS Hostido | W AfterMarket wpis `x._domainkey` na ten klucz (za zgodą) i zgłoszenie do Hostido. |
| Podpisano kluczem z DirectAdmin, temat z `[SPAM]` | Ustawienia filtra antyspamowego: bez zmiany tematu; sprawdzić, dlaczego formularz dostał punkty. |
| Podpisano kluczem z DirectAdmin, inne nagłówki zmienione | Zgłoszenie do Hostido z wynikiem narzędzia. |
| Żaden klucz nie pasuje | Zgłoszenie do Hostido (poniżej). |

**Wiadomość do Hostido** (wysyłasz Ty, jeśli będzie potrzebna):

> Temat: DKIM FAIL dla kasiadent.pl (konto host126812)
>
> Dzień dobry, wiadomości z domeny kasiadent.pl (selektor x), wysyłane 18.12.2026 przez rheab.hostido.net.pl (185.110.48.173), otrzymują w Gmailu DKIM = FAIL przy SPF i DMARC = PASS. DNS domeny obsługuje AfterMarket; rekord x._domainkey jest tam identyczny z pokazywanym w DirectAdmin (końcówka cq1wIDAQAB). Serwery ns1–ns3.hostido.net.pl publikują natomiast inny klucz (końcówka MOQIDAQAB). Proszę o sprawdzenie, którym kluczem prywatnym Exim podpisuje pocztę tej domeny, i o zapewnienie zgodności z kluczem publicznym widocznym w DirectAdmin – bez generowania nowego klucza bez uzgodnienia ze mną. Proszę nie przesyłać klucza prywatnego. Dziękuję.

## 4. Druga domena – `drkasiadent.pl` (osobna zgoda na zastosowanie)

Utworzenie szablonu nic nie zmienia publicznie. Domeny → Szablony wpisów DNS → **Dodaj nowy szablon** „DRKASIADENT – alias Hostido”, sześć wpisów:

| Nazwa | Typ | Wartość |
|---|---|---|
| `*` | A | `185.253.212.22` |
| `@` | A | `185.253.212.22` |
| `www` | A | `185.253.212.22` |
| `@` | MX | priorytet `0`, wartość `.` |
| `@` | TXT | `v=spf1 -all` |
| `_dmarc` | TXT | `v=DMARC1; p=reject; adkim=s; aspf=s` |

Jeśli panel nie przyjmie MX `.`, wpisz `10 blackhole.aftermarket.pl.` (dotychczasowy: poczta jest odrzucana po stronie AfterMarket). Nie zostawiaj domeny bez MX – po przełączeniu adresu poczta trafiałaby na Hostido. Ustawienie „Poczta: Lokalne” przy aliasie nie koliduje z tymi rekordami.

Po zastosowaniu ustaw TTL 300 s (Przekieruj → Ustaw czas TTL wpisów DNS). Kontrola: `python wydanie/prod/kontrola-rekordow.py --domena drkasiadent.pl`.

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
