# Facebook, Instagram i wizytówka Google (D-346, D-347)

**Stan na 28.12.2026: wygląd, `sameAs`, poprawka przy 320 px i treść polityki zaakceptowane (D-348). Gotowe na gałęzi `feat/profile-fb-ig` w obu repozytoriach, niescalone i nieopublikowane. Warunek akceptacji polityki spełniony: właściciel potwierdził, że wiadomości z Facebooka i Instagrama da się trwale usunąć ze skrzynki gabinetu (D-349). Publikacja wymaga osobnej zgody.**

## 1. Rozwiązanie
| Ikona | Adres | Etykieta PL / EN |
|---|---|---|
| Facebook | `https://www.facebook.com/drkasiadent` | Facebook |
| Instagram | `https://www.instagram.com/drkasiadent/` | Instagram |
| Google | `https://maps.app.goo.gl/Csd8QziQhVbjAZY76` | Wizytówka Google / Google Business Profile |

- Do etykiet dodano „(otwiera się w nowej karcie)” / „(opens in a new tab)”, jak przy innych odnośnikach strony.
- Jedno źródło adresów, ikon i etykiet: `wydanie/profile_spolecznosciowe.py`. Generator `buduj-witryne-produkcja.py` (repozytorium źródeł) wstawia ikony pod opisem gabinetu w stopce 38 stron i `sameAs` do węzła `Dentist` (strona główna i Kontakt, PL i EN). Zablokowane źródła bez zmian.
- Styl: klasa `f-profile` w `d/style.css` (repozytorium źródeł).
- `wydanie/kontrola_wydania.py` odrzuca wydanie bez ikon lub `sameAs` oraz z kodem śledzącym albo osadzeniem Meta.
- Bez skryptów i zasobów Meta. Ikona Google to grafika w kodzie strony; jedynym zasobem Google pozostaje mapa na Kontakcie.
- Kolejność scalania: najpierw `kasiadent`, potem `kasiadent-zrodla`.

### Wizytówka Google – weryfikacja (28.12.2026)
Odnośnik otwiera miejsce „dr KASIA DENT”, Stomatolog, Osadnicza 3/B33, 84-240 Reda, 505 518 718, kasiadent.pl. Nie jest to dawna wizytówka „Idea Dent”. Dane są zgodne ze stroną.

`sameAs` zawiera ten adres, bo jednoznacznie wskazuje ten sam gabinet. `hasMap` pozostaje bez zmian i prowadzi do punktu na mapie. Adres jest krótkim odnośnikiem udostępniania Google; gdyby przestał działać, wystarczy zmienić go w jednym miejscu.

## 2. Wygląd
Wariant A z trzema ikonami zaakceptowany (D-347, D-348). Podgląd: [desktop](references/profile-stopka-desktop.png), [mobile](references/profile-stopka-mobile.png). Pole 44 × 44 px, ikona 22 px, odstęp 12 px, ta sama ramka i kolor dla wszystkich.

## 3. Testy
### Końcowy kandydat
Katalog `kasiadent-witryna\kandydat-publikacja-2026-12-18-104027\wydanie`, 115 plików. SHA-256 `manifest.sha256`:
`2233c51055342e528b42249c15bf080eefd7c309bc16cce6e94ebc6411ca002f`

| Plik | SHA-256 |
|---|---|
| `polityka-prywatnosci.html` | `0c983bf883d4e67e7252433e968ed276691c980cc1e4993a622e6bd41534d195` |
| `en/privacy-policy.html` | `49638d81cd4e38fead7e5aa8745952437d4f6545252b25566acb7033999ac984` |
| `index.html` | `0d54a62145423895a4bd2f40698bdd93eebdccc56e086a7f576b71d741c39239` |
| `en/index.html` | `b07b5fbc03db28f45f04f48611491644430c35ca4104f456214c027e01b62920` |
| `kontakt.html` | `27a1fa73af263b6c50110ac0db82a878b264355e82ae227105ed3505532cfcd0` |
| `en/contact.html` | `aa1e85001d82116af7b7052c2553ce5d73e3c6c89b7c8c37454d34dcec7d550e` |
| `d/style.css` | `53edcf6999a52e6f322046887d8b300104bc4709a109b9a92f22c5a82a90fd08` |
| `assets/css/polityka.css` | `492b6257061935146f814290c01db39a4fcdeb3f08a2c0ab625edbdaf324c315` |

Od wydania z pełną regresją (`c13dbf05…4798`) różni się wyłącznie jednym akapitem punktu 11 na stronach polityki PL i EN. Dla tych stron powtórzono kontrolę układu w trzech przeglądarkach, axe-core i kontrolę odnośników (Chromium) – bez błędów. Pozostałe pliki są identyczne, więc obowiązują wyniki poniżej.

### Pełna regresja
Kandydat o sumie manifestu `c13dbf05…4798` względem wydania produkcyjnego `2e5c2cb4…fe4951`; 38 stron przy 320, 390 i 1440 px.

| Kontrola | Chromium | Firefox | WebKit |
|---|---|---|---|
| Obraz strony nad stopką (36 stron; bez polityki, której treść się zmieniła) | identyczny | identyczny | identyczny |
| Nowe przewijanie poziome, błędy JavaScript | brak | brak | brak |
| Etykiety, adresy, pole 44 px, równe odstępy, kliknięcie | poprawne | poprawne | poprawne |
| Bez JavaScriptu (390 px) | poprawne | poprawne | poprawne |
| Klawiatura i widoczny fokus | poprawne | poprawne | fokus widoczny; przejścia klawiszem Tab nie potwierdzono* |
| Polityka PL i EN przy 320 px: nadmiar szerokości przed / po | 11 / 0 px | 0 / 0 px | 11 / 0 px |

| Pozostałe | Wynik |
|---|---|
| axe-core (Chromium), 38 stron × 390 i 1440 px | 0 naruszeń |
| Połączenia zewnętrzne przy wczytaniu | tylko istniejąca mapa Google na Kontakcie |
| JSON-LD | 4 węzły `Dentist` z trzema adresami `sameAs`; reszta, w tym `hasMap`, identyczna |
| `kontrola_wydania.py`; testy jednostkowe `wydanie/` | 0 błędów; 95 testów, 1 pominięty |

\* Testowy WebKit na Windows przechodzi klawiszem Tab (także z Alt) tylko po przyciskach i pomija wszystkie odnośniki strony, tak samo w obecnym wydaniu produkcyjnym.

Na telefonie stopka jest wyższa o 56 px, na desktopie bez zmian. WebKit na Windows nie jest Safari z iPhone'a. Nie sprawdzano prawdziwych telefonów, czytników ekranu ani zewnętrznych walidatorów Schema.org i Google.

## 4. Polityka prywatności
Końcowe brzmienie: `content/polityka-prywatnosci_pl.md` i `content/polityka-prywatnosci_en.md` – ostatnie zdanie punktu 1 i nowy punkt 11 (dotychczasowy 11 to teraz 12). To analiza robocza, nie porada prawna; zalecane potwierdzenie przez prawnika.

| Zapis | Podstawa (odczyt 27–28.12.2026) |
|---|---|
| Współadministrowanie statystykami strony na Facebooku, własna podstawa prawna gabinetu | wyrok TSUE C-210/16; [załącznik Meta](https://www.facebook.com/legal/terms/page_controller_addendum) |
| Dane zdrowotne mimo ostrzeżenia | zapis z punktu 4 polityki; dodane ukrycie lub usunięcie publicznego komentarza i rozmowa poza mediami społecznościowymi |
| Transfer poza EOG, w tym do USA | [polityka prywatności Meta](https://www.facebook.com/privacy/policy) z 23.07.2026, część o przekazywaniu informacji |
| Standardowe klauzule umowne | [Centrum pomocy Meta](https://www.facebook.com/help/566994660333381) |
| Ramy ochrony danych UE–USA | [oświadczenie Meta Platforms, Inc.](https://www.facebook.com/privacy/policies/data_privacy_framework/) z 20.11.2026 |
| Dalsze przechowywanie po usunięciu przez gabinet określa Meta (bez podawania terminów, D-348) | [polityka prywatności Meta](https://www.facebook.com/privacy/policy), „Jak długo przechowujemy Twoje dane?” |
| Usunięta rozmowa pozostaje u drugiej osoby | Centrum pomocy: [Messenger](https://www.facebook.com/help/messenger-app/194400311449172), [Instagram](https://help.instagram.com/1467256816910908/) |

Listy uczestników DPF na stronie Departamentu Handlu USA nie sprawdzano bezpośrednio; podstawą jest oświadczenie Meta, dlatego polityka mówi „Meta informuje”.

**Usuwanie w praktyce:** Meta opisuje usuwanie rozmów na Instagramie i w Messengerze. [Opis skrzynki Meta Business Suite](https://www.facebook.com/business/help/294426838452244) wymienia tylko foldery „Gotowe” i „Spam”, a to nie jest usunięcie. Usuwanie rozmów strony w Business Suite opisują jedynie poradniki zewnętrzne, ale właściciel potwierdził tę możliwość na koncie gabinetu (D-349). Instrukcja: `UTRZYMANIE.md`, punkt 11.
