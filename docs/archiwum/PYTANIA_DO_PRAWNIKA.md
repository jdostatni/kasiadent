# Pytania do prawnika przed publikacją strony

> **ZAMKNIĘTE 2026-12-14.** Właściciel przekazał pozytywne odpowiedzi (D-312–D-315). Niczego nie wysyłamy. Dokument zostaje jako zapis pytań.

## Zakres przed publikacją: trzy pytania (2026-12-14)

**Tło:** strona gabinetu stomatologicznego PL i EN, jeszcze niepubliczna. Hosting i poczta: Hostido, umowa powierzenia nr 407/2026 z 14.12.2026 (D-307). Formularz (imię, e-mail, telefon, wiadomość; ostrzeżenie, by nie podawać informacji o zdrowiu) → SMTP Hostido → `kontakt@kasiadent.pl` → przekierowanie na bezpłatny Gmail gabinetu (D-261). Kopie zapasowe do 14 dni; zapora ModSecurity włączona, jej logi mogą zawierać dane z żądań (D-308, D-309).

1. **Gmail:** czy bezpłatny Gmail może służyć do odbierania i przechowywania wiadomości z formularza gabinetu? Czy wymaga umowy powierzenia albo zmiany modelu obsługi poczty?

   **Odpowiedź:** pozytywna – informacja właściciela, D-312.

2. **Mapa Google:** czy automatycznie ładowana mapa na stronie Kontakt wymaga uprzedniej zgody? Jeśli tak – jaki najprostszy mechanizm wystarczy?

   **Odpowiedź:** pozytywna – informacja właściciela, D-313.

3. **Polityki prywatności PL i EN:** czy przygotowane teksty prawidłowo opisują formularz, retencję i ewentualne dane dotyczące zdrowia (w tym podstawy przetwarzania i potrzebę wyznaczenia inspektora ochrony danych)? Umowa z Hostido w § 2 ust. 3 odwołuje się do art. 9 ust. 2 lit. b RODO – czy ta rozbieżność wymaga działania i jak ją uwzględnić?

   **Odpowiedź:** pozytywna – informacja właściciela, D-315 (oraz D-314: dane identyfikacyjne praktyki).

**Do przekazania:** projekt polityk `docs/archiwum/POLITYKA_PRYWATNOSCI_PROPOZYCJA.md` (załączniki A i B oraz pkt 9), zrzuty formularza i mapy, umowa powierzenia (egzemplarz właściciela, poza repozytorium).

---

## Załącznik referencyjny: wcześniejszy pakiet A–F

Poniższe zagadnienia zostają jako materiał pomocniczy. Nie są automatycznie osobnymi warunkami publikacji; warunki wynikające z zatwierdzonych decyzji zestawia `docs/archiwum/DECYZJE_PRZED_PUBLIKACJA.md`.

**Stan:** 2026-12-14. Dokument nie zawiera porad ani rozstrzygnięć prawnych. Zbiera tylko kwestie otwarte; miejsca „Odpowiedź” wypełnia prawnik. Teksty zatwierdzone na stronie pozostają bez zmian do czasu osobnej decyzji właściciela.

## Załączniki do przekazania

| Nr | Załącznik | Skąd |
|---|---|---|
| 1 | Proponowane zmiany polityki prywatności PL i EN (Z1–Z9) z pełnymi tekstami | `polityka-prywatnosci-do-weryfikacji-prawnej.html` (materiały z 2026-12-12, poza repozytorium) albo `docs/archiwum/POLITYKA_PRYWATNOSCI_PROPOZYCJA.md` |
| 2 | Propozycja tekstu o mapie | `docs/archiwum/POLITYKA_PRYWATNOSCI_PROPOZYCJA.md` pkt 9 |
| 3 | Zrzuty: formularz, strona Kontakt z mapą, cennik PL i EN | ze środowiska chronionego hasłem (przygotuje Claude na prośbę) |
| 4 | Wzorzec i treść cennika | `docs/WZORZEC_CENNIKA.md`, `docs/CENNIK_2026-12.md` |
| 5 | Fotografie użyte na stronie i posiadane zgody oraz licencje | właściciel (poza repozytorium; dokumentów zgód nie dodajemy do Git) |

## Stan faktyczny (wspólny)

- Strona gabinetu w dwóch językach, jeszcze niepubliczna. Hosting i poczta domenowa: Hostido. Brak analityki i reklam; strona nie ustawia własnych plików cookies.
- Formularz: imię, e-mail, telefon, wiadomość; bez pola zgody; ostrzeżenie, by nie podawać informacji o zdrowiu (D-213).
- Droga wiadomości (D-261, jeszcze nieuruchomiona): formularz → SMTP Hostido → `kontakt@kasiadent.pl` → automatyczne przekierowanie → bezpłatne konto Gmail gabinetu. Gabinet czyta i odpowiada w Gmailu.

## A. Bezpłatny Gmail

**Ustalone:** konto Gmail jest dotychczasowym adresem kontaktowym gabinetu i jest podane na stronie. Nie mamy umowy powierzenia z Google dla tego konta. Przechowywanie: 180 dni od zakończenia korespondencji, ręczny przegląd raz w miesiącu (D-262).

1. Czy gabinet może tak odbierać i przechowywać wiadomości pacjentów (model D-261)?
2. Jaką rolę ma Google (odrębny administrator, podmiot przetwarzający)?
3. Czy potrzebna jest umowa powierzenia, a jeśli tak – czy wymaga to płatnej usługi (np. Google Workspace)?
4. Podstawa i zabezpieczenia przekazywania poza EOG (Data Privacy Framework, klauzule umowne; status odwołania C-703/25 P).
5. Co z danymi o zdrowiu podanymi mimo ostrzeżenia (art. 9 RODO)?
6. Skutki negatywnej oceny: który wariant jest dopuszczalny (np. skrzynka tylko na Hostido bez przekierowania, Workspace)?

**Odpowiedź:**

## B. Mapa Google ładowana automatycznie (D-304, D-305)

**Ustalone:** na stronach Kontakt PL i EN jest ramka `google.com/maps/embed`, która ładuje się sama, bez pytania o zgodę. Pozostałe strony nie łączą się z Google.

1. Czy potrzebna jest uprzednia zgoda (art. 399 Prawa komunikacji elektronicznej)?
2. Jaka jest podstawa przekazania adresu IP i danych przeglądarki do Google?
3. Czy zapis cookies przez Google (zwłaszcza u zalogowanych) zmienia ocenę?
4. Rola Google (odrębny administrator czy współadministrowanie, C-40/17).
5. Obowiązek informacyjny: wystarczy polityka, czy także informacja przy mapie?
6. Jeśli zgoda jest wymagana: czy wystarczy zgoda tylko na mapę (po kliknięciu), czy potrzebny jest baner? (Alternatywa techniczna: lokalna grafika i odnośnik zamiast mapy.)

**Odpowiedź:**

## C. Dane gabinetu a czasowe ograniczenie podawania nazwiska (D-303)

**Ustalone:** strony „O mnie” zastąpiono stronami tymczasowymi; nazwisko osoby prowadzącej gabinet pozostaje tylko w polityce prywatności jako dane administratora. Na stronach są nazwa „dr KASIA DENT”, adres, telefon, e-mail i dane strukturalne gabinetu (bez nazwiska). Repozytorium z historią treści pozostaje publiczne.

1. Jakie dane administratora muszą być w polityce (art. 13 ust. 1 lit. a RODO)?
2. Jakie oznaczenia podmiotu muszą być na stronie praktyki lekarskiej (przepisy o działalności leczniczej, o świadczeniu usług drogą elektroniczną, zasady etyki i informowania o usługach)? W jakim miejscu i formie?
3. Czy dane strukturalne mogą pomijać nazwisko?
4. Gdzie są granice wyłączenia nazwiska?

**Odpowiedź:**

## D. Okresy przechowywania

**Ustalone:**

| Dane | Okres | Uwaga |
|---|---|---|
| korespondencja | 180 dni od zakończenia | przegląd ręczny raz w miesiącu |
| pseudonimy IP (HMAC) do limitów wysyłek | do 24 h | mogą trafić do kopii zapasowych Hostido (pakiet NVME 2: do 14 dni wstecz) |
| dziennik zdarzeń formularza (czas i kod, bez IP i treści) | 30 dni | można go zestawić z logami serwera |
| logi hostingu (publiczna dokumentacja Hostido) | WWW 14 dni, zapora 4 tygodnie, SMTP 6 miesięcy | mogą zostać w kopiach zapasowych (do 14 dni) |

1. Czy te okresy są uzasadnione i jak je opisać w polityce?
2. Czy dziennik bez adresów IP to dane osobowe?
3. Czy można zaakceptować standardowe kopie z bazą limitów (decyzja warunkowa PP-2)?
4. Czy formularz bez pola zgody może opierać się na art. 6 ust. 1 lit. b i f; czy sprzeciw trzeba wyróżnić (art. 21 ust. 4); czy wystarcza klauzula przy formularzu bez nazwy administratora (D-213 pkt 6)?
5. Weryfikacja wersji EN polityki razem z PL (D-300).

**Odpowiedź:**

## E. Cennik

**Ustalone:** 42 pozycje PL i EN, kwoty w złotych, bez daty obowiązywania; w jednym wierszu „100 zł / gratis dla stałych pacjentów”. Znieczulenie miejscowe (50 zł) to osobna pozycja; usunięcie zęba mlecznego w znieczuleniu powierzchniowym (220 zł) i nasiękowym (260 zł) ma znieczulenie w nazwie, a właściciel nie potwierdził jeszcze, czy 50 zł się dolicza.

1. Czy cennik jest informacją, a nie reklamą w rozumieniu przepisów dla lekarzy dentystów (w tym zapis „gratis dla stałych pacjentów”)?
2. Wymagania przejrzystości i uwidaczniania cen (ceny brutto, obniżki, data obowiązywania, odniesienie do regulaminu organizacyjnego).
3. Jak przedstawić rozliczenie znieczulenia, by nie wprowadzać w błąd?

**Odpowiedź:**

## F. Fotografie

**Ustalone:** właściciel zadeklarował posiadanie zgód i praw dla wdrożenia testowego (D-255); dokumentów nie przekazano ani nie weryfikowano. Fotografie na stronach „O mnie” nie są publikowane, dopóki obowiązuje D-303. Część zdjęć ilustracyjnych usług przygotowano generatorem obrazów (D-148).

1. Jaki zakres zgód i licencji jest potrzebny do publikacji (odrębnie od testu)?
2. Osoby małoletnie i inne osoby widoczne na zdjęciach (zgoda opiekuna).
3. Obraz udostępniania w mediach społecznościowych (Open Graph) zawiera fotografię – czy wymaga osobnej zgody?
4. Czy obrazy wygenerowane lub przetworzone komputerowo wymagają oznaczenia lub innych zastrzeżeń na stronie gabinetu?
5. Jak obsłużyć wycofanie zgody?

**Odpowiedź:**
