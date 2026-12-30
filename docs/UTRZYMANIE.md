# Utrzymanie strony dr KASIA DENT

**Stan na 19.12.2026.** Ten dokument wystarcza, żeby wrócić do prac po przerwie. To główny punkt wejścia. Plany i instrukcje z drogi do publikacji są w `docs/archiwum/`. Przy rozbieżności obowiązuje ten dokument i najnowsze decyzje w `docs/DECISIONS.md`. Zasady pracy: `CLAUDE.md`.

## Katalogi i dokumenty

```
C:\Kuguar\Strona\
  kasiadent\                   repozytorium (GitHub)
  kasiadent-podstrony-raport\  generator strony (prywatne repozytorium źródeł)
  kasiadent-zrodla-witryny\    układ, style, zdjęcia, obraz udostępniania (prywatne repozytorium; NIE usuwać)
  kasiadent-narzedzia\         Python (venv, venv-pillow), Node, PHP, Composer
  kasiadent-witryna\           wdrożone wydanie, dzienniki, odczyty serwera
  logo\  zdjecia-o-mnie-nowe\  kasiadent-ulotka\  kasiadent-korekta-zdjec\  szyld_wewn\   materiały źródłowe
```

| Potrzeba | Dokument w `docs/` |
|---|---|
| kopia i odtworzenie | `KOPIA_ZAPASOWA.md` |
| ponowna instalacja narzędzi testowych | `NARZEDZIA_TESTOWE.md` |
| wzorce stron i etykiety | `WZORZEC_*.md`, `UI_LABELS_PL_EN.md`, `LOGO_USAGE.md` |
| SEO, mapa, cennik, dawny tryb „Wykluczenie” | `SEO.md`, `MAPA_GOOGLE.md`, `CENNIK_2026-12.md`, `WYKLUCZENIE_NAZWISKA.md` |
| struktura, dwa repozytoria, zmiana cennika | `PROPOZYCJA_STRUKTURY.md` |
| Facebook, Instagram, wizytówka Google (ikony, `sameAs`) | `PROFILE_SPOLECZNOSCIOWE.md` |
| monitoring automatyczny (alarmy, wyłączenie) | `README.md` w prywatnym `jdostatni/kasiadent-monitoring`; plan: `MONITORING_PLAN.md` |
| decyzje i przegląd | `DECISIONS.md`, `REVIEW.md` |

## 1. Stan produkcyjny
- Adres kanoniczny: `https://www.kasiadent.pl` (PL), `/en/` (EN). Uruchomienie: **18.12.2026** (D-338).
- Strony „O mnie” (D-351, D-352): tryb D-303 zakończony; budowa i publikacja odrzucają wydanie bez pełnych stron PL i EN. Produkcja (stan 2026-12-28, po publikacji D-354): pełne strony O mnie, sitemapa 34 adresy (monitoring sprawdza 34), pakiety 1 i 3 zamknięte (D-355), pakiet 2 opublikowany 29.12 (D-357, D-358): mapa i odnośniki do wizytówki Google. Cennik PL i EN zaktualizowany i opublikowany 29.12 (D-361, D-362). Biogram O mnie PL i EN zaktualizowany i opublikowany 29.12 (D-359, D-360).
- **Opinie Google:** w odpowiedzi nie podawaj żadnych danych medycznych i nie potwierdzaj publicznie, że dana osoba była pacjentem lub była leczona. Sprawy indywidualne przenieś do kontaktu prywatnego.
- Formularz kontaktowy PL i EN działa; próba ze strony 19.12: SPF, DKIM, DMARC = PASS.
- Mapa Google na Kontakcie, GA4 wyłączone, brak banera cookies (D-217).
- `datePublished` sześciu artykułów na stronie: 2026-12-18.

## 2. Wdrożone wydanie
| Element | Wartość |
|---|---|
| Katalog wydania | `C:\Kuguar\Strona\kasiadent-witryna\kandydat-publikacja-2026-12-18-221402\wydanie` |
| Plików | 141 w `public_html` |
| SHA-256 `manifest.sha256` | `6925edf947e7ff49ffce2e6a1d74a0b4903d0f6260a74fbde76d59fac781d744` |
| Publikacja | 29.12.2026 (D-361, D-362); data w nazwie katalogu to `datePublished` artykułów, nie dzień publikacji |
| Źródła | `kasiadent` 5765be3, `kasiadent-zrodla` 3fab2dd; 30.12 odbudowane z `main` 0d562c0 i 4f3f2fe – ta sama suma (D-363) |
| Kopia poprzedniego wydania | na serwerze: `~/wydania/prod-poprzednie-20261229-221703-2321648` (stary cennik) |
| Aplikacja formularza | wersja z limitem 8/24 h (D-329, D-330) |

**Uwaga o datach:** w `content/blog-*.md` pole `datePublished` jest puste. Skrypt budowy wypełnia puste pola podaną datą, więc **przy każdej aktualizacji podawaj `2026-12-18`**, dopóki data nie zostanie wpisana do źródeł (wymaga zgody właściciela).

## 3. Domeny i DNS
Rejestrator i DNS: **AfterMarket** (D-332). Hosting: **Hostido**, konto `host126812`, IP `185.110.48.173`. Serwerów nazw Hostido nie używamy; jego strefa jest nieaktualna i niepubliczna. DNSSEC wyłączony.

| Domena | Ważna do (WHOIS 19.12) |
|---|---|
| `kasiadent.pl` | 2031-11-02 |
| `drkasiadent.pl` | 2028-12-06 |

Termin opłacenia hostingu: sprawdzić w panelu Hostido i wpisać do kalendarza (nieznany).

| Wpis (TTL 300) | `kasiadent.pl` | `drkasiadent.pl` |
|---|---|---|
| A `@`, `www`, `*` | `185.110.48.173` | `185.110.48.173` |
| A `mail` | `185.110.48.173` | (z `*`) |
| MX | `10 mail.kasiadent.pl.` | `10 blackhole.aftermarket.pl.` |
| TXT `@` | `v=spf1 include:spf.hostido.pl -all` | `v=spf1 -all` |
| TXT `_dmarc` | `v=DMARC1; p=reject; adkim=s; aspf=s` | jak obok |
| TXT `x._domainkey` | klucz z końcówką `…MOQIDAQAB` (pełny w `wydanie/prod/kontrola-dns.py`, stała `DKIM`) | brak |

**Nie stosuj ponownie szablonów DNS z AfterMarket** – mają stare adresy A i zastępują całą strefę.

## 4. Certyfikaty SSL
Let's Encrypt z DirectAdmin (ACME, ECDSA P-384, bez wildcard, automatyczne odnawianie). Nazwy: obie domeny, `www` i `mail`. Ważne do **2027-03-18**. Odnawianie wymaga, by nazwy wskazywały serwer. Kontrola z serwera: `wdroz-prod.sh tls-sprawdz 185.110.48.173 kasiadent.pl:443 www.kasiadent.pl:443 drkasiadent.pl:443 www.drkasiadent.pl:443`.

## 5. Poczta
- Skrzynka wysyłkowa `formularz@kasiadent.pl` (SMTP `host126812.xce.pl:465`, SSL); `kontakt@kasiadent.pl` przekierowuje na skrzynkę gabinetu w Gmailu (D-261).
- Gmail wysyła odpowiedzi ze swojego adresu, nie z domeny.
- Limit Hostido: 20 jednostek na dobę; jedna wiadomość formularza = 2.
- **DirectAdmin pokazuje inny klucz DKIM niż ten, którym serwer podpisuje** – nie przepisuj klucza z panelu do DNS. Po każdej zmianie DKIM po stronie Hostido: `python wydanie/prod/dkim-weryfikacja.py <wiadomość.eml>`. Zgłoszenie: `docs/HOSTIDO_ZGLOSZENIE_DKIM.md`.

## 6. Formularz, baza, cron
- `public_html/kontakt-wyslij.php` i `kontakt-znacznik.php`; aplikacja poza `public_html` w `~/domains/kasiadent.pl/{src,bin,vendor,config,dane}`.
- Hasło SMTP tylko w `config/konfiguracja.php` (600).
- Limity: 8 wiadomości z formularza na 24 h (D-329) i pozostałe z D-263, D-270, D-280. SQLite `dane/limity.sqlite` przechowuje wpisy najwyżej dobę.
- Cron `cron-prod.sh` czyści bazę; gdy stoi, formularz sam odmawia (503). Telefon i e-mail na stronie działają niezależnie.

## 7. Kopie
| Co | Gdzie |
|---|---|
| Kopie `public_html` i aplikacji na serwerze | `~/wydania/` (odczyt: `wdroz-prod.sh lista`, `kopie`) |
| Stan sprzed publikacji (strona zastępcza) | `~/wydania/prod-poprzednie-20261218-184654-1487655` |
| Wdrożone wydanie | katalog z punktu 2 (lokalnie) |
| Kopie hostingu | standardowe Hostido (D-308), do 14 dni wstecz |
| Kod i treści | GitHub `jdostatni/kasiadent` (repozytorium publiczne) |
| Generator i źródła | GitHub `jdostatni/kasiadent-zrodla` (prywatne) |

**Poza Gitem:** narzędzia (`kasiadent-narzedzia`), `kasiadent\backend\vendor`, wydania i materiały robocze – tylko na komputerze i w kopiach na dysku zewnętrznym. Procedura kopii i odtworzenia: `docs/KOPIA_ZAPASOWA.md`.

## 8. Aktualizacja strony
1. Gałąź i PR; zmiany treści i wyglądu tylko za zgodą. Cennik: `docs/PROPOZYCJA_STRUKTURY.md`, „Zmiana cennika”. Zmiany w generatorze i źródłach zapisz w repozytorium źródeł.
2. Budowa (Git Bash, nic nie wysyła): `bash wydanie/prod/buduj-kandydata.sh 2026-12-18` – wypisuje `KATALOG` i `SUMA`. Przy zmienionym artykule ustaw mu `dateModified`. Narzędzia, odtworzenie środowiska i zgodność generatorów: `docs/SRODOWISKO_BUDOWY.md`.
3. Próby na atrapie: `test-aplikacja-prod.sh`, `test-wdroz-prod.sh` (`wydanie/prod/`), `python -m unittest discover -s wydanie -p "test_*.py"`.
4. Nowy wpis `### D-NNN – Hostido produkcja: publikacja` (Zatwierdzona). Skrypt przyjmie też stary wpis D-335 – o zgodzie na każdą aktualizację i tak decyduje właściciel.
5. Właściciel w PowerShell: `& 'C:\Program Files\Git\bin\bash.exe' C:\Kuguar\Strona\kasiadent\wydanie\prod\sesja-publikacja.sh KATALOG SUMA` i `PUBLIKUJ`. Klucz SSH musi być w agencie Windows.
6. Kontrole: `kontrola-witryny.py`, `kontrola-po-publikacji.py --przerwa 2 --bez-prywatnych`, `wdroz-prod.sh porownaj KATALOG`.

Sama aplikacja formularza: `wdroz-prod.sh aplikacja` (osobna zgoda, `autoryzacja.txt`). Połączenie z serwerem jest domyślnie zablokowane; aktywny wiersz w `autoryzacja.txt` usuwa się po sesji.

## 9. Wycofanie aktualizacji
`sesja-publikacja.sh wycofaj prod-poprzednie-…` (nazwę podaje dziennik publikacji; uruchamia właściciel). Działa między pełnymi wydaniami; powrót do wydania sprzed D-351 przywraca strony zastępcze O mnie (skrypt ostrzega) i wymaga cofnięcia listy adresów w monitoringu. Strony zastępczej sprzed pierwszej publikacji nie przywraca. Obecnie do wycofania służy `prod-poprzednie-20261229-221703-2321648` – przywraca stronę sprzed zmiany cennika, więc ze **starymi cenami**. Gdy kopia zawiedzie lub uszkodzone jest samo aktualne wydanie: opublikuj ponownie katalog i sumę z punktu 2 (punkt 8, krok 5). Po każdej publikacji zaktualizuj punkt 2 i nazwę kopii w tym punkcie.

## 10. Awaria
1. Ustal, co nie działa: strona, formularz czy poczta. Sprawdź z innej sieci (telefon).
2. Strona „One moment, please…” lub 429: zapora hostingu dla Twojego adresu – poczekaj, nie odświeżaj seryjnie.
3. Domena nie działa: AfterMarket (opłata, rekordy z punktu 3).
4. Ostrzeżenie o certyfikacie: punkt 4, DirectAdmin → Certyfikaty SSL.
5. 5xx lub pusta strona: status Hostido; `porownaj` z katalogiem z punktu 2; gdy pliki się różnią – ponowna publikacja tego katalogu, gdy winne jest nowe wydanie – wycofanie (punkt 9).
6. Formularz odmawia: `wdroz-prod.sh status` (cron, błędy), `smtp-sprawdz`. Strona działa dalej – bez pośpiechu.
7. Podejrzenie włamania lub wycieku: zmiana haseł (właściciel), zachowanie logów, ocena obowiązku zgłoszenia (RODO, 72 h) z prawnikiem.

## 11. Harmonogram kontroli
| Co | Kiedy |
|---|---|
| Strona, certyfikaty, przekierowania, DNS, formularz bez wysyłki | automatycznie (D-344); czytać raport miesięczny |
| Search Console (po uruchomieniu) | co tydzień przez miesiąc, potem co miesiąc |
| Cron i błędy formularza (`status`), skrzynka i korespondencja starsza niż 180 dni (D-262), wiadomości i komentarze na Facebooku i Instagramie (D-347) | co miesiąc |
| Próbna wiadomość z formularza (SPF, DKIM, DMARC), PHPMailer i PHP, kopia `C:\Kuguar\Strona` | co kwartał |
| Domeny i hosting | 90, 60 i 30 dni przed terminem |

Szczegóły: `docs/MONITORING_PLAN.md` (limit formularza to dziś 8, nie 100).

### Comiesięczny przegląd Facebooka i Instagrama (D-347)
Razem z przeglądem Gmaila. Obowiązuje od publikacji punktu 11 polityki prywatności.
1. W [Meta Business Suite](https://business.facebook.com) otwórz **Skrzynka odbiorcza** i sprawdź osobno Messenger i Instagram, także foldery **Gotowe** i **Spam** oraz prośby o wiadomość na Instagramie.
2. Usuń rozmowy zakończone ponad 180 dni temu. Zostaw tylko te, które trzeba zachować z powodu przepisów lub roszczeń. **„Gotowe”, „Spam” i archiwizacja nie usuwają rozmowy** – wybierz **Usuń**.
3. Instagram (instagram.com lub aplikacja): **Wiadomości** → rozmowa → ikona informacji → **Usuń czat** → **Usuń**.
4. Messenger: otwórz rozmowę strony i wybierz jej usunięcie z menu. Po odświeżeniu sprawdź, że nie ma jej w żadnym folderze ani w wyszukiwarce skrzynki.
5. Wiadomość z danymi o zdrowiu: nie odpowiadaj na jej treść, zaproponuj telefon lub wizytę i nie kopiuj jej dalej. Gdy nie jest już potrzebna, usuń ją bez czekania 180 dni. Jeżeli informacja należy do dokumentacji medycznej, najpierw zapisz ją w dokumentacji.
6. Komentarze z danymi o zdrowiu lub danymi innych osób: ukryj lub usuń od razu po zauważeniu.

Usunięcie działa tylko w skrzynce gabinetu: druga osoba nadal widzi rozmowę, a Meta usuwa dane według własnych terminów.

Właściciel potwierdził 28.12.2026, że wiadomości z Facebooka i Instagrama da się trwale usunąć ze skrzynki gabinetu (D-349). Meta może zmienić nazwy poleceń. Gdyby usuwanie przestało być możliwe, wyłącz wiadomości w ustawieniach strony i zgłoś zmianę polityki.

### Kwartalny ręczny test formularza
Monitoring nie wysyła wiadomości, więc dostarczanie poczty sprawdza tylko ten ręczny test (ostatni: 19.12.2026, następny: do 19.03.2027).
1. Wyślij z `https://www.kasiadent.pl/kontakt` wiadomość próbną z wyraźnie fikcyjnymi danymi (np. imię „Test”) i własnym adresem e-mail.
2. Sprawdź, że dotarła do skrzynki gabinetu (także spam).
3. W Gmailu: **⋮ → Pokaż oryginał** – SPF, DKIM i DMARC mają mieć `PASS`.
4. Usuń wiadomość próbną. Gdy nie dotarła: punkty 5, 6 i 10.

### Wyłączenie i ponowne uruchomienie monitoringu (bez AI)
W przeglądarce; na stronie i Hostido nic się nie zmienia.

**Wyłączenie:** GitHub → `jdostatni/kasiadent-monitoring` → **Actions** → **Monitoring** → **⋯** → **Disable workflow**; potem Healthchecks.io → zadanie `kasiadent-monitoring` → **Pause**.

**Ponowne uruchomienie:** ten sam ekran → **Enable workflow** → **Run workflow** (tryb `pelny`); pauza w Healthchecks.io zdejmie się po pierwszym meldunku.

## 12. Pozostałe zadania (nie blokują działania)
1. Monitoring (D-019, D-344) uruchomiony 20.12.2026; obserwacja do 3.01.2027.
2. Google Search Console i Bing Webmaster, zgłoszenie `sitemap.xml`.
3. Potwierdzenie weryfikacji medycznej artykułów (D-192, D-195) – w rejestrze brak zamknięcia.
4. Sprawdzenie na prawdziwych urządzeniach: iPhone/Safari, Firefox, czytnik ekranu (D-156, D-182, D-193, D-195).
5. Wpisanie `datePublished` 2026-12-18 do `content/` (za zgodą).
6. Zgłoszenie do Hostido o kluczach DKIM.
7. Porządki: środowisko `/pre/` na serwerze; foldery `_do-usuniecia-2026-12-19` (i `-b` do `-e`), `C:\Kuguar\Odtworzenie-2026-12-19`, worktree `kasiadent-wt-struktura` i kandydaci z prób czekają na zgodę na usunięcie.
8. FAQ (D-086, D-195) i niezamknięte pozycje w `docs/archiwum/WARUNKI_PUBLIKACJI.md` do przejrzenia.
