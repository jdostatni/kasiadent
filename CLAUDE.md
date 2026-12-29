# CLAUDE.md – zasady pracy nad projektem dr KASIA DENT

Projekt: strona internetowa gabinetu stomatologicznego dr KASIA DENT.
Repozytorium: https://github.com/jdostatni/kasiadent
Język komunikacji i treści strony: polski.

## 0. Role i podział decyzji
- **Właściciel projektu** podejmuje wszystkie ostateczne decyzje dotyczące architektury, technologii, wyglądu, funkcjonalności i treści.
- **ChatGPT** pełni funkcję analityka, planisty i recenzenta. Jego uwagi i rekomendacje są zapisywane w `docs/REVIEW.md`. ChatGPT widzi tylko to, co jest na GitHubie, a nie lokalne, niewysłane zmiany.
- **Claude Code** odpowiada za implementację, testowanie i przygotowanie zmian zatwierdzonych przez właściciela. Nie podejmuje decyzji projektowych na własną rękę.
- **Rekomendacje AI (Claude, ChatGPT i inne) nie są automatycznie zatwierdzonymi decyzjami.** Wdrożenie wymaga wyraźnej akceptacji właściciela.
- Model zgody na całe zadanie opisuje punkt 5 i decyzja D-001 w `docs/DECISIONS.md`.
- Zatwierdzone decyzje właściciela są rejestrowane w `docs/DECISIONS.md`. Wpis o statusie innym niż „Zatwierdzona" nie uprawnia do wdrożenia.
- Jeśli rekomendacja AI jest sprzeczna z zatwierdzoną decyzją, obowiązuje decyzja właściciela. Sprzeczność zgłoś do rozstrzygnięcia.
- Pliki `docs/DECISIONS.md` i `docs/REVIEW.md` aktualizuj tylko na polecenie właściciela.
- **Zatwierdzonych decyzji nie wolno merytorycznie nadpisywać ani usuwać.** Nowa decyzja zastępująca poprzednią jest zapisywana jako kolejny wpis, a poprzedni otrzymuje status „Zastąpiona przez D-xxx".
- Poprawki techniczne istniejących wpisów (np. literówka, błędny odnośnik, formatowanie) są dopuszczalne wyłącznie po zgodzie właściciela i nie mogą zmieniać treści decyzji.

## 1. Zatwierdzone elementy projektu
- Zatwierdzone teksty, logo, kolory, typografia i inne elementy identyfikacji wizualnej mogą być zmieniane **wyłącznie za wyraźną zgodą właściciela projektu** (zgoda może być zawarta w szczegółowo opisanym i zaakceptowanym planie zadania, punkt 2).
- Nie poprawiaj, nie skracaj i nie przeredagowuj zatwierdzonych treści na własną rękę, także w celu poprawy stylu lub pisowni. Zaproponuj zmianę i poczekaj na decyzję.
- Elementy zatwierdzone należy oznaczać w kodzie lub dokumentacji, aby było widać, które są chronione.
- Nie wymyślaj treści medycznych, cen, godzin otwarcia, danych kontaktowych ani opinii pacjentów. W razie braku danych użyj wyraźnie oznaczonego tekstu zastępczego i zapytaj.

## 2. Plan przed większymi zmianami
- Przed większą zmianą (nowa podstrona, zmiana struktury, układu, stylów globalnych, dodanie zależności lub narzędzia) przedstaw plan: cel, zakres, lista plików, ryzyka.
- Poczekaj na akceptację, zanim zaczniesz wprowadzać zmiany.
- Plan wymienia wprost także **operacje objęte zgodą**: gałąź (nazwa), zmieniane pliki, uzgodnione testy, poprawki błędów w zakresie, `git add` i `git commit`, `git push` gałęzi zadania oraz utworzenie Pull Requesta. Operacja niewymieniona w planie nie jest objęta zgodą (punkt 5).
- Zmiany architektury, technologii, zatwierdzonych treści i wyglądu wymagają wyraźnej akceptacji właściciela. Jeżeli zostały szczegółowo opisane i zaakceptowane w planie zadania, nie wymagają ponownej zgody podczas jego realizacji. **Każde odstępstwo od planu wymaga nowej zgody.**
- Przebieg zadania: plan, akceptacja właściciela, wykonanie, commit i push (jeśli objęte zgodą), Pull Request do przeglądu ChatGPT. Uwagi z przeglądu to rekomendacje i są wprowadzane dopiero po akceptacji właściciela. Merge następuje wyłącznie po osobnej zgodzie właściciela.
- Małe, jednoznaczne poprawki w ramach bieżącego zadania można wykonać bez planu, ale trzeba je zgłosić zgodnie z punktem 8.

## 3. Technologia i architektura
- Pierwsza wersja: czysty HTML, CSS i JavaScript, bez frameworków i bez kroku budowania, chyba że właściciel zdecyduje inaczej.
- Na początku stosuj **prostą, płaską strukturę HTML/CSS/JavaScript** (np. podstrony `.html`, wspólny folder na style, skrypty i obrazy). Nie narzucaj struktury folderów charakterystycznej dla Astro. Konkretną strukturę przedstaw w planie i uzgodnij przed utworzeniem.
- Struktura i kod mają ułatwiać późniejszą migrację do **Astro**:
  - powtarzalne elementy (nagłówek, stopka, nawigacja, kafelki usług) zapisuj w jednakowej, spójnej formie, tak aby dało się je później łatwo wydzielić do komponentów lub layoutu;
  - nie wymagaj ani nie udawaj komponentów, których czysty HTML nie obsługuje natywnie; powtarzalny fragment może być po prostu powielonym, identycznym blokiem kodu, wyraźnie oznaczonym komentarzem (np. początek i koniec fragmentu);
  - treści oddzielaj od struktury i stylów na tyle, na ile pozwala czysty HTML, i nie powielaj ich w wielu miejscach bez potrzeby;
  - JavaScript pisz modułowo i bez zależności od globalnego stanu, a style bez zależności od kolejności ładowania stron;
  - ścieżki do zasobów stosuj spójnie, aby uniknąć ich przepisywania przy migracji.
- Preferuj semantyczny HTML, dostępność (WCAG: kontrast, teksty alternatywne, nawigacja klawiaturą) i responsywność (podejście mobile-first).
- Nie dodawaj bibliotek ani zależności zewnętrznych bez zgody.

### Odporność na błędy i wydajność animacji
Zasady wizualne, ruch i dostępność opisuje `DESIGN.md`. Poniżej tylko wymagania techniczne.
- Treść i podstawowa nawigacja działają bez JavaScriptu i bez zewnętrznych bibliotek JS (progresywne ulepszanie). Awaria animacji nie może blokować strony ani ukrywać zawartości.
- Stan początkowy ukrywający element (np. `opacity: 0` przed animacją) ustawiaj dopiero po poprawnym uruchomieniu skryptu animacji (np. klasa dodana do `<html>`), a nie domyślnie w CSS.
- Skrypty animacji ładuj nieblokująco (`defer` lub moduł) i zabezpiecz je tak, aby ich błąd nie zatrzymał nawigacji ani menu mobilnego.
- Preferuj animowanie `transform` i `opacity`. Nie animuj właściwości wymuszających przeliczanie układu (`width`, `height`, `top`, `left`, `margin`). `will-change` stosuj selektywnie i tylko dla elementów faktycznie animowanych.
- Preferuj CSS (`transition`, `animation`). Wejście sekcji w widok wykrywaj przez `IntersectionObserver`, a nie przez zdarzenie `scroll`.
- Rezerwuj miejsce na obrazy i placeholdery (`width` i `height` lub `aspect-ratio`), aby uniknąć przesunięć układu.
- `prefers-reduced-motion: reduce` wyłącza lub ogranicza ruch zbędny, a treść pozostaje widoczna.
- Przed zgłoszeniem animacji do akceptacji sprawdź ją przy wyłączonym JavaScripcie oraz przy ograniczonej wydajności (emulacja urządzenia mobilnego).

## 4. Spójność i style
- Wszystkie podstrony korzystają ze wspólnych arkuszy stylów. Nie duplikuj stylów w poszczególnych plikach HTML i nie używaj stylów inline.
- Kolory, czcionki, odstępy i rozmiary definiuj raz, jako zmienne CSS (custom properties) w jednym pliku, i używaj ich wszędzie.
- Nagłówek, stopka, nawigacja i przyciski mają wyglądać i działać tak samo na wszystkich podstronach.
- Przed dodaniem nowego stylu lub elementu sprawdź, czy nie istnieje już odpowiednik, i użyj go ponownie.
- Przyjmij jednolite nazewnictwo klas, plików i folderów (np. małe litery, myślniki, bez polskich znaków w nazwach plików).

## 5. Git, gałęzie i publikacja
### Zgoda na całe zadanie
- Zatwierdzony plan zadania (punkt 2) obejmuje wszystkie **wymienione w nim** operacje. Wykonuj je bez ponownych pytań i bez zatrzymywania się po każdym kroku.
- Zgoda dotyczy wyłącznie tego zadania, jego gałęzi i wymienionych plików. **Wygasa po zakończeniu zadania** i nie przenosi się na kolejne.
- Zgoda musi być wyraźna. Niejasną lub urwaną wiadomość traktuj jako brak zgody i dopytaj.
- Każde odstępstwo od zatwierdzonego planu (nowe pliki, nowe operacje, nowe narzędzia, zmiana zakresu) wymaga nowej zgody. Zatrzymaj się i zapytaj.
- Większe zmiany przygotowuj na **osobnej gałęzi**, nigdy bezpośrednio na `main`. Utworzenie i przełączenie na gałąź wymienioną w zatwierdzonym planie nie wymaga ponownej zgody.
- Przed commitem sprawdź listę zmienionych plików, zakres diff, brak sekretów i brak plików niezwiązanych z zadaniem. Przy niezgodności zatrzymaj się. Push wykonuj tylko gałęzi zadania, bez `--force`.

### Ochrona przed publikacją plików roboczych (obowiązkowe, repozytorium jest publiczne)
- Pliki dodawaj **wyłącznie po nazwach**: `git add -- plik1 plik2`.
- **Zakazane:** `git add .`, `git add -A`, `git add --all`, `git add -u`, `git commit -a` oraz dodawanie całych katalogów i wzorców (np. `git add docs`, `git add *.md`).
- Przed commitem sprawdź `git diff --cached --name-status` **i zawartość zmian** (`git diff --cached`; obrazy i inne pliki binarne obejrzyj).
- Przed pushem sprawdź ponownie zakres wysyłanych commitów: `git log --stat origin/main..HEAD`.
- `git commit` i `git push` wykonuj **osobnymi poleceniami**; push dopiero po odczytaniu wyniku kontroli.
- Materiały robocze (plany, analizy, makiety, zrzuty, notatki, atrapy) przechowuj **poza publicznym repozytorium**, np. w osobnym folderze w `C:\Kuguar\Strona`. Jeśli muszą leżeć w repozytorium, to tylko w `robocze/` (w `.gitignore`).
- Hook `.githooks/pre-commit` włącza się raz na każdym komputerze: `git config core.hooksPath .githooks`. Nie omijaj go (`--no-verify`); przepuszczenie pliku przez `DOPUSC` wymaga zgody właściciela.

### Samodzielność techniczna (zadania z poleceniem „kontynuuj samodzielnie”)
- Jeżeli właściciel zleca zadanie z wyraźnym poleceniem samodzielnej realizacji, Claude Code wykonuje bez pytań w trakcie: utworzenie gałęzi zadania (`feat/…`, `fix/…`, `docs/…`), zmiany plików kodu, testów i dokumentacji technicznej związanych z zadaniem, uruchamianie lokalnych testów, serwerów i przeglądarki na `127.0.0.1`, narzędzi już zainstalowanych w `kasiadent-narzedzia/`, `git add`, `git commit`, `git push` gałęzi zadania oraz otwarcie Pull Requesta (także stosu PR).
- Drobne decyzje techniczne (nazwy, struktura testów, refaktoryzacja wewnątrz plików zadania, poprawki błędów w zakresie, sposób stabilizacji testów) Claude podejmuje sam i opisuje w raporcie końcowym.
- Pliki generowane poza repozytorium (kandydaci wydań, raporty, kopie) zapisuje w **nowych** katalogach; nie nadpisuje istniejących wyników i nie usuwa plików.
- Kwestie wymagające akceptacji Claude zbiera i przedstawia **zbiorczo z rekomendacjami** w raporcie końcowym, kontynuując pozostałe prace; nie zatrzymuje się przy każdej z nich.
- Ta samodzielność **nie obejmuje** pozycji z listy „Zawsze osobna zgoda właściciela” (merge, wdrożenie, poczta/DNS, nowe zależności i narzędzia, zatwierdzone treści i wygląd, blokady D-154/D-259, zasady bezpieczeństwa, operacje destrukcyjne) ani danych osobowych (punkt 6). Nie zmienia też `docs/DECISIONS.md` ani `docs/REVIEW.md` bez polecenia.

### Bez zgody (analiza)
- Czytanie plików i dokumentacji, `git status`, `git diff`, `git log`, `git fetch` i inne bezpieczne kontrole niezmieniające plików. Planowanie oraz zgłaszanie błędów, ryzyk i konfliktów.
- To nie jest zgoda na instalowanie narzędzi, uruchamianie niezweryfikowanego kodu ani zmienianie plików.

### Zawsze osobna zgoda właściciela, także w ramach zatwierdzonego zadania
- Scalanie do `main` (w tym merge Pull Requesta) i każda publikacja na hostingu (deployment).
- Instalacja nowych skilli, bibliotek i narzędzi.
- Zmiana zasad bezpieczeństwa.
- Usuwanie gałęzi, przepisywanie historii (`rebase`, `commit --amend` po wysłaniu, `reset --hard`, `push --force`) i inne operacje destrukcyjne.
- Zmiany architektury, technologii, zatwierdzonych treści, logo, kolorów, typografii, wyglądu oraz nowe funkcjonalności, chyba że zostały szczegółowo opisane i zaakceptowane w planie zadania (punkt 2). Każde odstępstwo od planu wymaga nowej zgody.

## 6. Bezpieczeństwo i dane
- Nie umieszczaj w repozytorium haseł, kluczy API, tokenów, plików `.env` ani innych sekretów.
- **Materiały zawierające wizerunek pacjentów lub dane osobowe** (imiona, nazwiska, zdjęcia, nagrania, dokumentacja, opinie z danymi osobowymi) **nie mogą trafiać do repozytorium bez wcześniejszego sprawdzenia podstawy prawnej (np. zgoda zgodna z RODO, tajemnica lekarska) i wyraźnej zgody właściciela projektu.** W przykładach i makietach używaj wyraźnie fikcyjnych danych.
- Pliki wrażliwe dodawaj do `.gitignore` (po uzgodnieniu).
- Jeśli znajdziesz w repozytorium dane wrażliwe, przerwij pracę i poinformuj o tym właściciela.
- Formularze kontaktowe i zgody (RODO, cookies, polityka prywatności) wymagają uzgodnienia przed wdrożeniem.

## 7. Zakres pracy
- Modyfikuj wyłącznie pliki związane z bieżącym zadaniem.
- Nie wykonuj przy okazji refaktoryzacji, formatowania ani porządków w plikach niezwiązanych z zadaniem.
- Jeśli zauważysz problem poza zakresem zadania, zgłoś go i poczekaj na decyzję, nie naprawiaj go samodzielnie.
- Zmieniaj pliki wskazane w zatwierdzonym planie, po sprawdzeniu ich zawartości. Usuwaj pliki tylko wtedy, gdy plan wymienia je wprost.

## 8. Raportowanie zmian
Po zakończeniu zadania przedstaw **jeden zbiorczy raport** (bez raportów pośrednich, chyba że pojawi się problem):
1. wykonane czynności,
2. listę zmodyfikowanych, dodanych i usuniętych plików z krótkim opisem zmian,
3. wyniki testów oraz to, czego nie sprawdzono lub nie zakończono,
4. identyfikator commita i link do Pull Requesta, jeśli istnieją,
5. problemy i ryzyka,
6. elementy wymagające decyzji właściciela.

## 9. Styl komunikacji
- Komunikuj się po polsku, zwięźle i konkretnie.
- W razie niejasności zapytaj, zamiast zgadywać.
- Jasno oddzielaj to, co zostało wykonane i sprawdzone, od tego, co jest propozycją.

## 10. Skill UI/UX Pro Max
- Skill `ui-ux-pro-max` (`.claude/skills/ui-ux-pro-max/`, wersja i źródło w pliku `VERSION`) daje wyłącznie **rekomendacje**. Nie zastępuje zatwierdzonych kolorów, logo, typografii ani tekstów (punkt 1).
- Flagi `--persist` i `--force` skryptu `search.py` (zapis plików `design-system/`) wymagają mojej zgody.
- Aktualizacja skilla lub dodanie innych skilli wymaga mojej zgody i wcześniejszego przeglądu kodu.
- Taste Skill jest odłożony: nie instaluj go ani nie uruchamiaj, dopóki właściciel nie zdecyduje inaczej.

## 11. Strategia testowania A/B/C (D-168)
- Zakres testów dobieraj do zakresu zmian: poziom A – drobna zmiana, B – nowa podstrona lub komponent, C – przed publikacją lub przy istotnej zmianie wspólnej architektury. Szczegóły i zakresy domyślne: D-168 w `docs/DECISIONS.md`.
- Przed testami sprawdź aktualne wcześniejsze wyniki i wykorzystaj je. Nie powtarzaj pozytywnie zakończonych testów, jeżeli pliki, zależności i istotne warunki pozostają niezmienione; identyczność kandydatów z plikami końcowymi potwierdzaj sumami kontrolnymi.
- Unikaj testów, plansz i rozbudowy infrastruktury testowej, które nie wynikają z rzeczywistego zakresu zmiany.
- Przed kosztownymi testami przedstaw zakres, liczbę przebiegów, uzasadnienie, możliwość wykorzystania wcześniejszych wyników i szacowany czas – i poczekaj na akceptację. Nie rozszerzaj zatwierdzonego zakresu bez kolejnej zgody.
- W raportach rozróżniaj nowe wyniki, wykorzystane wcześniejsze wyniki i testy pominięte. Wymagania jakościowe, dostępności i bezpieczeństwa pozostają bez zmian.

## Aktualny przewodnik wdrożeniowy

Przed nowym zadaniem dotyczącym strony zapoznaj się z `docs/IMPLEMENTATION_GUIDE.md`, który wskazuje zatwierdzone źródła prawdy, decyzje 56–118, checklistę oraz otwarte kwestie. Dokument ten nie zmienia zasad zgód z niniejszego `CLAUDE.md`. Aktualne zatwierdzone decyzje są dopisane do `docs/DECISIONS.md`; historyczny rejestr 1–55 znajduje się w `content/docs/DECISIONS_1-55.md`.

## Bramka Claude Design przed implementacją (decyzje 187–191)

Przed rozpoczęciem właściwej implementacji strony Claude Design przygotowuje trzy wyraźnie różne **rzeczywiste projekty wizualne strony głównej**, każdy w wersji desktop i mobile, zgodne z zatwierdzonymi treściami i identyfikacją. Nie projektować na tym etapie podstron usług. Wykorzystać dostępny skill UI/UX Pro Max jako wsparcie rekomendacji; nie instalować nowych narzędzi bez osobnej zgody. Właściciel wybiera lub łączy elementy koncepcji i musi zatwierdzić ostateczny kierunek **przed** implementacją. Następnie HTML/CSS/JS etapami, osobnymi PR. Szczegóły: `docs/IMPLEMENTATION_GUIDE.md`, zatwierdzone decyzje D-065–D-137 w `docs/DECISIONS.md`.

## 12. Zakres dostępu do plików i repozytoria (bezwzględne, D-340)
- Uprawnienia dotyczą **wyłącznie projektu strony dr KASIA DENT**: `C:\Kuguar\Strona` oraz plików tymczasowych i pamięci samej sesji.
- Na dysku D: wolno korzystać **tylko z zatwierdzonych katalogów kopii projektu** (lista: `docs/KOPIA_ZAPASOWA.md`) i z nowych katalogów kopii zaakceptowanych przez właściciela.
- Zabronione: przeglądanie i listowanie innych katalogów (także nadrzędnych), wyszukiwanie i analizowanie innych plików właściciela, otwieranie, kopiowanie, zmienianie i usuwanie danych spoza projektu, audyty innych danych i dysków, szyfrowanie dysków, instalowanie VeraCrypt. Nie poruszaj też tematu innych folderów na D:.
- `jdostatni/kasiadent-zrodla` musi pozostać **prywatne**, a widoczność `jdostatni/kasiadent` bez zmian. Do źródeł trafia tylko to, co przepuszcza lista dozwolonych (`docs/PROPOZYCJA_STRUKTURY.md`); w `C:\Kuguar\Strona` nigdy `git clean`, `reset --hard` ani `checkout -f` dla repozytorium źródeł.

