# Profile na Facebooku i Instagramie (D-346)

**Stan na 27.12.2026: przygotowane na gałęzi, niescalone i nieopublikowane. Na akceptację właściciela czekają: wygląd (pkt 2) i treść polityki prywatności (pkt 4).**

## 1. Rozwiązanie
- Adresy: `https://www.facebook.com/drkasiadent`, `https://www.instagram.com/drkasiadent/`.
- Jedno źródło adresów, ikon i etykiet: `wydanie/profile_spolecznosciowe.py`. Generator `buduj-witryne-produkcja.py` (repozytorium źródeł) wstawia ikony do stopki 38 stron (PL, EN, 404, polityka) i `sameAs` do węzła `Dentist` (strona główna i Kontakt, PL i EN). Zablokowane źródła stron bez zmian.
- Styl: klasa `f-profile` w `d/style.css` (repozytorium źródeł), z istniejących zmiennych kolorów.
- `wydanie/kontrola_wydania.py` odrzuca wydanie bez ikon lub `sameAs` oraz z kodem śledzącym albo osadzeniem Meta.
- Bez Meta Pixel, skryptów, osadzeń i plików z serwerów Meta. Połączenie z Meta następuje dopiero po kliknięciu.
- Zmiany w obu repozytoriach działają tylko razem: najpierw scalić `kasiadent`, potem `kasiadent-zrodla`.

## 2. Wygląd – do akceptacji
Podgląd: [desktop](references/profile-stopka-desktop.png), [mobile](references/profile-stopka-mobile.png).

| Wariant | Miejsce | Ocena |
|---|---|---|
| **A (zalecany, w kodzie)** | pod logo i opisem gabinetu | wypełnia pustą część kolumny; wysokość stopki na desktopie bez zmian, na telefonie +56 px |
| B | kolumna Kontakt, pod e-mailem | logiczne sąsiedztwo, ale sugeruje kontakt przez Messengera |
| C | jasny pasek na dole | podwyższa pasek; na telefonie łamie go na dwa wiersze |

Pole kliknięcia 44 × 44 px, białe ikony 22 px, ramka w kolorze linii. Etykiety dla czytników: „Facebook (otwiera się w nowej karcie)”, „Facebook (opens in a new tab)” i odpowiednio Instagram.

## 3. Testy (kandydat z wariantem A względem wydania produkcyjnego `2e5c2cb4…fe4951`)
| Kontrola | Wynik |
|---|---|
| 38 stron × 320, 390, 1440 px: obraz strony nad stopką | identyczny we wszystkich 114 porównaniach |
| Pozostałe kolumny stopki, błędy JavaScript | bez zmian, brak błędów |
| Przewijanie poziome | brak nowego; polityka PL i EN przy 320 px przewija się także w obecnym wydaniu (pkt 5) |
| axe-core, 38 stron × 390 i 1440 px | 0 naruszeń |
| Nazwy, pole 44 px, adresy, `rel`, `target`; przy 390 px bez JavaScriptu | poprawne na 38 stronach |
| Klawiatura, widoczny fokus, kliknięcie (PL i EN) | poprawne |
| Kontrast: ikona / ramka na granacie | 15,9:1 / 4,6:1 |
| Połączenia zewnętrzne przy wczytaniu | tylko istniejąca mapa Google na Kontakcie |
| JSON-LD | 4 węzły `Dentist` z `sameAs`; reszta danych identyczna |
| `kontrola_wydania.py`; testy jednostkowe `wydanie/` | 0 błędów; 95 testów, 1 pominięty |

Nie sprawdzano: Firefox, Safari, prawdziwe telefony, zewnętrzne walidatory Schema.org i Google (`sameAs` to standardowa właściwość `Thing`; test wyników rozszerzonych wykonać po publikacji).

## 4. Polityka prywatności – propozycja do akceptacji
**Wniosek: zmiana jest potrzebna z powodu prowadzenia profili, a nie samych ikon.** To analiza robocza, nie porada prawna; zalecane potwierdzenie przez prawnika.

- Według TSUE (wyrok C-210/16) prowadzący stronę na Facebooku odpowiada za dane odwiedzających wspólnie z Facebookiem.
- [Załącznik Meta o statystykach strony](https://www.facebook.com/legal/terms/page_controller_addendum) (wersja z 25.04.2023, odczyt 27.12.2026) określa współadministrowanie z Meta Platforms Ireland Limited i wymaga, aby prowadzący stronę sam wskazał swoją podstawę prawną, uzasadniony interes i dane kontaktowe. Główną odpowiedzialność za obowiązki RODO w zakresie statystyk przyjmuje Meta.
- Obecna polityka obejmuje tylko stronę internetową i kontakt przez nią. Punkt 9 (cookies) i punkt 10 (odnośniki) pozostają prawdziwe, bo strona niczego z Meta nie wczytuje.

Zakres: nowy punkt 11, dotychczasowy 11 staje się 12, jedno zdanie w punkcie 1. Odwołania do „sekcji 9” zostają poprawne.

### PL
**Punkt 1, ostatnie zdanie:**

> Niniejsza polityka prywatności dotyczy korzystania ze strony internetowej www.kasiadent.pl, kontaktu z gabinetem za jej pośrednictwem oraz profili gabinetu w mediach społecznościowych (sekcja 11).

**Nowy punkt 11:**

> ## 11. Profile w mediach społecznościowych
>
> Gabinet prowadzi profile dr KASIA DENT na Facebooku i Instagramie. Na stronie internetowej znajdują się wyłącznie odnośniki do tych profili. Strona nie korzysta z narzędzi śledzących Meta ani nie wczytuje treści z tych serwisów. Połączenie z nimi następuje dopiero po kliknięciu odnośnika.
>
> W związku z prowadzeniem profili administrator może przetwarzać dane osób, które je odwiedzają, obserwują, komentują, reagują na treści lub wysyłają wiadomości. Są to w szczególności: nazwa i zdjęcie profilu, treść komentarzy i wiadomości, reakcje oraz inne informacje udostępnione przez użytkownika.
>
> Dane te przetwarzane są w celu prowadzenia profili, informowania o działalności gabinetu, odpowiadania na komentarze i wiadomości oraz analizy zbiorczych statystyk – na podstawie prawnie uzasadnionego interesu administratora, polegającego na komunikacji z użytkownikami i poznaniu zainteresowania publikowanymi treściami (art. 6 ust. 1 lit. f RODO).
>
> Prosimy nie podawać w komentarzach ani wiadomościach informacji dotyczących stanu zdrowia. Komentarze są widoczne publicznie.
>
> Dostawcą serwisów jest Meta Platforms Ireland Limited z siedzibą w Dublinie, która przetwarza dane użytkowników także we własnych celach, jako odrębny administrator. W zakresie danych wykorzystywanych do tworzenia statystyk strony na Facebooku administrator i Meta Platforms Ireland Limited są współadministratorami. Administrator otrzymuje wyłącznie statystyki zbiorcze. Zasadniczą treść uzgodnień oraz sposób realizacji praw opisują „Informacje o statystykach strony” udostępniane przez Meta na Facebooku.
>
> Wiadomości prywatne przechowywane są przez okres wskazany w sekcji 5 dla korespondencji organizacyjnej. Komentarze i reakcje pozostają widoczne do czasu ich usunięcia przez użytkownika, administratora lub serwis.
>
> Meta może przetwarzać dane poza Europejskim Obszarem Gospodarczym, w tym w Stanach Zjednoczonych. Szczegóły opisuje polityka prywatności Meta: www.facebook.com/privacy/policy
>
> Osobie, której dane dotyczą, przysługują prawa opisane w sekcji 8, w tym prawo do wniesienia sprzeciwu.

### EN
**Section 1, last sentence:**

> This privacy policy applies to the use of the www.kasiadent.pl website, to contacting the practice through it and to the practice's social media profiles (section 11).

**New section 11:**

> ## 11. Social media profiles
>
> The practice runs dr KASIA DENT profiles on Facebook and Instagram. The website contains only links to these profiles. It does not use Meta tracking tools or load content from these services. A connection to them is made only after you click a link.
>
> In connection with running the profiles, the controller may process data of people who visit or follow them, comment, react to content or send messages. These include in particular: profile name and picture, the content of comments and messages, reactions and other information made available by the user.
>
> These data are processed in order to run the profiles, provide information about the practice, reply to comments and messages and analyse aggregated statistics – on the basis of the controller's legitimate interest in communicating with users and understanding interest in the published content (Article 6(1)(f) GDPR).
>
> Please do not provide information about your health in comments or messages. Comments are publicly visible.
>
> The services are provided by Meta Platforms Ireland Limited, based in Dublin, which also processes users' data for its own purposes as a separate controller. With regard to data used to create statistics for the Facebook page, the controller and Meta Platforms Ireland Limited are joint controllers. The controller receives only aggregated statistics. The essence of the arrangement and the way to exercise your rights are described in the “Information about Page Insights” made available by Meta on Facebook.
>
> Private messages are kept for the period stated in section 5 for organisational correspondence. Comments and reactions remain visible until they are deleted by the user, the controller or the service.
>
> Meta may process data outside the European Economic Area, including in the United States. Details are set out in the Meta privacy policy: www.facebook.com/privacy/policy
>
> Data subjects have the rights described in section 8, including the right to object.

### Do potwierdzenia przy akceptacji
Propozycja zakłada, że wiadomości z Messengera i Instagrama będą usuwane tak jak e-maile: po 180 dniach, przy comiesięcznym przeglądzie. Jeżeli gabinet nie chce tego robić, można wyłączyć wiadomości w Meta Business Suite i usunąć te fragmenty.

Po akceptacji: zmiana `content/polityka-prywatnosci_pl.md` i `_en.md`, ponowna budowa stron polityki, kontrolowana aktualizacja blokady D-154 wersji PL i kontrola długości adresów przy 320 px.

## 5. Zauważone poza zakresem
Polityka PL i EN na produkcji przewija się poziomo przy 320 px. Nie naprawiono. Można to połączyć ze zmianą treści polityki.
