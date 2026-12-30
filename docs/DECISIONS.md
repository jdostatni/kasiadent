# Rejestr decyzji właściciela projektu

Rejestr zawiera wyłącznie decyzje właściciela projektu dr KASIA DENT.
Propozycje i rekomendacje AI **nie są** tu wpisywane jako zatwierdzone. Są w `docs/REVIEW.md`.

## Zasada niezmienności
- Zatwierdzonych decyzji **nie wolno merytorycznie nadpisywać ani usuwać**.
- Nowa decyzja zastępująca poprzednią jest zapisywana jako **kolejny wpis**. Poprzedni wpis zmienia wyłącznie status na „Zastąpiona przez D-xxx" lub „Uchylona" (z datą), a jego treść pozostaje bez zmian.
- **Poprawki techniczne** (np. literówka, błędny odnośnik, formatowanie) są dopuszczalne wyłącznie po zgodzie właściciela projektu i nie mogą zmieniać treści decyzji.

## Statusy
- **Zatwierdzona**: obowiązuje i można ją wdrażać.
- **Zastąpiona**: zastąpiona nowszą decyzją (podaj identyfikator).
- **Uchylona**: przestała obowiązywać bez następcy.

## Format wpisu
| Pole | Opis |
|---|---|
| Identyfikator | `D-001`, `D-002`, … (kolejne numery, bez ponownego użycia) |
| Data | RRRR-MM-DD, data decyzji właściciela |
| Obszar | architektura / technologia / wygląd / funkcjonalność / treść / proces |
| Opis | Co zostało postanowione |
| Uzasadnienie | Dlaczego |
| Źródło | Odwołanie do przeglądu (`R-xxx`), jeśli dotyczy, albo „własna decyzja właściciela" |
| Status | Zatwierdzona / Zastąpiona przez D-xxx / Uchylona |

## Decyzje

### D-001 – Model współpracy: zgoda na całe zadanie
- **Data:** 2026-11-11
- **Obszar:** proces
- **Opis:** Po zatwierdzeniu przez właściciela konkretnego zadania (zakres, pliki, operacje) Claude Code wykonuje wszystkie wymienione w nim rutynowe czynności bez ponownych pytań: utworzenie i przełączenie gałęzi zadania, zmiany wskazanych plików, uzgodnione testy, poprawki w zakresie, `git add`, `git commit`, `git push` gałęzi zadania oraz utworzenie Pull Requesta, o ile plan je wymienia. Zgoda obowiązuje tylko w ramach danego zadania i wygasa po jego zakończeniu. Zmiany architektury, technologii, zatwierdzonych treści i wyglądu wymagają wyraźnej akceptacji właściciela; jeżeli zostały szczegółowo opisane i zaakceptowane w planie zadania, nie wymagają ponownej zgody podczas jego realizacji, a każde odstępstwo od planu wymaga nowej zgody. Zawsze wymagają osobnej zgody: merge do `main`, publikacja na hostingu (deployment), instalacja skilli, bibliotek i narzędzi, zmiana zasad bezpieczeństwa, usuwanie gałęzi, przepisywanie historii Git i inne operacje destrukcyjne. Po zadaniu Claude Code przedstawia jeden zbiorczy raport. Rekomendacje recenzji ChatGPT są wprowadzane dopiero po akceptacji właściciela.
- **Uzasadnienie:** Ograniczenie liczby pytań o drobne operacje techniczne przy zachowaniu pełnej kontroli właściciela nad decyzjami projektowymi.
- **Źródło:** własna decyzja właściciela
- **Status:** Zatwierdzona

<!-- Wzór wpisu:

### D-001 – Krótki tytuł
- **Data:** RRRR-MM-DD
- **Obszar:** …
- **Opis:** …
- **Uzasadnienie:** …
- **Źródło:** R-xxx lub „własna decyzja właściciela"
- **Status:** Zatwierdzona
-->

## Decyzje z konsultacji projektu strony — numery rozmowy 56–118

Poniższe zatwierdzenia właściciela przeniesiono z rozmowy projektowej. Numery **56–118** są numerami pytań z rozmowy, a identyfikatory **D-002–D-064** są identyfikatorami rejestru GitHub. Data rejestracji: 2026-11-15; daty poszczególnych wcześniejszych zatwierdzeń nie są tu osobno potwierdzone. Wszystkie poniższe wpisy mają źródło „własna decyzja właściciela”. Uzasadnienie: zaakceptowany wariant projektowy; w razie rozbieżności obowiązuje późniejsza decyzja wskazana w opisie.

### D-002 – decyzja 56: Hosting
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Hosting
- **Opis:** Wybór hostingu Hostido/ViperHost odłożony do etapu przed publikacją.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 56
- **Status:** Zastąpiona przez D-218

### D-003 – decyzja 57: Formularz
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Formularz
- **Opis:** Formspree po weryfikacji RODO; rezerwowo formularz PHP na własnym hostingu.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 57
- **Status:** Zastąpiona przez D-214

### D-004 – decyzja 58: Prywatność
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Prywatność
- **Opis:** Przygotować projekt polityki prywatności i cookies PL/EN do weryfikacji prawnej.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 58
- **Status:** Zatwierdzona

### D-005 – decyzja 59: Publikacja
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Publikacja
- **Opis:** Bez sztywnej daty; PL i EN uruchomić razem po ukończeniu i testach.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 59
- **Status:** Zatwierdzona

### D-006 – decyzja 60: Środowisko testowe
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Środowisko testowe
- **Opis:** Ostateczna decyzja C zastępuje wcześniejszą B (testy wyłącznie lokalne): prywatne środowisko pod https://www.kasiadent.pl/test/, chronione hasłem; testowe EN pod /test/en/. Wdrożenie zależy od hostingu.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 60
- **Status:** Zatwierdzona

### D-007 – decyzja 61: Proces
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Proces
- **Opis:** GitHub głównym źródłem; praca na gałęziach, przegląd i akceptacja przed publikacją.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 61
- **Status:** Zatwierdzona

### D-008 – decyzja 62: SEO lokalne
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** SEO lokalne
- **Opis:** Priorytet Reda i okoliczne wsie/miejscowości, również Rumia i Wejherowo; bez sztucznego nasycania tekstów nazwami. Dodatkowe miejscowości były propozycją, nie zatwierdzoną listą.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 62
- **Status:** Zatwierdzona

### D-009 – decyzja 63: Wizytówka Google
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Wizytówka Google
- **Opis:** Wizytówka Google gabinetu jeszcze nie istnieje; utworzyć i zweryfikować przed publikacją.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 63
- **Status:** Zastąpiona przez D-130

### D-010 – decyzja 64: Obrazy
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Obrazy
- **Opis:** Automatyczna optymalizacja: WebP/AVIF gdy obsługiwane, responsywne rozmiary, lazy loading poza pierwszym ekranem.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 64
- **Status:** Zatwierdzona

### D-011 – decyzja 65: Testy
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Testy
- **Opis:** Jedno wspólne konto dostępowe do prywatnego środowiska testowego.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 65
- **Status:** Zatwierdzona

### D-012 – decyzja 66: Testy
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Testy
- **Opis:** Formularz w trybie testowym; zgłoszenia oznaczone TEST i nieobsługiwane jako zgłoszenia pacjentów.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 66
- **Status:** Zatwierdzona

### D-013 – decyzja 67: Backup
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Backup
- **Opis:** GitHub plus kopie zapasowe hostingu.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 67
- **Status:** Zatwierdzona

### D-014 – decyzja 68: Dostępność
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Dostępność
- **Opis:** WCAG 2.2 AA jako cel projektowy; wymagane również testy manualne.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 68
- **Status:** Zatwierdzona

### D-015 – decyzja 69: Testy
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Testy
- **Opis:** Rozszerzone testy Windows, Android, iPhone, tablet; Chrome, Firefox, Edge i Safari; PL/EN.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 69
- **Status:** Zatwierdzona

### D-016 – decyzja 70: Wydajność
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Wydajność
- **Opis:** Cel co najmniej 90 Lighthouse w każdej z czterech kategorii na mobile i desktop, dla reprezentatywnych podstron.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 70
- **Status:** Zatwierdzona

### D-017 – decyzja 71: Proces
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Proces
- **Opis:** Wszystkie aktualizacje przez PR i akceptację właściciela przed merge; pilne poprawki bezpieczeństwa mają priorytet, lecz też wymagają zgody.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 71
- **Status:** Zatwierdzona

### D-018 – decyzja 72: Formularz
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Formularz
- **Opis:** Imię, e-mail, wiadomość i telefon (wówczas opcjonalny); zachować minimalizację danych i ostrzeżenie, by nie przesyłać danych medycznych. Obowiązkowość telefonu doprecyzowuje decyzja 104.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 72
- **Status:** Zatwierdzona

### D-019 – decyzja 73: Monitoring
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Monitoring
- **Opis:** Automatyczny monitoring dostępności strony i certyfikatu HTTPS z powiadomieniami e-mail.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 73
- **Status:** Zatwierdzona

### D-020 – decyzja 74: Odbiór
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Odbiór
- **Opis:** Formalna checklista odbioru: wygląd, PL/EN, linki, formularz, mobile, SEO, bezpieczeństwo, wydajność; publikacja po akceptacji.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 74
- **Status:** Zatwierdzona

### D-021 – decyzja 75: Publikacja
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Publikacja
- **Opis:** Kontrolowane uruchomienie po testach /test/; sprawdzić HTTPS, przekierowania, formularz, PL/EN i indeksowanie.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 75
- **Status:** Zatwierdzona

### D-022 – decyzja 76: Utrzymanie
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Utrzymanie
- **Opis:** 14 dni wzmożonej kontroli po publikacji; poprawki nadal wymagają zgody.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 76
- **Status:** Zatwierdzona

### D-023 – decyzja 77: Blog
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Blog
- **Opis:** Każdy nowy artykuł wymaga akceptacji PL/EN, metadanych i linków przed publikacją.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 77
- **Status:** Zatwierdzona

### D-024 – decyzja 78: Rollback
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Rollback
- **Opis:** Zachować ostatnią działającą wersję dla szybkiego wycofania nieudanej publikacji.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 78
- **Status:** Zatwierdzona

### D-025 – decyzja 79: Usługi
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Usługi
- **Opis:** Indeks /uslugi: siedem kart, nazwa, krótkie opisy z zatwierdzonych materiałów i linki.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 79
- **Status:** Zatwierdzona

### D-026 – decyzja 80: Blog
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Blog
- **Opis:** Indeks bloga: karty artykułów, wprowadzenie, link Czytaj więcej. Wcześniejszy element daty na kartach zastępuje decyzja 81.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 80
- **Status:** Zatwierdzona

### D-027 – decyzja 81: Blog
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Blog
- **Opis:** Nie wyświetlać dat publikacji artykułów, także na kartach bloga.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 81
- **Status:** Zatwierdzona

### D-028 – decyzja 82: Blog
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Blog
- **Opis:** Jako autora wyświetlać tylko nazwę gabinetu dr KASIA DENT, bez imienia i nazwiska.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 82
- **Status:** Zatwierdzona

### D-029 – decyzja 83: Proces
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Proces
- **Opis:** Poprawki strony testowej rejestrować w uporządkowanym rejestrze, preferowane GitHub Issues.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 83
- **Status:** Zatwierdzona

### D-030 – decyzja 84: Blog
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Blog
- **Opis:** Bez wyszukiwarki bloga w pierwszej wersji.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 84
- **Status:** Zatwierdzona

### D-031 – decyzja 85: Blog
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Blog
- **Opis:** Bez sekcji powiązanych artykułów.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 85
- **Status:** Zatwierdzona

### D-032 – decyzja 86: Usługi
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Usługi
- **Opis:** Bez sekcji Poznaj pozostałe usługi na końcu podstron usług.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 86
- **Status:** Zatwierdzona

### D-033 – decyzja 87: Nawigacja
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Nawigacja
- **Opis:** Bez przycisku Powrót na górę.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 87
- **Status:** Zatwierdzona

### D-034 – decyzja 88: Blog
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Blog
- **Opis:** Bez przycisków udostępniania artykułów.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 88
- **Status:** Zatwierdzona

### D-035 – decyzja 89: Nawigacja
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Nawigacja
- **Opis:** Wyróżniony przycisk Umów wizytę w sticky header desktop; prowadzi do Kontaktu.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 89
- **Status:** Zatwierdzona

### D-036 – decyzja 90: Kontakt
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Kontakt
- **Opis:** Telefon jako link tel: na urządzeniach mobilnych; na desktopie numer wyświetlany jako zwykły tekst. Doprecyzowuje wcześniejszą ogólną decyzję 16.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 90
- **Status:** Zatwierdzona

### D-037 – decyzja 91: Kontakt
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Kontakt
- **Opis:** Przycisk Wyznacz trasę obok mapy, otwiera Google Maps do gabinetu.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 91
- **Status:** Zatwierdzona

### D-038 – decyzja 92: Kontakt
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Kontakt
- **Opis:** Godziny przyjęć tylko na stronie Kontakt, nie w stopce.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 92
- **Status:** Zatwierdzona

### D-039 – decyzja 93: Formularz
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Formularz
- **Opis:** Po wysłaniu komunikat sukcesu na tej samej stronie, bez przekierowania.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 93
- **Status:** Zatwierdzona

### D-040 – decyzja 94: Nawigacja
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Nawigacja
- **Opis:** Dyskretnie wyróżniać aktywną pozycję menu, także mobilnie.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 94
- **Status:** Zatwierdzona

### D-041 – decyzja 95: Nawigacja
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Nawigacja
- **Opis:** Mobilne Usługi rozwijają siedem usług; osobny link do indeksu.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 95
- **Status:** Zatwierdzona

### D-042 – decyzja 96: Dostępność
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Dostępność
- **Opis:** Bez osobnego linku Przejdź do treści; zachować pozostałe wymagania WCAG i obsługę klawiaturą. Ryzyko niespełnienia kryterium 2.4.1 WCAG wymaga weryfikacji i rozstrzygnięcia przed deklarowaniem zgodności.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 96
- **Status:** Zastąpiona przez D-127

### D-043 – decyzja 97: Nawigacja
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Nawigacja
- **Opis:** Mobilne menu zamyka się po wyborze linku, Escape lub kliknięciu poza nim.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 97
- **Status:** Zatwierdzona

### D-044 – decyzja 98: 404
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** 404
- **Opis:** Przyjazna strona 404 PL/EN z linkiem do homepage i poprawnym kodem HTTP 404.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 98
- **Status:** Zatwierdzona

### D-045 – decyzja 99: SEO
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** SEO
- **Opis:** Automatyczna sitemap.xml z PL/EN, bez tras testowych.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 99
- **Status:** Zatwierdzona

### D-046 – decyzja 100: Domeny
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Domeny
- **Opis:** 301 z drkasiadent.pl na https://www.kasiadent.pl i wymuszanie HTTPS.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 100
- **Status:** Zatwierdzona

### D-047 – decyzja 101: SEO
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** SEO
- **Opis:** Metadane Open Graph z zatwierdzoną grafiką podglądu.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 101
- **Status:** Zatwierdzona

### D-048 – decyzja 102: SEO
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** SEO
- **Opis:** Przed publikacją sprawdzić canonical, hreflang, robots.txt, sitemap.xml; zgłosić do Search Console.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 102
- **Status:** Zatwierdzona

### D-049 – decyzja 103: CI
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** CI
- **Opis:** Każdy PR: automatyczna kontrola linków, podstawowej poprawności HTML i kompilacji/testów projektu; dla statycznego HTML bez builda nie narzucać nowego frameworka.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 103
- **Status:** Zatwierdzona

### D-050 – decyzja 104: Formularz
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Formularz
- **Opis:** Obowiązkowe: imię, e-mail, telefon i wiadomość. Zastępuje opcjonalność telefonu z decyzji 72.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 104
- **Status:** Zatwierdzona

### D-051 – decyzja 105: Prywatność
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Prywatność
- **Opis:** Obowiązkowe zaznaczenie pola akceptacji polityki prywatności przed wysłaniem; bez zgody marketingowej. Ostateczne brzmienie i podstawa prawna wymagają kontroli prawnej.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 105
- **Status:** Zastąpiona przez D-212

### D-052 – decyzja 106: Formularz
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Formularz
- **Opis:** Wiadomości na drkasiadent@gmail.com; Reply-To ustawiony na adres pacjenta.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 106
- **Status:** Zatwierdzona

### D-053 – decyzja 107: Formularz
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Formularz
- **Opis:** Bez załączników i zdjęć.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 107
- **Status:** Zatwierdzona

### D-054 – decyzja 108: Formularz
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Formularz
- **Opis:** Przy błędzie czytelny komunikat, ponowna próba oraz telefon i e-mail gabinetu.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 108
- **Status:** Zatwierdzona

### D-055 – decyzja 109: Antyspam
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Antyspam
- **Opis:** Dyskretny Cloudflare Turnstile, bez widocznego wyzwania w typowych przypadkach.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 109
- **Status:** Zastąpiona przez D-215

### D-056 – decyzja 110: Testy
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Testy
- **Opis:** Środowisko /test/ chronione hasłem serwera oraz noindex, wykluczone z sitemap.xml.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 110
- **Status:** Zatwierdzona

### D-057 – decyzja 111: Prywatność
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Prywatność
- **Opis:** Nie przechowywać treści wiadomości w bazie/na serwerze strony; przesyłanie do usługi pocztowej po weryfikacji RODO.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 111
- **Status:** Zatwierdzona

### D-058 – decyzja 112: Bezpieczeństwo
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Bezpieczeństwo
- **Opis:** Logi błędów technicznych bez treści formularzy i zbędnych danych osobowych.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 112
- **Status:** Zatwierdzona

### D-059 – decyzja 113: Bezpieczeństwo
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Bezpieczeństwo
- **Opis:** Dostęp administracyjny tylko dla upoważnionych osób, z 2FA tam, gdzie dostępne.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 113
- **Status:** Zatwierdzona

### D-060 – decyzja 114: Testy
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Testy
- **Opis:** Automatyczna kontrola linków zewnętrznych, ręczna weryfikacja przypadków blokowanych.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 114
- **Status:** Zatwierdzona

### D-061 – decyzja 115: Obrazy
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Obrazy
- **Opis:** Dopasowane rozmiary, kompresja, priorytet ładowania Hero.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 115
- **Status:** Zatwierdzona

### D-062 – decyzja 116: Typografia
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Typografia
- **Opis:** Fonty lokalnie hostowane, wyłącznie przy odpowiedniej licencji.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 116
- **Status:** Zatwierdzona

### D-063 – decyzja 117: Bezpieczeństwo
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Bezpieczeństwo
- **Opis:** Nagłówki HTTP: m.in. CSP, HSTS, ochrona przed osadzaniem, po testach integracji.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 117
- **Status:** Zatwierdzona

### D-064 – decyzja 118: Dokumentacja
- **Data rejestracji:** 2026-11-15 (data decyzji nieustalona osobno)
- **Obszar:** Dokumentacja
- **Opis:** Jeden aktualny dokument wdrożeniowy dla Claude Code: decyzje, mapa URL, testy i kryteria odbioru, z odsyłaczami do źródeł prawdy.
- **Uzasadnienie:** wybór właściciela po przedstawieniu wariantów.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 118
- **Status:** Zatwierdzona


## Decyzje z konsultacji projektu — numery rozmowy 119–191

Data rejestracji: 2026-11-15. Zatwierdzone przez właściciela w rozmowie. Każda pozycja poniżej jest osobnym wpisem o statusie **Zatwierdzona**; identyfikator rejestru D-065–D-137 odpowiada numerowi rozmowy 119–191. Późniejsze decyzje mają pierwszeństwo w zakresie wyraźnie wskazanych zmian.

### D-065 – decyzja 119: Układ
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Układ
- **Opis:** Czytelna maksymalna szerokość tekstu na dużych ekranach; Hero na pełną szerokość.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 119
- **Status:** Zatwierdzona

### D-066 – decyzja 120: Mobile
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Mobile
- **Opis:** Kompaktowy sticky header ok. 64 px: logo po lewej, hamburger po prawej; dolny CTA.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 120
- **Status:** Zatwierdzona

### D-067 – decyzja 121: Obrazy
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Obrazy
- **Opis:** Osobne kadrowanie zdjęć na urządzenia mobilne.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 121
- **Status:** Zatwierdzona

### D-068 – decyzja 122: Animacje
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Animacje
- **Opis:** Subtelne animacje wejścia podczas przewijania; bez paralaksy; respektować reduced motion.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 122
- **Status:** Zatwierdzona

### D-069 – decyzja 123: Dostępność
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Dostępność
- **Opis:** Odpowiednio duże cele dotykowe i odstępy na telefonach.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 123
- **Status:** Zatwierdzona

### D-070 – decyzja 124: Języki
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Języki
- **Opis:** Przełącznik PL/EN przez adres URL; bez zapamiętywania preferencji i automatycznego przekierowania.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 124
- **Status:** Zatwierdzona

### D-071 – decyzja 125: Formularz
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Formularz
- **Opis:** Etykiety, błędy walidacji i komunikaty sukcesu w obu językach.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 125
- **Status:** Zatwierdzona

### D-072 – decyzja 126: Publikacja
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Publikacja
- **Opis:** Nową podstronę publikować dopiero po zatwierdzeniu wersji PL i EN.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 126
- **Status:** Zatwierdzona

### D-073 – decyzja 127: SEO
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** SEO
- **Opis:** Unikalne meta title i description dla każdej podstrony PL/EN; osobna akceptacja.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 127
- **Status:** Zatwierdzona

### D-074 – decyzja 128: Blog
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Blog
- **Opis:** BlogPosting z autorem dr KASIA DENT i rzeczywistymi datami w metadanych; dat nie wyświetlać. Artykuły kolejno: „Jak prawidłowo myć zęby?” 2026-11-15; „Leczenie kanałowe – czego się spodziewać?” 2026-11-20; „Licówki porcelanowe czy kompozytowe?” 2026-11-25. Nie oznaczać przyszłego artykułu jako już opublikowanego przed faktyczną publikacją.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 128
- **Status:** Zatwierdzona

### D-075 – decyzja 129: Wdrożenie
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Wdrożenie
- **Opis:** Merge do main nie uruchamia automatycznie produkcji; wymagana osobna zgoda na deployment.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 129
- **Status:** Zatwierdzona

### D-076 – decyzja 130: Testy
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Testy
- **Opis:** Po zatwierdzonym merge osobne wdrożenie do chronionego hasłem /test/ do przeglądu, nie automatyczne.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 130
- **Status:** Zatwierdzona

### D-077 – decyzja 131: Formularz
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Formularz
- **Opis:** Przed startem rzeczywisty test dostarczenia wiadomości e-mail end-to-end.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 131
- **Status:** Zatwierdzona

### D-078 – decyzja 132: Bezpieczeństwo
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Bezpieczeństwo
- **Opis:** Sekrety poza repozytorium: konfiguracja hostingu lub GitHub Secrets.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 132
- **Status:** Zatwierdzona

### D-079 – decyzja 133: Dokumentacja
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Dokumentacja
- **Opis:** Krótki podręcznik utrzymania: treści, artykuły, testy, deployment i rollback.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 133
- **Status:** Zatwierdzona

### D-080 – decyzja 134: Formularz
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Formularz
- **Opis:** Komunikat sukcesu na stronie; bez automatycznego maila potwierdzającego do pacjenta.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 134
- **Status:** Zatwierdzona

### D-081 – decyzja 135: Kontakt
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Kontakt
- **Opis:** Bez automatycznej odpowiedzi poza godzinami pracy.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 135
- **Status:** Zatwierdzona

### D-082 – decyzja 136: Formularz
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Formularz
- **Opis:** Zablokować przycisk wysyłania na czas oczekiwania na odpowiedź serwera.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 136
- **Status:** Zatwierdzona

### D-083 – decyzja 137: Dostępność
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Dostępność
- **Opis:** Dostępne błędy walidacji przy odpowiednich polach.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 137
- **Status:** Zatwierdzona

### D-084 – decyzja 138: Kontakt
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Kontakt
- **Opis:** Publicznie pokazać e-mail gabinetu i zastosować standardowe zabezpieczenia antyspamowe.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 138
- **Status:** Zatwierdzona

### D-085 – decyzja 139: SEO
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** SEO
- **Opis:** Dane strukturalne Service dla siedmiu usług, zgodnie z faktyczną ofertą.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 139
- **Status:** Zatwierdzona

### D-086 – decyzja 140: SEO
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** SEO
- **Opis:** FAQ dla pacjentów; FAQPage tylko jeśli dopuszczają to aktualne wytyczne Google.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 140
- **Status:** Zatwierdzona

### D-087 – decyzja 141: Testy
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Testy
- **Opis:** Na /test/ dodatkowo X-Robots-Tag, jeśli hosting obsługuje; niezależnie hasło i noindex.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 141
- **Status:** Zatwierdzona

### D-088 – decyzja 142: SEO
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** SEO
- **Opis:** Przy zmianie sluga przekierowanie 301 oraz aktualizacja linków, sitemap i canonical.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 142
- **Status:** Zatwierdzona

### D-089 – decyzja 143: Obrazy
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Obrazy
- **Opis:** Opisowe nazwy plików i teksty alt adekwatne do funkcji obrazu.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 143
- **Status:** Zatwierdzona

### D-090 – decyzja 144: Blog
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Blog
- **Opis:** Nowe artykuły jako pliki repozytorium przez Claude Code i zatwierdzony PR; bez CMS na start.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 144
- **Status:** Zatwierdzona

### D-091 – decyzja 145: Cennik
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Cennik
- **Opis:** Aktualizacje cennika przez GitHub PR i akceptację; bez CMS.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 145
- **Status:** Zatwierdzona

### D-092 – decyzja 146: Proces
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Proces
- **Opis:** GitHub i Pull Requesty jako historia zmian; bez osobnego dziennika administracyjnego.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 146
- **Status:** Zatwierdzona

### D-093 – decyzja 147: Monitoring
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Monitoring
- **Opis:** Na start testy i uptime; zewnętrzny monitoring błędów przeglądarki dopiero po uzasadnieniu i analizie prywatności.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 147
- **Status:** Zatwierdzona

### D-094 – decyzja 148: Utrzymanie
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Utrzymanie
- **Opis:** Po 14 dniach wzmożonego monitoringu testy przy zmianach i przegląd techniczny kwartalnie.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 148
- **Status:** Zatwierdzona

### D-095 – decyzja 149: Kontakt
- **Data rejestracji:** 2026-11-15
- **Wariant:** B
- **Obszar:** Kontakt
- **Opis:** Nie dodawać osobnej informacji, że formularz nie służy do pilnych przypadków.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 149
- **Status:** Zatwierdzona

### D-096 – decyzja 150: Kontakt
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Kontakt
- **Opis:** Nie obiecywać konkretnego czasu odpowiedzi na wiadomość.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 150
- **Status:** Zatwierdzona

### D-097 – decyzja 151: Kontakt
- **Data rejestracji:** 2026-11-15
- **Wariant:** B
- **Obszar:** Kontakt
- **Opis:** W PL telefon bez prefiksu +48; w EN z prefiksem +48.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 151
- **Status:** Zatwierdzona

### D-098 – decyzja 152: Formularz
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Formularz
- **Opis:** Po błędzie wysyłki zachować wpisane dane w bieżącym formularzu, bez trwałego zapisu w przeglądarce.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 152
- **Status:** Zatwierdzona

### D-099 – decyzja 153: Formularz
- **Data rejestracji:** 2026-11-15
- **Wariant:** B
- **Obszar:** Formularz
- **Opis:** Bez ostrzeżenia przy opuszczaniu strony z niewysłaną wiadomością.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 153
- **Status:** Zatwierdzona

### D-100 – decyzja 154: Obrazy
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Obrazy
- **Opis:** Neutralne, estetyczne zdjęcia bez drastycznych ujęć medycznych.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 154
- **Status:** Zatwierdzona

### D-101 – decyzja 155: Obrazy
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Obrazy
- **Opis:** Nie przedstawiać wygenerowanych zdjęć jako autentycznych zdjęć gabinetu; ilustracje lub neutralne obrazy.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 155
- **Status:** Zatwierdzona

### D-102 – decyzja 156: Logo
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Logo
- **Opis:** Na mobile zatwierdzone logo, skalowane proporcjonalnie, bez zmiany układu.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 156
- **Status:** Zatwierdzona

### D-103 – decyzja 157: Logo
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Logo
- **Opis:** Favicon z zatwierdzonego symbolu zęba bez pełnego napisu; projekt do akceptacji.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 157
- **Status:** Zatwierdzona

### D-104 – decyzja 158: Wygląd
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Wygląd
- **Opis:** Na start tylko jasny wariant strony, bez automatycznego dark mode.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 158
- **Status:** Zatwierdzona

### D-105 – decyzja 159: Mapa
- **Data rejestracji:** 2026-11-15
- **Wariant:** B
- **Obszar:** Mapa
- **Opis:** Interaktywna mapa Google ładowana bezpośrednio na Kontakcie, pod warunkiem zgodności z prywatnością i przepisami.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 159
- **Status:** Zatwierdzona

### D-106 – decyzja 160: Technologia
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Technologia
- **Opis:** Ograniczyć zewnętrzne skrypty, fonty i biblioteki do minimum.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 160
- **Status:** Zatwierdzona

### D-107 – decyzja 161: Backup
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Backup
- **Opis:** Ustalić harmonogram i retencję kopii hostingu oraz przetestować możliwość odtworzenia.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 161
- **Status:** Zatwierdzona

### D-108 – decyzja 162: Dane gabinetu
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Dane gabinetu
- **Opis:** Adres, telefon, e-mail i godziny utrzymywać w jednym źródle konfiguracji, bez zmiany zatwierdzonej technologii.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 162
- **Status:** Zatwierdzona

### D-109 – decyzja 163: Dokumentacja
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Dokumentacja
- **Opis:** Zatwierdzone decyzje w oficjalnym rejestrze GitHub; zachować historię i oznaczać zastąpione.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 163
- **Status:** Zatwierdzona

### D-110 – decyzja 164: Dostępność
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Dostępność
- **Opis:** Czytelność przy powiększeniu tekstu do 200% i widoku do 400%, bez utraty funkcji.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 164
- **Status:** Zatwierdzona

### D-111 – decyzja 165: Nawigacja
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Nawigacja
- **Opis:** Sticky header stale widoczny również podczas przewijania w dół.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 165
- **Status:** Zatwierdzona

### D-112 – decyzja 166: Nawigacja
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Nawigacja
- **Opis:** Logo w nagłówku prowadzi do strony głównej aktualnego języka.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 166
- **Status:** Zatwierdzona

### D-113 – decyzja 167: Usługi
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Usługi
- **Opis:** Naturalne przewijanie długich podstron; bez dodatkowego spisu treści na początku.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 167
- **Status:** Zatwierdzona

### D-114 – decyzja 168: Mobile
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Mobile
- **Opis:** Dolny CTA Umów wizytę stale widoczny przy przewijaniu; nie może zasłaniać treści ani formularza.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 168
- **Status:** Zatwierdzona

### D-115 – decyzja 169: Kontakt
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Kontakt
- **Opis:** Kolejność: telefon i adres, godziny, mapa, formularz.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 169
- **Status:** Zatwierdzona

### D-116 – decyzja 170: Formularz
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Formularz
- **Opis:** Telefon: dopuszczać odstępy, +48 i poprawne numery zagraniczne; bez nadmiernie restrykcyjnej walidacji.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 170
- **Status:** Zatwierdzona

### D-117 – decyzja 171: Formularz
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Formularz
- **Opis:** Sprawdzać format e-mail bez przesadnych restrykcji i bez pola powtórzenia adresu.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 171
- **Status:** Zatwierdzona

### D-118 – decyzja 172: Formularz
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Formularz
- **Opis:** Rozsądny limit wiadomości, np. 2000 znaków, z jasnym komunikatem.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 172
- **Status:** Zatwierdzona

### D-119 – decyzja 173: Mapa
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Mapa
- **Opis:** Wyznacz trasę otwiera Google Maps w nowej karcie, z gabinetem jako celem.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 173
- **Status:** Zatwierdzona

### D-120 – decyzja 174: Odbiór
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Odbiór
- **Opis:** Przed publikacją zatwierdzenie widoku desktop i mobile w obu językach.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 174
- **Status:** Zatwierdzona

### D-121 – decyzja 175: Testy
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Testy
- **Opis:** Rzeczywista wysyłka formularza na komputerze i telefonie, w PL i EN.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 175
- **Status:** Zatwierdzona

### D-122 – decyzja 176: Testy
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Testy
- **Opis:** Sprawdzić linki wewnętrzne, zewnętrzne, przełącznik języka i przekierowania; błędy krytyczne blokują publikację.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 176
- **Status:** Zatwierdzona

### D-123 – decyzja 177: Obrazy
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Obrazy
- **Opis:** Każde nowe zdjęcie i grafika, także AI, wymagają akceptacji właściciela.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 177
- **Status:** Zatwierdzona

### D-124 – decyzja 178: Publikacja
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Publikacja
- **Opis:** Raport gotowości po odbiorze /test/; produkcja dopiero po jednoznacznej zgodzie.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 178
- **Status:** Zatwierdzona

### D-125 – decyzja 179: Technologia
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Technologia
- **Opis:** Pozostaje HTML/CSS/JS bez frameworka; Claude Code ma przygotować plan implementacji.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 179
- **Status:** Zatwierdzona

### D-126 – decyzja 180: Proces
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Proces
- **Opis:** Implementacja etapami i osobnymi PR: wspólny układ i homepage PL/EN, potem reszta, integracje, testy i publikacja. Przed implementacją obowiązkowo trzy koncepcje Claude Design i akceptacja kierunku.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 180
- **Status:** Zatwierdzona

### D-127 – decyzja 181: Dostępność
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Dostępność
- **Opis:** Dopuszczony dyskretny link Przejdź do treści, widoczny przy nawigacji klawiaturą, jeśli potrzebny do WCAG; zastępuje wcześniejszy zakaz z decyzji 96.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 181
- **Status:** Zatwierdzona

### D-128 – decyzja 182: Strategia usług
- **Data rejestracji:** 2026-11-15
- **Wariant:** B
- **Obszar:** Strategia usług
- **Opis:** Wszystkie siedem usług przedstawiać z równym priorytetem.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 182
- **Status:** Zatwierdzona

### D-129 – decyzja 183: SEO lokalne
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** SEO lokalne
- **Opis:** Jedna silna strona gabinetu w Redzie; naturalne odniesienia do Rumi, Wejherowa i okolic; bez sztucznych podstron lokalnych.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 183
- **Status:** Zatwierdzona

### D-130 – decyzja 184: Wizytówka Google
- **Data rejestracji:** 2026-11-15
- **Wariant:** B
- **Obszar:** Wizytówka Google
- **Opis:** Najpierw uruchomienie strony, rozwój Google Business Profile później; zastępuje wcześniejszy wymóg z decyzji 63 utworzenia wizytówki przed startem.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 184
- **Status:** Zatwierdzona

### D-131 – decyzja 185: Blog
- **Data rejestracji:** 2026-11-15
- **Wariant:** B
- **Obszar:** Blog
- **Opis:** Regularnie publikować artykuły również z myślą o wzroście ruchu organicznego; nadal obowiązuje akceptacja PL/EN i weryfikacja medyczna.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 185
- **Status:** Zatwierdzona

### D-132 – decyzja 186: Analityka
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Analityka
- **Opis:** Na start Google Search Console, GA4 odłożone.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 186
- **Status:** Zatwierdzona

### D-133 – decyzja 187: Claude Design
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Claude Design
- **Opis:** Trzy wyraźnie różne koncepcje, każda zgodna z zatwierdzonym logo, kolorami, treściami i wymaganiami.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 187
- **Status:** Zatwierdzona

### D-134 – decyzja 188: Claude Design
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Claude Design
- **Opis:** Trzy rzeczywiste szkice strony głównej: desktop i mobile dla każdej koncepcji.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 188
- **Status:** Zatwierdzona

### D-135 – decyzja 189: Claude Design
- **Data rejestracji:** 2026-11-15
- **Wariant:** B
- **Obszar:** Claude Design
- **Opis:** Na początek wyłącznie homepage; podstrony usług projektować po wyborze kierunku.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 189
- **Status:** Zatwierdzona

### D-136 – decyzja 190: Claude Design
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Claude Design
- **Opis:** Wykorzystać UI/UX Pro Max i inne dostępne sprawdzone skille jako rekomendacje, bez samodzielnego zmieniania zatwierdzonych decyzji.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 190
- **Status:** Zatwierdzona

### D-137 – decyzja 191: Claude Design
- **Data rejestracji:** 2026-11-15
- **Wariant:** A
- **Obszar:** Claude Design
- **Opis:** Porównać trzy projekty pod kątem estetyki, czytelności, wiarygodności, mobile i zgodności; właściciel może wybrać jeden lub połączyć elementy kilku.
- **Źródło:** własna decyzja właściciela, rozmowa projektowa nr 191
- **Status:** Zatwierdzona

## Decyzje po wyborze kierunku wizualnego

### D-138 – Prototyp D jako docelowy projekt graficzny strony głównej
- **Data:** 2026-11-22
- **Obszar:** wygląd
- **Opis:** Lokalny prototyp D (baza: prototyp C „Granat redakcyjny premium”) jest docelowym projektem graficznym strony głównej dr KASIA DENT. Ostatecznie zaakceptowane są wszystkie wymagania C1–C7 z `docs/PROTOTYPE_D_SPEC.md` (C1 zdjęcie hero, C2 nawigacja desktop, C3 stopka w układzie A i kolorach C z białym paskiem copyright, C4 kadrowanie hero W3 na telefonie, C5 usługi L4 z hoverem H2, kafelkiem konsultacji K1 i wariantem C oznaczenia klikalności, C6 sekcja „Dlaczego…” L6 z tekstem T2, C7 hamburger przechodzący w ×) oraz późniejsze poprawki mobilne: wewnętrzny odstęp 24 px z lewej i prawej w kafelkach usług dla szerokości do 639 px włącznie (jednakowo w spoczynku, przy hover i fokusie) oraz kreski hamburgera 2,5 / 2,0 / 2,5 px o równej długości, kwadratowych zakończeniach i kolorze #113269. Wdrożenie zachowuje zatwierdzony wygląd; nie oznacza zgody na publikację, merge kodu ani deployment.
- **Uzasadnienie:** Zakończenie etapu porównania koncepcji (D-134–D-137) i analiz C1–C7; wybór kierunku przed implementacją HTML/CSS/JS (D-126).
- **Źródło:** własna decyzja właściciela
- **Status:** Zatwierdzona; częściowo zastąpiona przez D-234 w zakresie wyglądu hamburgera i krzyżyka (specyfikacja C7); pozostałe ustalenia C7 bez zmian; w zakresie pliku fotografii hero (C1, C4) częściowo zastąpiona przez D-257

### D-139 – decyzje 192–198: hosting i poczta (zakres udokumentowany)
- **Data rejestracji:** 2026-11-22
- **Obszar:** technologia / proces
- **Opis:** Decyzje rozmowy nr 192–198 zostały zatwierdzone przez właściciela wcześniej (najpóźniej 2026-11-15), ale nie trafiły do rejestru. W repozytorium udokumentowany jest wyłącznie ich łączny zakres (`docs/SEO.md`, aktualizacja spójności z 15.11.2026): hosting Hostido lub porównywalny dostawca do wyboru, **bez wyboru konkretnego hostingu**; publiczny adres e-mail `drkasiadent@gmail.com`. Szczegółowe brzmienie poszczególnych decyzji 192–198 nie jest dostępne w repozytorium; jeśli właściciel je przekaże, zostaną dopisane jako kolejne wpisy bez zmiany niniejszego.
- **Uzasadnienie:** Uzupełnienie rejestru o decyzje przywołane w `docs/SEO.md`, bez dopowiadania treści, której nie ma w dokumentacji.
- **Źródło:** własna decyzja właściciela; zapis w `docs/SEO.md`
- **Status:** Zatwierdzona

### D-140 – Hosting, lokalny test adresów URL i zdjęcie hero
- **Data:** 2026-11-22
- **Obszar:** proces / technologia
- **Opis:** (1) Hosting nie jest na razie kupowany; środowisko testowe `/test/` z hasłem zostanie przygotowane po wyborze hostingu i nie blokuje lokalnych prac nad stroną. (2) Strategia adresów URL (konwencja z `docs/SEO.md`: bez `.html` i bez końcowego ukośnika) zostanie przeanalizowana i przetestowana lokalnie przed implementacją i przed wyborem ostatecznej konfiguracji, bez instalowania Docker Desktop; instalacja nowego oprogramowania wymaga wcześniejszej propozycji i akceptacji właściciela (zaakceptowano przenośne narzędzia lokalne poza repozytorium: Apache, Node.js z Lighthouse i axe-core, walidator HTML, fonttools do WOFF2 — po sprawdzeniu wersji i zależności). (3) Zdjęcie hero nie trafia do repozytorium bez osobnej zgody właściciela, do czasu ustalenia jego pochodzenia i warunków wykorzystania; bez nieuzgodnionych zmian w `.gitignore`.
- **Uzasadnienie:** Ustalenia właściciela do skorygowanego planu wdrożenia prototypu D (D-138).
- **Źródło:** własna decyzja właściciela
- **Status:** Zatwierdzona

### D-141 – Treści EN strony głównej, etykiety interfejsu PL/EN i metadane strony głównej
- **Data:** 2026-11-22
- **Obszar:** treść
- **Opis:** (1) Zatwierdzone treści EN strony głównej odpowiadające zmianom z prototypu D: kafelek konsultacji („Not sure where to start?” / „Start with a consultation – we will assess your dental health and recommend the next steps.” / przycisk „Book a consultation” do `/en/contact`) oraz cztery argumenty sekcji „Why do patients choose dr KASIA DENT?” w wersji T2 (bez myślników, opis od wielkiej litery), z czwartym argumentem „View our price list and book a consultation.”, w którym „price list” prowadzi do `/en/pricing`; zapis w `content/strona-glowna_en.md`. (2) Zatwierdzone etykiety interfejsu PL/EN zapisane w `docs/UI_LABELS_PL_EN.md`; na kafelkach usług EN „Learn more”, a przycisk sekcji pierwszej wizyty pozostaje „Find out more”. (3) Zatwierdzone meta title i meta description strony głównej PL i EN, zapisane w nagłówkach YAML (`slug`, `meta_title`, `meta_description`) plików `content/strona-glowna_pl.md` i `content/strona-glowna_en.md`; Open Graph korzysta z tych samych tekstów, obraz OG wymaga osobnej akceptacji.
- **Uzasadnienie:** Uzupełnienie wersji EN i metadanych przed wdrożeniem strony głównej PL/EN (D-138; zasada jednoczesnego startu PL/EN).
- **Źródło:** własna decyzja właściciela
- **Status:** Zatwierdzona

### D-142 – Strategia adresów URL: wariant A
- **Data:** 2026-11-22
- **Obszar:** architektura
- **Opis:** Strony zapisywane jako pliki `nazwa.html` (np. `kontakt.html`, `uslugi/protetyka.html`, `en/contact.html`; strony główne `index.html` i `en/index.html`) i serwowane przez reguły `.htaccess` pod adresami kanonicznymi bez rozszerzenia `.html` i bez końcowego ukośnika, z wyjątkiem `/` i `/en/`. Warianty adresów (z `.html`, z końcowym ukośnikiem, `index.html`, `/en`) przekierowywane 301 jednym skokiem na adres kanoniczny; nieznane adresy zwracają 404. Linki wewnętrzne względne (linki do adresów bez ukośnika budowane przez katalog nadrzędny, np. `../uslugi`), tak aby te same pliki działały w katalogu głównym i w wersji testowej `/test/`; `canonical`, `hreflang` i `og:url` pozostają adresami bezwzględnymi `https://www.kasiadent.pl/…`. Strategia przetestowana lokalnie na Apache 2.4.71 (86 kontroli bez błędów); po wyborze hostingu wymagane są ponowne testy.
- **Uzasadnienie:** Wynik lokalnego testu wariantów (D-140 pkt 2) i konwencja adresów z `docs/SEO.md` (pkt 3.2).
- **Źródło:** własna decyzja właściciela
- **Status:** Zatwierdzona

## Decyzje etapu P1 – projekt podstron usług

### D-143 – Podstrona usługi „Endodoncja mikroskopowa”: hero, blok wprowadzenia i układ desktopu (szkic A2.4)
- **Data:** 2026-11-24
- **Obszar:** wygląd
- **Opis:** Po ocenie lokalnych szkiców etapu P1 (A1, A2, A2.1–A2.3): (1) Szkic A2 z hero o wysokości 320 px jest bazą dalszego projektowania podstron usług. (2) Hero podstrony „Endodoncja mikroskopowa”: fotografia mikroskopu stomatologicznego z wariantu A2.3 (`kasiadent-prototypy/hero/hero-mikroskop.png`, poza repozytorium) i wysokość 320 px na desktopie; bez zmian pozostają kadrowanie, granatowy gradient, typografia, położenie tytułu i dekoracyjna kreska z A2.3 oraz okruszki nawigacyjne pod hero. (3) Każda z siedmiu podstron usług otrzyma własną, indywidualnie dobraną fotografię hero; fotografie mają docelowo tworzyć spójną wizualnie serię przy wspólnym szablonie hero. Fotografii i szkiców pozostałych sześciu usług jeszcze się nie przygotowuje. (4) Blok wprowadzenia: kolor tła `#DCE7F7` (soft blue z A2.1) i rozmieszczenie tekstu z pierwotnego A2 – prostokątny blok o pełnej szerokości, oba akapity jeden pod drugim, lewa krawędź tekstu wyrównana z lewą krawędzią kolumny tekstowej kolejnych sekcji (wspólna pionowa oś), tekst wyrównany do lewej bez rozciągania odstępów między słowami, czytelna szerokość ok. 65–80 znaków w wierszu; pusta przestrzeń po lewej stronie bloku jest zamierzona; zatwierdzona treść, typografia i wyróżnienia bez zmian; bez zdjęć, ikon, nagłówków, pionowych linii i innych dekoracji. Rozmieszczenie tekstu z A2.1–A2.3 nie zostało wybrane. (5) Pozostałe elementy desktopu zaakceptowane w obecnym układzie: nagłówki sekcji po lewej i treść po prawej, dotychczasowa typografia, numerowane etapy leczenia 01–05, poziome separatory, odstępy między sekcjami, nawigacja i stopka; dodatkowe zmiany estetyczne tych elementów wymagają zgody właściciela. (6) Scalony wariant desktopu jest przygotowywany jako szkic A2.4; jego wersja responsywna (mobilna) pozostaje do oceny właściciela, a etap P1 nie jest zakończony.
- **Uzasadnienie:** Wybór właściciela po ocenie szkiców A2.1–A2.3 (etap P1 projektowania podstron); scalenie najlepszych elementów trzech wariantów.
- **Źródło:** własna decyzja właściciela
- **Status:** Zatwierdzona

### D-144 – Akceptacja szkicu A2.4 i poprawki techniczne etapu P1 (WCAG 2.4.11, twarde spacje, WebKit, fonty)
- **Data:** 2026-11-25
- **Obszar:** wygląd / funkcjonalność / proces
- **Opis:** (1) Zatwierdzony wygląd desktopu i wersji mobilnej szkicu A2.4 podstrony „Endodoncja mikroskopowa” (uzupełnia D-143); bez zmian pozostają fotografia mikroskopu, gradient, kolor tła wprowadzenia `#DCE7F7`, typografia, układ treści i odstępy; bez dodatkowych zmian wizualnych. (2) Pozycja „Usługi” w menu jest wyróżniona na wszystkich siedmiu podstronach usług (otwarta decyzja nr 6 raportu P1). (3) Zgoda na naprawę problemu WCAG 2.4.11 – zasłaniania aktywnego elementu przez dolny pasek „Umów wizytę” podczas nawigacji klawiaturą – w A2.4 i w zatwierdzonym prototypie D (uzupełnia D-138), z zachowaniem wyglądu, położenia i działania paska, możliwie prostym i wspólnym rozwiązaniem, z testami Tab i Shift+Tab oraz testami regresji D i A2.4. Zgoda na modyfikację D obejmuje wyłącznie tę poprawkę oraz poprawkę typograficzną z pkt 4. (4) Wspólna zasada typograficzna całej witryny: w polskich tekstach pojedyncze litery „a”, „i”, „o”, „u”, „w”, „z” łączy się twardą spacją z następnym wyrazem, aby nie zostawały na końcu wiersza. Zasadę stosuje się na etapie przygotowania HTML (A2.4, prototyp D i kolejne podstrony), bez zmian zatwierdzonych źródłowych plików Markdown, słów, interpunkcji i treści; nie dotyczy tekstów angielskich. (5) Zgoda na instalację Playwright WebKit i niezbędnych zależności testowych (bez dodawania ich do kodu produkcyjnego witryny) oraz na testy WebKit prototypu D i podstrony A2.4; testy Playwright WebKit nie są równoważne testom na rzeczywistym urządzeniu Apple. (6) Optymalizacja fontów zostaje odłożona na późniejszy etap jako osobne zadanie dla całej witryny; na obecnym etapie bez zmian czcionek, ich wyglądu i sposobu ładowania. (7) Etap P1 pozostaje niezakończony do końcowej akceptacji właściciela; etap P2 i pozostałe sześć podstron usług nie są rozpoczynane.
- **Uzasadnienie:** Decyzje właściciela po ocenie szkicu A2.4 i otwartych kwestii etapu P1.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-145 – Zamykanie etapu P1: okruszki, rezygnacja z bloku CTA, dostępność menu, numer telefonu
- **Data:** 2026-11-25
- **Obszar:** funkcjonalność / treść / proces
- **Opis:** (1) Zaakceptowane poprawki techniczne szkicu A2.4 (D-144) i wyniki dotychczasowych testów. (2) Okruszki nawigacyjne: etykieta ARIA `aria-label="Ścieżka nawigacyjna"` (PL) i `aria-label="Breadcrumb"` (EN), z zachowaniem dotychczasowego wyglądu i działania; zasada obowiązuje również na kolejnych podstronach. (3) Rezygnacja z dodatkowego bloku CTA na końcu podstron usług – nie projektuje się go dla żadnej z siedmiu usług; dostęp do kontaktu i rejestracji zapewniają nawigacja, przycisk „Umów wizytę”, dolny pasek mobilny i stopka. (4) Zgoda na poprawkę dostępności modalnego menu mobilnego: fokus pozostaje wewnątrz otwartego menu, poprawna obsługa Tab i Shift+Tab, zamykanie klawiszem Escape i przywracanie fokusu do elementu otwierającego menu, bez zmian wyglądu i dotychczasowej funkcjonalności. (5) Zgoda na techniczne powiększenie obszaru aktywnego przycisku podmenu zgodnie z WCAG 2.2 AA (kryterium 2.5.8), w miarę możliwości do ok. 44 × 44 px, bez zmiany widocznej ikony, wyglądu, położenia i odstępów nawigacji oraz bez kolizji z sąsiednimi linkami; zmiana wymagająca widocznej zmiany układu wymaga osobnej akceptacji. Zgoda na modyfikację prototypu D obejmuje wyłącznie poprawki z pkt 4 i 5, stosowane spójnie we wszystkich istniejących prototypach korzystających z tej samej nawigacji (PL i EN). (6) Numer telefonu (zgodnie z D-097): PL „505 518 718”, EN „+48 505 518 718”; link telefoniczny w obu wersjach `tel:+48505518718`; zasada dla wszystkich istniejących prototypów i kolejnych podstron; pozostałe dane kontaktowe bez zmian. (7) Optymalizacja fontów pozostaje odłożona na późniejszy etap jako wspólne zadanie dla całej witryny (D-144), bez zmian fontów i sposobu ich ładowania; jako zadanie na później odnotowano też różnicę wyświetlania tytułu A2.4 w WebKit i potrzebę sprawdzenia na rzeczywistym urządzeniu Apple. (8) Decyzje dotyczące nagłówka EN przy 1100–1159 px, hero strony głównej D na tablecie i podmenu bez JavaScriptu pozostają otwarte do czasu oceny przygotowanych materiałów; etap P1 nie jest zamknięty.
- **Uzasadnienie:** Decyzje właściciela dotyczące otwartych kwestii etapu P1.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-146 – Zamknięcie otwartych kwestii etapu P1: nagłówek EN, hero strony głównej na tablecie, podmenu bez JavaScriptu, telefon w Markdown EN
- **Data:** 2026-11-26
- **Obszar:** wygląd / treść / proces
- **Opis:** (1) Nagłówek EN przy 1100–1159 px: zatwierdzone mniejsze odstępy między elementami nagłówka wyłącznie w wersji EN i w tym zakresie szerokości, bez zmiany wielkości logo i czcionek, bez skracania nazw pozycji menu i tekstu przycisku, z zachowaniem odpowiednich obszarów aktywnych, bez przewijania poziomego i ucinania elementów (także z klasycznym paskiem przewijania Windows); wersja PL i pozostałe szerokości bez zmian; rozwiązanie obowiązuje na wszystkich stronach EN ze wspólnym nagłówkiem. (2) Hero strony głównej D: 320–599 px – dotychczasowy układ mobilny bez zmian; 600–1023 px – zdjęcie u góry, płynne przejście w granatowe tło, tekst poniżej (kadr zgodny z zaakceptowaną propozycją, czytelność i ekspozycja twarzy, dotychczasowa treść, typografia, kolorystyka i przycisk CTA); 1024–1179 px – tekst po lewej w węższej kolumnie, fotografia po prawej, z płynnym skalowaniem nagłówka (np. `clamp()`), przy priorytetach: kontrast zgodny z WCAG 2.2 AA, brak nachodzenia tekstu na twarz, czytelność i proporcje typografii, możliwie płynne przejście do układu desktopowego – bez zwiększania nagłówka kosztem kontrastu lub czytelności; od 1180 px – dotychczasowy układ desktopowy bez zmian. Poprawka spójna w wersjach PL i EN strony głównej i ich kopiach roboczych, z uwzględnieniem różnic długości tekstów; bez zmian zatwierdzonych treści, fotografii, fontów, kolorystyki, pozostałych sekcji D i hero A2.4. Zgoda na modyfikację prototypu D obejmuje wyłącznie ten zakres (uzupełnia D-138). (3) Podmenu „Usługi” bez JavaScriptu: obecne rozwiązanie pozostaje bez zmian; wcześniejsze ostrzeżenie testu uznane za fałszywy alarm. (4) Zatwierdzona aktualizacja źródłowych plików Markdown EN do formatu numeru telefonu z D-145 (PL „505 518 718”, EN „+48 505 518 718”, link `tel:+48505518718` w obu wersjach): `kontakt_en.md` (dwa wystąpienia), `pierwsza-wizyta_en.md`, `cennik_en.md` oraz trzy artykuły blogowe EN z uzupełnieniem linków telefonicznych; bez zmian innych treści, tłumaczeń, danych kontaktowych i metadanych; zmiana w osobnym PR, niezależnym od zmian `docs/DECISIONS.md`; commit, push i utworzenie PR dopiero po końcowej akceptacji przygotowanego zakresu. (5) Optymalizacja fontów pozostaje odłożona jako wspólne zadanie dla całej witryny, bez zmian fontów, ich plików i sposobu ładowania; jako zadania na później, nieblokujące zakończenia P1: weryfikacja tytułu A2.4 na rzeczywistym urządzeniu Apple, testy na rzeczywistym iPhonie i w Safari, optymalizacja wydajności ładowania fontów. (6) Zamknięcie decyzji 15 i całego etapu P1 wymaga końcowej akceptacji właściciela; etap P2 i pozostałe sześć podstron usług nie są rozpoczynane.
- **Uzasadnienie:** Decyzje właściciela po konsultacji z ChatGPT i analizie plansz dotyczących decyzji 8 i 9.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-147 – Zakończenie etapu P1, wzorzec podstron usług i zakres PR z telefonem (PL i EN)
- **Data:** 2026-11-26
- **Obszar:** proces / wygląd / treść
- **Opis:** (1) Ostateczna akceptacja etapu P1: końcowy wygląd nagłówka EN, końcowy wygląd hero strony głównej D we wszystkich przedstawionych szerokościach w wersjach PL i EN oraz płynne skalowanie nagłówka hero. Szablon podstrony usług A2.4 jest obowiązującym wzorcem dla etapu P2; zasady zapisano w `docs/WZORZEC_PODSTRON_USLUG.md`. Decyzja 15 raportu P1 zamknięta, etap P1 zakończony; bez kolejnych zmian projektowych w ramach P1. (2) PR A: dokumentacja i decyzje etapu P1 (wpisy D-143–D-147, wzorzec podstron usług, statusy decyzji, zadania odłożone) bez przenoszenia do repozytorium prototypów, plansz, raportu i narzędzi testowych; scalenie wyłącznie za osobną zgodą właściciela. (3) PR B obejmuje pliki Markdown PL i EN: PL – widoczny numer „505 518 718”, w Markdown `[505 518 718](tel:+48505518718)`; EN – widoczny numer „+48 505 518 718”, w Markdown `[+48 505 518 718](tel:+48505518718)`; link `tel:+48505518718` w obu wersjach. Zatwierdzone: wcześniej przygotowana aktualizacja plików EN, uzupełnienie pięciu brakujących linków w plikach PL oraz numer w `metaDescription` pliku `kontakt_en.md` w formacie „+48 505 518 718” jako zwykły tekst, bez linku; bez zmian innych treści i metadanych. PR B jest realizowany po zatwierdzeniu i scaleniu PR A. Decyzja 11 raportu P1 zatwierdzona, oczekuje na realizację w Git. (4) Zadania odłożone, nieblokujące zakończenia P1 ani rozpoczęcia P2: optymalizacja fontów i sposobu ich ładowania; weryfikacja tytułu A2.4 i hero strony głównej D na rzeczywistych urządzeniach Apple; testy na iPhonie i w Safari przed publikacją; kontrast desktopowego hero PL w WebKit jako otwarta kwestia wymagająca weryfikacji (nie potwierdzony problem wyłącznie środowiska testowego); drobne naruszenie wewnętrznego marginesu nagłówka PL w Firefoksie przy 1100 px. (5) Plan etapu P2 (sześć pozostałych podstron usług) zostanie przedstawiony do akceptacji przed rozpoczęciem implementacji.
- **Uzasadnienie:** Ocena końcowych plansz i zakończenie etapu P1.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

## Decyzje etapu P2

### D-148 – Fotografie hero podstron usług: przyporządkowanie, kadrowanie i optymalizacja (etap P2)
- **Data:** 2026-11-27
- **Obszar:** wygląd / materiały graficzne
- **Opis:** (1) Zatwierdzone przyporządkowanie fotografii hero (fotografie przygotowane w Higgsfield, lokalny katalog prototypów `kasiadent-prototypy/hero`): Stomatologia zachowawcza – `zachowawcza-hero.png`; Endodoncja mikroskopowa – `hero-mikroskop.png` (zatwierdzona wcześniej, D-143); Protetyka – `protetyka-konsultacja.png`; Stomatologia estetyczna – `estetyczna-hero.png`; Profilaktyka – `higienizacja-hero.png`; Stomatologia dziecięca – `bear-dziecieca-hero.png`; Diagnostyka RTG – `rtg-hero.png`, zatwierdzona warunkowo do weryfikacji anatomii przez lekarza. (2) Warunkowa akceptacja fotografii RTG nie blokuje wcześniejszych etapów P2; ostateczna akceptacja fotografii przez lekarza jest wymagana przed zamknięciem podstrony „Diagnostyka RTG”. (3) Indywidualne kadrowanie fotografii w CSS i indywidualny dobór gradientu dla każdej usługi przy zachowaniu systemu A2.4 (`docs/WZORZEC_PODSTRON_USLUG.md`). Akceptacja różnic jasności i kolorystyki między fotografiami; granatowy akcent nie jest obowiązkowy w każdej fotografii – spójność wizualną zapewnia wspólny system A2.4. (4) Optymalizacja WebP analogicznie do A2.4, w sześciu szerokościach (640, 960, 1280, 1600, 1920 i 2400 px). (5) Kontrola kontrastu tytułu na fotografii (co najmniej 4,5:1) i widoczności głównego obiektu fotografii przy różnych szerokościach ekranu; testy automatyczne uzupełniane oceną wizualną plansz, szczególnie w zakresie kadrowania i widoczności głównego obiektu. (6) Oryginały PNG pozostają bez zmian; bez generowania nowych fotografii. (7) `hero-zab.png` zachowany jako niewykorzystany materiał, potencjalnie przydatny na blogu.
- **Uzasadnienie:** Inwentaryzacja fotografii hero, zbiorcza plansza z kompletem siedmiu usług i kontrola fotografii stomatologii estetycznej w szablonie A2.4.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-149 – Architektura techniczna etapu P2: struktura katalogów, adresy URL, wspólny arkusz CSS, generator HTML i zabezpieczenia
- **Data:** 2026-11-27
- **Obszar:** architektura / technologia
- **Opis:** (1) **Struktura i adresy.** Podstrony usług w lokalnych prototypach zapisywane jako `podstrony/uslugi/<slug>.html` (PL) i `podstrony/en/services/<slug>.html` (EN). Adresy docelowe zgodne z zatwierdzoną mapą adresów PL i EN (`content/docs/URL_MAP_PL_EN.md`, `docs/SEO.md` pkt 4.2) i strategią D-142: `/uslugi/stomatologia-zachowawcza` – `/en/services/general-dentistry`; `/uslugi/leczenie-kanalowe-pod-mikroskopem` – `/en/services/root-canal-treatment`; `/uslugi/protetyka` – `/en/services/prosthodontics`; `/uslugi/stomatologia-estetyczna` – `/en/services/cosmetic-dentistry`; `/uslugi/profilaktyka` – `/en/services/preventive-dentistry`; `/uslugi/stomatologia-dziecieca` – `/en/services/childrens-dentistry`; `/uslugi/diagnostyka-rtg` – `/en/services/dental-x-rays`; strona zbiorcza `/uslugi` – `/en/services`. (2) **Archiwum.** Istniejące strony S1 Endodoncji PL i EN zostają zarchiwizowane (kopie zachowane), a następnie zastąpione wersjami opartymi na A2.4 – po przeprowadzeniu wymaganych testów i akceptacji właściciela. Wszystkie historyczne szkice A1–A2.4 pozostają zachowane; szkic A2.4 pozostaje niezmiennym wzorcem referencyjnym. (3) **CSS.** Jeden wspólny arkusz `usluga.css` dla wszystkich siedmiu usług w wersjach PL i EN; nazwy klas z przedrostkiem `usluga-*` zamiast roboczego `sz-*`; przeniesienie zatwierdzonych wartości i reguł A2.4 bez zmian wizualnych; indywidualne ustawienia fotografii przez klasy modyfikujące i zmienne CSS. Kolejność warstw: `d/style.css` (prototyp D), `podstrony.css` (elementy wspólne podstron), `usluga.css`. Nawigacja, menu, stopka i dolny pasek mobilny pochodzą z aktualnego, zatwierdzonego prototypu D; bez dodatkowych zmian wizualnych i funkcjonalnych w D. (4) **Generator HTML.** Rozwinięcie istniejącego generatora w języku Python zamiast tworzenia nowego narzędzia: jeden wspólny plik konfiguracji usług; generowanie statycznych plików HTML z zatwierdzonych źródeł Markdown; bez obowiązkowego kroku budowania (build-stepu); bez nowych bibliotek i zależności bez zgody właściciela; generowanie pojedynczej usługi, wybranej wersji językowej lub wszystkich usług; powtarzalność (identyczne dane wejściowe dają identyczne pliki wynikowe); generowanie w pierwszej kolejności do osobnego katalogu testowego; brak automatycznego nadpisywania zatwierdzonych prototypów oraz statusów akceptacji i decyzji w centralnym raporcie; automatyczna kontrola zgodności wygenerowanej treści z zatwierdzonym Markdown; zachowanie zatwierdzonych metadanych, nagłówków, wyróżnień, list i linków; twarde spacje w polskich tekstach (D-144); format telefonów (D-145–D-147); okruszki, dostępność, aktywna pozycja „Usługi” w menu i pozostałe zasady zatwierdzonego wzorca; bez dodatkowego bloku CTA na końcu podstron usług (D-145). (5) **Metoda pracy.** Ręczne poprawianie wygenerowanych plików HTML nie jest docelową metodą pracy – poprawki wprowadza się w źródłach, szablonie, konfiguracji lub generatorze. Dotychczasowa wersja generatora nie może być uruchamiana w sposób, który mógłby nadpisać istniejące prototypy lub statusy raportu. (6) **Warunek zgodności z A2.4.** Przed zastąpieniem jakiegokolwiek istniejącego prototypu wersją wygenerowaną przez generator wymagane jest potwierdzenie zgodności Endodoncji PL z zatwierdzonym szkicem A2.4: porównanie pikselowe w identycznych warunkach testowych, przy szerokościach reprezentatywnych dla telefonu, tabletu i desktopu, przy identycznych warunkach ładowania fontów, zdjęć i pozostałych zasobów, oraz kontrola treści, metadanych, linków, responsywności i funkcjonalności. Oczekiwany wynik wizualny: 0 różniących się pikseli w powtarzalnych warunkach testowych. Przy różnicach – ustalenie przyczyny i przedstawienie jej do oceny właściciela; wzorca A2.4 nie zmienia się w celu dopasowania do generatora, a odstępstw nie akceptuje się samodzielnie. (7) **Repozytorium.** Kod generatora, arkusze CSS, prototypy, fotografie, plansze i narzędzia testowe pozostają poza repozytorium; ich przeniesienie wymaga osobnej zgody właściciela.
- **Uzasadnienie:** Plan techniczny etapu P2 z 27.11.2026 (struktura, adresy, CSS, generator, fotografie, kolejność prac) zaakceptowany przez właściciela z uzupełnieniami.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-150 – Zakres i harmonogram etapu P2 (P2.0–P2.6), punkty akceptacji i obowiązkowa strona zbiorcza „Usługi”
- **Data:** 2026-11-27
- **Obszar:** proces / zakres
- **Opis:** (1) **Zakres P2:** siedem podstron usług w wersjach PL i EN na wzorcu A2.4 oraz zbiorcza strona „Usługi” w wersjach PL i EN. (2) **Harmonogram:** **P2.0 – przygotowanie techniczne:** rozwinięcie generatora, wspólny arkusz CSS, konfiguracja usług, zabezpieczenia generatora, wygenerowanie testowej Endodoncji PL i test zgodności z A2.4 (D-149 pkt 6). **P2.1 – Endodoncja EN:** wersja EN na wzorcu A2.4 z zachowaniem zatwierdzonego tłumaczenia, testy obu wersji językowych, akceptacja fundamentu technicznego i wersji EN przez właściciela. **P2.2 – pierwsza partia:** Stomatologia zachowawcza i Protetyka (PL i EN); zaprojektowanie brakujących elementów systemu treści – podsekcji H3, list punktowanych i list z pogrubionym początkiem – i przedstawienie ich do akceptacji przed wykorzystaniem w kolejnych usługach; akceptacja partii. **P2.3 – druga partia:** Stomatologia estetyczna i Profilaktyka (PL i EN) z wykorzystaniem zatwierdzonego systemu projektowego; akceptacja partii. **P2.4 – trzecia partia:** Stomatologia dziecięca i Diagnostyka RTG (PL i EN) z uwzględnieniem warunkowej akceptacji fotografii RTG (D-148); akceptacja partii. **P2.5 – zbiorcza strona „Usługi”:** obowiązkowa część P2, przygotowywana po zatwierdzeniu wszystkich siedmiu podstron usług, w kolejności: ustalenie struktury i zakresu treści; przygotowanie i akceptacja treści PL; przygotowanie i akceptacja treści EN; przygotowanie i akceptacja meta title i meta description PL i EN; przygotowanie projektu wizualnego; akceptacja projektu desktopowego i responsywnego; testy obu wersji językowych. Nowych zatwierdzonych treści ani metadanych nie tworzy się samodzielnie; obowiązują zasady `CLAUDE.md` i `docs/SEO.md`. **P2.6 – testy końcowe i zamknięcie P2:** kontrola wszystkich siedmiu usług PL i EN oraz zbiorczej strony „Usługi” PL i EN: zgodność treści z zatwierdzonymi źródłami, spójność wizualna, responsywność, dostępność WCAG 2.2 AA, testy w Chromium, Firefox i WebKit, axe, Lighthouse i walidacja HTML, kontrola linków, metadanych, nawigacji i przełączania języków; raport końcowy i akceptacja właściciela. (3) **Zasady akceptacji:** każdy etap i każda partia wymagają osobnej akceptacji właściciela przed przejściem do kolejnej. Centralny raport zawiera: aktualny status każdej podstrony PL i EN, linki do działających prototypów, zbiorcze plansze desktopowe i responsywne, mapę sekcji wynikającą z zatwierdzonych treści, wyniki testów i listę kwestii wymagających decyzji właściciela. (4) **Testy:** przy kolejnych podstronach testy ukierunkowane, bez powtarzania pełnego zestawu testów P1; rozszerzone testy regresji przy zmianach wspólnych elementów i na zakończenie P2. (5) Zadania odłożone z etapu P1 pozostają odnotowane i nie są rozwiązywane przy okazji bez osobnej zgody właściciela. (6) Realizacja P2.0 rozpoczyna się po scaleniu PR z decyzjami D-148–D-150 i osobnej zgodzie właściciela.
- **Uzasadnienie:** Plan techniczny etapu P2 z 27.11.2026 z uzupełnieniami właściciela; strona zbiorcza „Usługi” włączona do P2 jako obowiązkowa (w planie technicznym proponowana jako opcjonalna).
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-151 – Zmiana kolejności realizacji P2: najpierw wszystkie podstrony PL, następnie EN; akceptacja P2.0
- **Data:** 2026-11-27
- **Obszar:** proces / zakres
- **Opis:** (1) **Akceptacja i zamknięcie P2.0.** Etap P2.0 (przygotowanie techniczne i Endodoncja PL) zatwierdzony i zakończony. Zatwierdzone: wyniki P2.0, rozwinięty generator w języku Python, wspólny arkusz `usluga.css`, konfiguracja siedmiu usług i zabezpieczenia przed nadpisaniem (D-149 pkt 3–5). Zaakceptowane wyniki pełnego porównania pikselowego testowej Endodoncji PL ze szkicem A2.4 oraz osobnego testu diagnostycznego, w którym po ukryciu paska prototypu w obu stronach uzyskano 0 różniących się pikseli we wszystkich 24 kombinacjach szerokości (320, 390, 768, 1023, 1024, 1150, 1440 i 1920 px) i przeglądarek (Chromium, Firefox i WebKit). (2) **Zaakceptowane odstępstwo od pełnej zgodności pikselowej (D-149 pkt 6).** Jedyna różnica na pełnej stronie wynika z innego tekstu roboczego paska prototypu – oznaczenia roboczego, które nie jest elementem projektu strony; odstępstwo zaakceptowane przez właściciela. Paska prototypu nie zmienia się w celu sztucznego uzyskania wyniku 0 różnic. Wyniki testów, plansze porównawcze i obrazy różnic pozostają zachowane. (3) **Zmiana kolejności realizacji.** Najpierw przygotowuje się, testuje i zatwierdza wszystkie polskie podstrony usług i zbiorczą stronę „Usługi” PL, a dopiero później ich angielskie odpowiedniki. Zmiana dotyczy kolejności realizacji, a nie zakresu projektu. (4) **Zakres dwujęzyczny bez zmian.** Nadal obowiązuje przygotowanie siedmiu podstron usług oraz obowiązkowej zbiorczej strony „Usługi” w wersjach PL i EN (D-150 pkt 1). D-148 i D-149 pozostają w mocy. Generator nadal obsługuje wersje PL i EN; architektury nie upraszcza się do rozwiązania jednojęzycznego. Projekt podstron PL uwzględnia przyszłą obsługę dłuższych angielskich nagłówków, opisów i etykiet; układ nie może zależeć od konkretnej długości polskiego tekstu. (5) **Harmonogram P2:** **P2.0 – przygotowanie techniczne i Endodoncja PL:** zatwierdzony i zakończony. **P2.1 – Stomatologia zachowawcza i Protetyka PL:** przygotowanie dwóch podstron wyłącznie w wersji PL; indywidualne kadrowanie fotografii hero i dobór gradientów; zaprojektowanie brakujących elementów systemu treści – podsekcji H3, list punktowanych i list z pogrubionym początkiem – i przedstawienie nowych elementów do akceptacji właściciela; testy i akceptacja obu podstron. **P2.2 – Stomatologia estetyczna i Profilaktyka PL:** przygotowanie dwóch podstron PL z wykorzystaniem zatwierdzonego systemu wizualnego i elementów treści; indywidualne kadrowanie fotografii; testy i akceptacja obu podstron. **P2.3 – Stomatologia dziecięca i Diagnostyka RTG PL:** przygotowanie dwóch podstron PL z wykorzystaniem zatwierdzonego systemu wizualnego; uwzględnienie warunkowej akceptacji fotografii RTG zgodnie z D-148 i ostateczna weryfikacja fotografii RTG przez lekarza przed zamknięciem tej podstrony; testy i akceptacja obu podstron. **P2.4 – zbiorcza strona „Usługi” PL:** obowiązkowa część P2, w kolejności: ustalenie struktury i zakresu treści; przygotowanie i akceptacja treści PL; przygotowanie i akceptacja meta title i meta description PL; przygotowanie projektu wizualnego; akceptacja projektu desktopowego i responsywnego; testy strony. Zatwierdzonych treści ani metadanych nie tworzy się samodzielnie. **P2.5 – akceptacja i testy kompletu polskich podstron:** kontrola wszystkich siedmiu usług PL i zbiorczej strony „Usługi” PL; kontrola spójności wizualnej; kontrola wspólnego arkusza CSS i generatora; kontrola treści, metadanych, linków i nawigacji; testy responsywności i dostępności; rozszerzone testy regresji; zatwierdzenie kompletnego systemu wizualnego PL przez właściciela. Przed zakończeniem P2.5 nie rozpoczyna się przygotowania podstron EN. **P2.6 – Endodoncja EN jako wzorzec angielski:** przygotowanie angielskiej Endodoncji na podstawie zatwierdzonego systemu PL z zachowaniem zatwierdzonych treści i metadanych EN; dostosowanie podziału tytułu H1 na frazy; kontrola angielskich etykiet dostępności i okruszków; kontrola angielskiej nawigacji, stopki i dolnego paska mobilnego; kontrola twardych spacji i typografii EN; format telefonu „+48 505 518 718”; testy przełączania języków; testy regresji PL; akceptacja wzorca EN przez właściciela. **P2.7 – pozostałe podstrony EN:** Stomatologia zachowawcza, Protetyka, Stomatologia estetyczna, Profilaktyka, Stomatologia dziecięca, Diagnostyka RTG i zbiorcza strona „Services”, z wykorzystaniem zatwierdzonego systemu wizualnego PL i wzorca EN z P2.6; z zachowaniem wcześniej zatwierdzonych tłumaczeń i metadanych sześciu usług; zbiorcza strona „Services” wymaga osobnej akceptacji tłumaczenia, metadanych i wyglądu; przed realizacją P2.7 właściciel otrzymuje do akceptacji propozycję podziału prac na partie. **P2.8 – testy końcowe i zamknięcie P2:** testy wszystkich 16 podstron (siedem usług PL, siedem usług EN, zbiorcza strona „Usługi” PL i zbiorcza strona „Services” EN) w zakresie zgodnym z D-150, w tym: zgodność treści z zatwierdzonymi źródłami, spójność wizualna, responsywność, dostępność WCAG 2.2 AA, Chromium, Firefox i WebKit, axe, Lighthouse i walidacja HTML, metadane i linki, nawigacja i przełączanie języków; raport końcowy i akceptacja właściciela. (6) **Zasady akceptacji i testowania bez zmian:** osobna akceptacja każdego etapu; osobna akceptacja nowych elementów wizualnych; brak samodzielnych zmian zatwierdzonych treści; testy ukierunkowane przy kolejnych podstronach; rozszerzone testy regresji przy zmianach wspólnych elementów; zachowanie zatwierdzonych prototypów i historycznych plansz; odłożone problemy etapu P1 nie są rozwiązywane bez osobnej zgody właściciela. W fazie PL brak nowych odpowiedników EN jest stanem przejściowym wynikającym z harmonogramu, a nie błędem wymagającym przedwczesnego generowania wersji angielskich; rzeczywistych problemów z linkami się nie ukrywa, a zależności oczekujące na realizację EN oznacza się w raportach. (7) **Katalog testowy, archiwizacja S1 i przenoszenie podstron.** Dotychczas planowany termin przeniesienia Endodoncji PL i EN (po akceptacji P2.1 według harmonogramu z D-150) przestaje być aktualny. Do czasu nowej decyzji: prace są kontynuowane w katalogu testowym `podstrony-test/`; istniejące strony S1 i wszystkie szkice A1–A2.4 pozostają zachowane; szkic A2.4 pozostaje niezmiennym wzorcem referencyjnym; zatwierdzone prototypy nie są nadpisywane; testowa Endodoncja PL nie jest przenoszona. Moment archiwizacji S1 (D-149 pkt 2) i przenoszenia zatwierdzonych podstron do docelowego katalogu prototypów wymaga ponownego ustalenia i osobnej decyzji właściciela, z uwzględnieniem możliwości przeniesienia kompletu PL po P2.5 i kompletu EN po P2.7. Przyszły mechanizm przenoszenia ma tryb próbny (dry-run), kopie archiwalne, kontrolę sum kontrolnych i możliwość przywrócenia wcześniejszych wersji. (8) **Relacja z D-150:** D-151 zastępuje harmonogram etapu P2 z D-150 pkt 2; pozostałe ustalenia D-150 (w szczególności zakres P2, zasady akceptacji, zasady testów i zadania odłożone z etapu P1) nie zostają unieważnione. (9) Realizacja P2.1 rozpoczyna się po scaleniu PR z decyzją D-151 i osobnej zgodzie właściciela.
- **Uzasadnienie:** Koncentracja na projektowaniu jednego spójnego systemu wizualnego; uniknięcie równoległego poprawiania dwóch wersji językowych; wcześniejsze zatwierdzenie wszystkich elementów systemu treści; sprawniejsze przygotowanie wersji EN na podstawie kompletnego i zatwierdzonego systemu PL. Akceptacja P2.0 po analizie trzech plansz porównawczych P2.0 (telefon 390 px, tablet 768 px, desktop 1440 px).
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-152 – Akceptacja podstron „Stomatologia zachowawcza” PL i „Protetyka” PL (etap P2.1)
- **Data:** 2026-11-27
- **Obszar:** wygląd / treść
- **Opis:** (1) **Akceptacja wizualna bez zmian.** Zatwierdzone podstrony „Stomatologia zachowawcza” PL i „Protetyka” PL (lokalne prototypy z generatora P2 w katalogu testowym `kasiadent-prototypy/podstrony-test/uslugi/stomatologia-zachowawcza.html` i `protetyka.html`) w wersjach desktopowej, tabletowej i mobilnej, w tym: układ wprowadzenia, hierarchia nagłówków, szerokość kolumn tekstowych, odstępy między akapitami i sekcjami oraz wersje responsywne. Treść, meta title i meta description 1:1 z zatwierdzonych plików `content/stomatologia-zachowawcza_pl.md` i `content/protetyka_pl.md`; bez numerowanych etapów, nowych nagłówków i bloku CTA (D-145). (2) **Fotografie hero (D-148).** Zatwierdzone kadrowanie i indywidualne gradienty: Stomatologia zachowawcza – `zachowawcza-hero.png` (główny obiekt: końcówki stomatologiczne); Protetyka – `protetyka-konsultacja.png` (główny obiekt: model szczęki). Kopie WebP w sześciu szerokościach (640, 960, 1280, 1600, 1920 i 2400 px; kodowanie w Chrome, jakość 0,8); oryginały PNG bez zmian. Ustawienia w klasach modyfikujących wspólnego arkusza `usluga.css`: `.usluga-hero--zachowawcza` – do 1023 px `object-position: 100% 50%`; od 1024 px wysokość zdjęcia `clamp(330px, calc(330px + (100vw - 1024px) * .19231), 410px)`, przesunięcie w pionie `clamp(-41px, calc(-5px - (100vw - 1024px) * .08654), -5px)`, zdjęcie dosunięte do prawej krawędzi (`--usluga-foto-prawo: 0px`), gradient z koloru `#0B2147`: krycie 91,27% w 0%, 90% w 13,294%, 80% w 34,223%, 40% w 43,192%, 8% w 50,667% i przezroczystość od 55,152% szerokości zdjęcia; `.usluga-hero--protetyka` – do 1023 px `object-position: 75% 50%`; od 1024 px wysokość, przesunięcie i położenie zdjęcia jak w Stomatologii zachowawczej, gradient z koloru `#0B2147`: 94% w 0%, 92% w 18%, 84% w 34%, 55% w 43%, 18% w 50% i przezroczystość od 54%. Kontrast tytułu na pikselach pod literami co najmniej 14,58:1 (Chromium, Firefox, WebKit); główny obiekt widoczny w całości przy szerokościach 320–1920 px, bez nachodzenia na tytuł. (3) **Tytuły jednowierszowe.** Od 1024 px tytuł położony jak przy wyśrodkowaniu w pionie dla rzeczywistej liczby wierszy: `padding-top: calc((320px - 24px - var(--usluga-h1-wiersze, 2) * 1.14 * var(--usluga-h1)) / 2)`; Stomatologia zachowawcza i Protetyka – `--usluga-h1-wiersze: 1`; wartość domyślna 2 (A2.4, Endodoncja – bez zmian). (4) Zachowany zatwierdzony system A2.4 (D-143–D-147, `docs/WZORZEC_PODSTRON_USLUG.md`) i technika etapu P2 (D-149, D-151). (5) **Dokumentacja zatwierdzonego wyglądu:** osiem plansz P2.1 w lokalnym raporcie podstron (`kasiadent-podstrony-raport/plansze/`) – `p2-1-zachowawcza-desktop.png`, `p2-1-zachowawcza-tablet.png`, `p2-1-zachowawcza-telefon.png`, `p2-1-protetyka-desktop.png`, `p2-1-protetyka-tablet.png`, `p2-1-protetyka-telefon.png`, `p2-1-elementy-tresci.png` i `p2-1-spojnosc-hero.png`; plansze zachowane bez zmian. Bez dodatkowych zmian wizualnych.
- **Uzasadnienie:** Analiza ośmiu plansz P2.1 i wyników testów (Chromium, Firefox, WebKit; axe; walidacja HTML i CSS; regresja Endodoncji PL względem A2.4).
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-153 – Rozszerzenie wspólnego systemu wizualnego podstron usług: podsekcja H3, lista punktowana, lista z pogrubionym początkiem
- **Data:** 2026-11-27
- **Obszar:** wygląd / typografia
- **Opis:** (1) **Standard wszystkich podstron usług PL i EN.** Elementy systemu treści zatwierdzone w P2.1 obowiązują w kolejnych usługach PL i EN; zaimplementowane we wspólnym arkuszu `usluga.css` (sekcja „ELEMENTY TREŚCI”) i w generatorze. Wyłącznie tokeny prototypu D i zatwierdzone fonty; bez kart, ramek, ikon i efektów. Szerokość wyznacza kolumna tekstu (od 1024 px `--usluga-tekst: 600px`, do 1023 px pełna szerokość z marginesem strony) – dłuższe teksty EN łamią się naturalnie. Semantyka z Markdown: `###` → `<h3>`, `- ` → `<ul>` / `<li>`, `**…**` → `<strong>`. (2) **Podsekcja H3** (`.usluga-tresc .prose h3`): Source Serif 4, grubość 600, kolor `#113269` (`--navy`); rozmiar `clamp(1.1875rem, 1.05rem + .55vw, var(--fs-h3))` – 19 px przy szerokości okna do 400 px, płynnie do 20,8 px (`--fs-h3` = 1,3 rem) osiąganych przy ok. 727 px i stałych przy większych szerokościach; interlinia 1,25; margines 32 px nad nagłówkiem i 10 px pod nim, od 768 px 40 px nad nagłówkiem; `text-wrap: balance`; jako pierwszy element kolumny – bez górnego marginesu. Hierarchia: H1 32–48 px, H2 sekcji 24–32 px, H3 19–20,8 px, tekst 18 px. (3) **Lista punktowana** (`.usluga-tresc .prose ul`): natywne znaczniki listy – `list-style: square`, kolor znacznika `#113269` (`::marker`); lista: `margin: 0 0 1.1em`, `padding-left: 1.25em` (22,5 px); pozycja: `margin: 0`, `padding: 3px 0 3px 4px`, `text-wrap: pretty`; dłuższe pozycje zawijają się z wcięciem – kolejne wiersze zaczynają się na osi tekstu pozycji; tekst Source Sans 3, 18 px, interlinia 1,65, kolor `#1A2230`. (4) **Lista z pogrubionym początkiem – wariant A z separatorami** (`ul.usluga-lista-opis`; klasę nadaje generator, gdy każda pozycja listy w Markdown zaczyna się od pogrubienia): bez znaczników (`list-style: none`, `padding: 0`), `margin: 20px 0 0`, linia górna `1px solid #C9D3E0` (`--line`); pozycja: `padding: 18px 0 20px`, linia dolna `1px solid #C9D3E0`; pogrubiony początek (`<strong>`, grubość 600, kolor `#1A2230`) i opis stanowią jeden element listy, w jednym ciągu tekstu (z półpauzą ze źródła). **Zakończenie listy:** na końcu sekcji – ostatnia pozycja bez linii dolnej i bez dolnego dopełnienia (listę zamyka separator sekcji); gdy po liście następuje dalsza treść sekcji – linia dolna ostatniej pozycji z dopełnieniem 20 px i margines 24 px pod listą. Wariant B (bez separatorów; plansza `p2-1-elementy-tresci.png`) pozostaje wyłącznie propozycją historyczną. (5) **Responsywność:** elementy jednakowe przy wszystkich szerokościach, z wyjątkiem rozmiaru i górnego marginesu H3 (pkt 2); układ sekcji bez zmian (D-143, D-144). (6) Zatwierdzonych wartości CSS nie zmienia się bez decyzji właściciela; elementy stosuje się w kolejnych usługach w zakresie wynikającym z ich zatwierdzonych treści.
- **Uzasadnienie:** Plansza `p2-1-elementy-tresci.png` (zbliżenia w rzeczywistej treści na desktopie i telefonie, porównanie wariantów A i B) i pełne plansze P2.1; wszystkie 14 plików treści usług (PL i EN) wykorzystuje wyłącznie H2, H3, akapity oraz listy numerowane, punktowane i z pogrubionym początkiem.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-154 – Ustalenia techniczne etapu P2.1: meta description, kontrolowana aktualizacja zaakceptowanych podstron, aktualizacja Endodoncji PL, semantyka list, okruszki przy 320 px
- **Data:** 2026-11-27
- **Obszar:** architektura / dostępność / proces
- **Opis:** (1) **Meta description.** Generator dodaje do każdej podstrony `<meta name="description">` z zatwierdzonego pola `metaDescription` pliku Markdown (dokładna treść, bez zmian) obok `<title>` z pola `metaTitle`; sprawdza obecność i zgodność obu metadanych (dokładnie jedno wystąpienie); przy braku zatwierdzonego `metaTitle` lub `metaDescription` odmawia wygenerowania strony i zgłasza brak – metadanych nie tworzy. Zatwierdzone metadane w plikach źródłowych bez zmian. (2) **Kontrolowana aktualizacja zaakceptowanych podstron.** Zabezpieczenie przed nadpisaniem pozostaje włączone dla wszystkich zaakceptowanych podstron (lista „zablokowane” w konfiguracji generatora): w miejscu zaakceptowanego pliku generator zapisuje wyłącznie treść o sumie SHA-256 zatwierdzonej w konfiguracji, a istniejący plik zastępuje tylko wtedy, gdy jest wersją z listy „poprzednie” z kopią archiwalną o zgodnej sumie; w każdym innym przypadku odmowa bez zapisu. Procedura: kopia archiwalna zaakceptowanej wersji z sumą SHA-256 → wygenerowanie nowej wersji do odrębnego katalogu testowego → pełny diff HTML i automatyczna kontrola, że wszystkie różnice mieszczą się w zatwierdzonym zakresie → regresja wizualna w Chromium, Firefox i WebKit przy ośmiu szerokościach względem wersji zaakceptowanej i wzorca → kontrola linków → wpisanie sumy nowej wersji do konfiguracji → zastąpienie pliku przez generator → testy końcowe. (3) **Aktualizacja Endodoncji PL** (katalog testowy; wersja z P2.0 zachowana jako kopia historyczna z sumą SHA-256): aktywne linki do zatwierdzonej Stomatologii zachowawczej i Protetyki (podmenu, menu mobilne, stopka), zatwierdzony meta description, aktualizacja roboczych oznaczeń etapów w linkach według D-151 (P2.2, P2.3, P2.4) i `role="list"` na liście etapów; treść, wygląd i układ bez zmian – 0 różniących się pikseli względem wersji z P2.0 we wszystkich 24 kombinacjach szerokości i przeglądarek, a względem A2.4 wyłącznie zaakceptowane odstępstwo – tekst roboczego paska prototypu (D-151 pkt 2). Protetyka PL zaktualizowana tą samą procedurą wyłącznie o `role="list"` (0 różnic względem wersji zaakceptowanej wizualnie). A2.4 i strona S1 Endodoncji w katalogu docelowym bez zmian. (4) **Semantyka list – wynik weryfikacji.** Struktury `ul` / `ol` > `li` poprawne we wszystkich trzech usługach; w drzewie dostępności Chromium wszystkie listy mają rolę list, a pozycje – listitem. Listy bez standardowych znaczników (CSS `list-style: none`) – numerowana lista etapów (`ol`) i lista z pogrubionym początkiem (`ul.usluga-lista-opis`) – otrzymują `role="list"`: WebKit (Safari, VoiceOver) stosuje heurystykę, według której listy bez widocznych znaczników mogą nie być udostępniane jako listy; jawna rola temu zapobiega, bez zmiany wyglądu (potwierdzone porównaniem pikselowym). Lista punktowana z natywnymi znacznikami – bez atrybutów ARIA. Walidator HTML zgłasza dla `role="list"` wyłącznie ostrzeżenie informacyjne o nadmiarowej roli (bez błędów). Testów z VoiceOver na rzeczywistych urządzeniach Apple nie przeprowadzono – pozostają zadaniem odłożonym do wykonania przed publikacją strony. (5) **Okruszki przy 320 px.** Pozostaje obecne rozwiązanie: dłuższa nazwa usługi (np. „Stomatologia zachowawcza”, „Endodoncja mikroskopowa”) może przechodzić do kolejnego wiersza razem z separatorem. Warunki sprawdzone w Chromium, Firefox i WebKit dla trzech usług: brak przewijania poziomego, brak obcięcia tekstu, czytelność (15 px, interlinia 24,75 px, pole linków 45 px), poprawna semantyka i dostępność (nawigacja z etykietą „Ścieżka nawigacyjna”, lista uporządkowana z trzema elementami, bieżąca strona bez linku z `aria-current="page"`, separatory ukryte przed czytnikami ekranu); komponent okruszków bez zmian. (6) **Zachowane zabezpieczenia i testy:** zapis wyłącznie do katalogów testowych, katalogi chronione, kontrole treści i struktury, deterministyczność generowania, test regresji Endodoncji względem A2.4 przy zmianach wspólnych elementów (D-149, D-151).
- **Uzasadnienie:** Akceptacja meta description i kontrolowanej aktualizacji przez właściciela; wyniki kontroli zakresu zmian, regresji wizualnej, weryfikacji semantyki list i kontroli okruszków.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-155 – Harmonogram archiwizacji stron S1 i przenoszenia podstron do docelowego katalogu prototypów
- **Data:** 2026-11-27
- **Obszar:** proces
- **Opis:** (1) **Etap 1 – po akceptacji P2.5 (komplet PL):** archiwizacja strony S1 Endodoncji PL; przeniesienie siedmiu zatwierdzonych podstron usług PL i zatwierdzonej strony zbiorczej „Usługi” PL; przeniesienie wymaganych wspólnych arkuszy CSS, skryptów i zasobów graficznych; weryfikacja linków i zasobów w docelowym katalogu prototypów. Strona S1 Endodoncji EN pozostaje zachowana do etapu 2. (2) **Etap 2 – po akceptacji P2.7 (komplet EN):** archiwizacja strony S1 Endodoncji EN; przeniesienie siedmiu zatwierdzonych podstron usług EN i zatwierdzonej strony zbiorczej „Services” EN; weryfikacja wspólnych zasobów i przełączania języków. (3) **P2.8:** testy końcowe wszystkich 16 podstron w docelowym katalogu prototypów. (4) **Mechanizm przenoszenia** – przygotowywany przed pierwszym przeniesieniem i przedstawiany do akceptacji właściciela przed rzeczywistym użyciem: domyślny tryb próbny (dry-run); wykaz plików źródłowych i docelowych; kontrola kompletności; kopie archiwalne z datą; sumy SHA-256 przed i po; zabezpieczenia przed niezamierzonym nadpisaniem; możliwość przywrócenia wcześniejszych wersji; kontrola linków i zasobów po przeniesieniu. (5) Decyzja zatwierdza harmonogram; każde rzeczywiste przeniesienie i archiwizacja wymagają osobnej zgody właściciela. Rozstrzyga kwestię pozostawioną do osobnej decyzji w D-151 pkt 7; zasady archiwizacji z D-149 pkt 2 bez zmian.
- **Uzasadnienie:** Propozycja przeniesienia w dwóch krokach z planu technicznego P2 (wersja 3, pkt 12): mniej zmian zatwierdzonych prototypów i testy końcowe na plikach w katalogu docelowym.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-156 – Formalne zamknięcie etapu P2.1; warunkowe odstępstwo od progu kontrastu tytułu Endodoncji w WebKit
- **Data:** 2026-11-27
- **Obszar:** proces / dostępność
- **Opis:** (1) **Zamknięcie P2.1.** Etap P2.1 (Stomatologia zachowawcza i Protetyka PL) zatwierdzony i zakończony. Zatwierdzone: wykonane prace techniczne, kontrolowana aktualizacja Endodoncji PL, poprawki semantyki list (`role="list"` na listach bez znaczników), pozostawienie okruszków bez zmian, wyniki testów i regresji oraz zastosowane zabezpieczenia i kopie archiwalne. (2) **Zaakceptowane rozstrzygnięcia P2.1:** obie podstrony (D-152), nowe elementy systemu treści – podsekcja H3, lista punktowana i lista z pogrubionym początkiem w wariancie A (D-153), ustalenia techniczne (D-154) oraz harmonogram archiwizacji S1 i przenoszenia podstron (D-155). (3) **Wyniki testów końcowych** trzech zatwierdzonych usług PL w Chromium, Firefox i WebKit: treść i metadane zgodne z zatwierdzonymi źródłami; poprawne nagłówki, listy i linki – także między trzema usługami, w menu i stopce (0 rzeczywistych błędów linków); brak przewijania poziomego przy 320–1920 px; dostępność i axe-core bez naruszeń WCAG 2.2 A/AA; walidacja HTML i CSS bez błędów; generator – deterministyczny, z zabezpieczeniem przed nadpisaniem, kontrolowaną aktualizacją i kontrolą metadanych; regresja wizualna przy ośmiu szerokościach (320, 390, 768, 1023, 1024, 1150, 1440 i 1920 px) – Endodoncja: względem A2.4 wyłącznie zaakceptowane odstępstwo paska prototypu (D-151 pkt 2), względem wersji z P2.0 0 różnic; Stomatologia zachowawcza i Protetyka: 0 różnic względem zaakceptowanych wersji P2.1. Jedyny wynik poniżej projektowego progu – pomiar kontrastu tytułu Endodoncji w WebKit (pkt 4). (4) **Warunkowe odstępstwo od projektowego progu kontrastu 4,5:1 (D-148 pkt 5)**, ograniczone wyłącznie do zaobserwowanego przypadku: WebKit (Playwright na Windows); szerokość 1440 px; 4 piksele tła pod tytułem Endodoncji mikroskopowej; minimalny kontrast 4,43:1; identyczny, powtarzalny wynik w zatwierdzonym szkicu A2.4; brak regresji wynikającej z P2.1; spełniony próg WCAG 2.2 AA dla dużego tekstu (3:1). Wynik 4,43:1 nie spełnia progu 4,5:1 i pozostaje zapisany w pełnych wynikach pomiarów. Ogólny standard projektowy 4,5:1 z D-148 pozostaje bez zmian. Przyczyna nie została jednoznacznie ustalona – wynik nie jest uznawany za potwierdzony błąd środowiska Windows. Gradient, fotografia, typografia i wygląd Endodoncji bez zmian. (5) **Stan trzech zatwierdzonych usług PL:** Endodoncja (P2.0, zaktualizowana w P2.1), Stomatologia zachowawcza i Protetyka (P2.1) – w katalogu testowym `podstrony-test/`, zablokowane w generatorze, nieprzeniesione; postęp PL – 3 z 8 zatwierdzonych stron, EN – 0 z 8. (6) **Zadania odłożone:** bez zmian – optymalizacja fontów; urządzenia Apple i Safari (w tym listy z VoiceOver, D-154); kontrast desktopowego hero PL strony głównej w WebKit; margines nagłówka PL w Firefoksie przy 1100 px. Nowe zadania przed publikacją: weryfikacja kontrastu hero Endodoncji w rzeczywistym Safari na urządzeniu Apple; ponowna ocena odstępstwa z pkt 4 na podstawie wyników tych testów; w razie potwierdzenia problemu – propozycja korekty gradientu do osobnej akceptacji właściciela. (7) Etap P2.2 rozpoczyna się po scaleniu PR z decyzjami D-152–D-156 i osobnej zgodzie właściciela.
- **Uzasadnienie:** Zrealizowane decyzje właściciela z 27.11.2026 i wyniki testów końcowych P2.1; pomiar kontrastu tytułu Endodoncji w Chromium (min. 7,78:1 przy 1440 px), Firefox (7,81:1) i WebKit (4,43:1) oraz porównanie z zatwierdzonym szkicem A2.4 (identyczny wynik).
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-157 – Akceptacja podstron „Stomatologia estetyczna” PL i „Profilaktyka” PL (etap P2.2)
- **Data:** 2026-11-27
- **Obszar:** wygląd / treść
- **Opis:** (1) **Akceptacja wizualna bez zmian.** Zatwierdzone podstrony „Stomatologia estetyczna” PL i „Profilaktyka” PL (lokalne prototypy z generatora P2 w katalogu testowym `kasiadent-prototypy/podstrony-test/uslugi/stomatologia-estetyczna.html` i `profilaktyka.html`) w wersjach desktopowej, tabletowej i mobilnej. Treść, kolejność sekcji, nagłówki, interpunkcja, meta title i meta description 1:1 z zatwierdzonych plików `content/stomatologia-estetyczna_pl.md` i `content/profilaktyka_pl.md`; bez dodatkowych CTA, ikon i dekoracji. (2) **Istniejący system wizualny bez nowych komponentów.** Zastosowane wyłącznie zatwierdzone elementy A2.4, D-152, D-153 i D-154: Stomatologia estetyczna – podsekcje H3, listy punktowane i lista z pogrubionym początkiem w wariancie A; Profilaktyka – sekcje H2 z akapitami. Etap P2.2 potwierdził, że istniejące elementy są wystarczające; system wizualny nie został rozszerzony. (3) **Fotografie hero (D-148).** Stomatologia estetyczna – `estetyczna-hero.png` (główny obiekt: licówki i wzornik kolorów); Profilaktyka – `higienizacja-hero.png` (główny obiekt: końcówka skalera i model uzębienia). Kopie WebP w sześciu szerokościach (640, 960, 1280, 1600, 1920 i 2400 px; kodowanie w Chrome, jakość 0,8); oryginały PNG bez zmian, kolorystyka zdjęć bez zmian. Ustawienia w klasach modyfikujących wspólnego arkusza `usluga.css`: `.usluga-hero--estetyczna` – `--usluga-h1-wiersze: 1`; do 1023 px `object-position: 100% 50%`; od 1024 px wysokość zdjęcia `clamp(330px, calc(330px + (100vw - 1024px) * .19231), 410px)`, przesunięcie w pionie `clamp(-41px, calc(-5px - (100vw - 1024px) * .08654), -5px)`, zdjęcie dosunięte do prawej krawędzi (`--usluga-foto-prawo: 0px`), gradient z koloru `#0B2147`: krycie 96% w 0%, 94% w 20%, 88% w 34%, 60% w 42%, 20% w 48% i przezroczystość od 52% szerokości zdjęcia; `.usluga-hero--profilaktyka` – `--usluga-h1-wiersze: 1`; do 1023 px `object-position: 100% 50%`; od 1024 px wysokość, przesunięcie i położenie zdjęcia jak w Stomatologii estetycznej, gradient z koloru `#0B2147`: 94% w 0%, 92% w 18%, 84% w 34%, 55% w 43%, 18% w 50% i przezroczystość od 54%. Tytuły od 1024 px w jednym wierszu, położone jak przy wyśrodkowaniu w pionie (D-152); „Stomatologia estetyczna” łamie się na dwa wiersze wyłącznie przy 320 px. (4) **Kadrowanie i spójność.** Zatwierdzone kadrowanie przy 1024, 1100 i 1180 px (plansza zbliżeń) oraz spójność wizualna hero wszystkich pięciu usług PL. Główny obiekt widoczny w całości przy szerokościach 320–1920 px, bez nachodzenia na tytuł. (5) **Kontrast tytułu** (piksele tła pod literami; szerokości 320, 390, 768, 1023, 1024, 1100, 1150, 1180, 1440 i 1920 px): Stomatologia estetyczna – minimum 14,09:1 w Chromium, 13,91:1 w Firefox i 13,74:1 w WebKit, każde przy 1024 px; Profilaktyka – 15,88:1 we wszystkich trzech przeglądarkach i przy wszystkich szerokościach. Projektowy próg 4,5:1 (D-148) spełniony; warunkowe odstępstwo D-156 nie dotyczy tych usług. (6) **Dokumentacja zatwierdzonego wyglądu:** osiem plansz P2.2 w lokalnym raporcie podstron (`kasiadent-podstrony-raport/plansze/`) – `p2-2-estetyczna-desktop.png`, `p2-2-estetyczna-tablet.png`, `p2-2-estetyczna-telefon.png`, `p2-2-profilaktyka-desktop.png`, `p2-2-profilaktyka-tablet.png`, `p2-2-profilaktyka-telefon.png`, `p2-2-spojnosc-hero.png` i `p2-2-hero-1024-1180.png`; plansze zachowane bez zmian.
- **Uzasadnienie:** Analiza ośmiu plansz P2.2 i raportu technicznego (testy w Chromium, Firefox i WebKit; walidacja HTML i CSS; regresja zatwierdzonych usług).
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-158 – Ustalenia techniczne etapu P2.2: kontrolowana aktualizacja linków pięciu usług PL i zablokowanie nowych podstron w generatorze
- **Data:** 2026-11-27
- **Obszar:** architektura / proces
- **Opis:** (1) **Kontrolowana aktualizacja (procedura D-154)** wszystkich pięciu zaakceptowanych usług PL – Endodoncji mikroskopowej, Stomatologii zachowawczej, Protetyki, Stomatologii estetycznej i Profilaktyki: aktywne linki między pięcioma usługami w podmenu „Usługi”, menu mobilnym i stopce; usunięcie roboczych oznaczeń etapu P2.2 wyłącznie z odnośników do Stomatologii estetycznej i Profilaktyki; pozostałe odnośniki oczekujące na kolejne etapy (P2.3, P2.4, wersje EN, P3–P7) bez zmian, zgodnie z D-151; aktualizacja statusów usług w konfiguracji generatora. (2) **Przebieg i wynik kontroli zakresu zmian:** kopie pięciu zaakceptowanych wersji z sumami SHA-256 → kandydaci w odrębnym katalogu testowym → pełny diff HTML i automatyczna kontrola zakresu: Endodoncja, Stomatologia zachowawcza i Protetyka – po 12 zmienionych linii diff, wyłącznie usunięcie atrybutu `data-proto-etap="P2.2"` z sześciu odnośników do Stomatologii estetycznej i Profilaktyki (podmenu, menu mobilne, stopka); Stomatologia estetyczna i Profilaktyka – pliki identyczne z wersjami zaakceptowanymi (linki do pięciu usług aktywne od wygenerowania); tekst wszystkich stron bez zmian → kontrola linków (20 kierunków po 3 odnośniki) i regresja wizualna kandydatów w Chromium, Firefox i WebKit przy ośmiu szerokościach – 0 różnic względem wersji zaakceptowanych, Endodoncja względem A2.4 wyłącznie z zaakceptowanym odstępstwem paska prototypu → wpisanie zatwierdzonych sum do konfiguracji → zastąpienie plików przez generator → pliki identyczne bajt w bajt z przetestowanymi kandydatami. Treść, metadane, struktura sekcji, fotografie i wygląd bez zmian. (3) **Zablokowanie:** wszystkie pięć zaakceptowanych usług PL na liście „zablokowane” konfiguracji generatora z zatwierdzonymi sumami SHA-256; wcześniejsze wersje na listach „poprzednie” z kopiami archiwalnymi o zgodnych sumach. Testy potwierdziły: obecność i zgodność sum, zgodność kopii archiwalnych, odmowę zapisu niezatwierdzonej wersji, poprawne działanie kontrolowanej aktualizacji i deterministyczność generatora. (4) **Zachowane wersje i zabezpieczenia:** archiwum zaakceptowanych wersji z P2.0, P2.1 i P2.2 z sumami kontrolnymi; dotychczasowe zabezpieczenia (D-149, D-154) – zapis wyłącznie do katalogów testowych, katalogi chronione, kontrole treści, metadanych, struktury i semantyki list; kod generatora bez zmian w P2.2. Wspólny arkusz `usluga.css` rozszerzony wyłącznie o modyfikatory hero dwóch nowych usług; regresja wcześniej zatwierdzonych usług po tej zmianie – 0 różnic.
- **Uzasadnienie:** Akceptacja aktualizacji linków i zablokowania nowych podstron przez właściciela; wyniki kontroli zakresu zmian, regresji wizualnej i testów generatora.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-159 – Formalne zamknięcie etapu P2.2
- **Data:** 2026-11-27
- **Obszar:** proces
- **Opis:** (1) **Zamknięcie P2.2.** Etap P2.2 (Stomatologia estetyczna i Profilaktyka PL) zatwierdzony i zakończony; rozstrzygnięcia w D-157 (akceptacja podstron) i D-158 (kontrolowana aktualizacja linków pięciu usług i zablokowanie nowych podstron). (2) **Wyniki testów końcowych** pięciu zatwierdzonych usług PL po aktualizacji, w Chromium, Firefox i WebKit: treść, meta title i meta description zgodne z zatwierdzonymi źródłami; poprawna hierarchia nagłówków i semantyka list; aktywne linki między pięcioma usługami w podmenu, menu mobilnym i stopce, 0 rzeczywistych błędów linków; menu desktopowe i mobilne, obsługa klawiaturą, widoczny i niezasłonięty fokus; axe-core bez naruszeń WCAG 2.2 A/AA; walidacja HTML i CSS bez błędów; brak przewijania poziomego przy 320–1920 px; generator – deterministyczny, z działającą blokadą i kontrolowaną aktualizacją. Regresja wizualna przy ośmiu szerokościach (320, 390, 768, 1023, 1024, 1150, 1440 i 1920 px): 0 różnic pięciu usług względem wersji zaakceptowanych; Endodoncja względem A2.4 – wyłącznie zaakceptowane odstępstwo paska prototypu (D-151 pkt 2). Warunkowe odstępstwo D-156 (kontrast tytułu Endodoncji w WebKit przy 1440 px, 4,43:1) – bez zmian zakresu, wynik poniżej progu nadal zapisany; brak nowych wyników poniżej wymagań projektowych. (3) **Pięć zatwierdzonych usług PL** – Endodoncja mikroskopowa, Stomatologia zachowawcza, Protetyka, Stomatologia estetyczna i Profilaktyka – w katalogu testowym `podstrony-test/`, zablokowane w generatorze, nieprzeniesione; postęp PL – 5 z 8 zatwierdzonych stron, EN – 0 z 8. (4) Harmonogram D-151 i harmonogram przenoszenia D-155 bez zmian. (5) Zadania odłożone bez zmian: optymalizacja fontów; urządzenia Apple i Safari (w tym listy z VoiceOver – D-154, kontrast hero Endodoncji – D-156); kontrast desktopowego hero PL strony głównej w WebKit; margines nagłówka PL w Firefoksie przy 1100 px. (6) Etap P2.3 rozpoczyna się po scaleniu PR z decyzjami D-157–D-159 i osobnej zgodzie właściciela.
- **Uzasadnienie:** Zrealizowane decyzje właściciela z 27.11.2026 i wyniki testów końcowych P2.2.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-160 – Akceptacja podstron „Stomatologia dziecięca” PL i „Diagnostyka RTG” PL (etap P2.3)
- **Data:** 2026-11-28
- **Obszar:** wygląd / treść
- **Opis:** (1) **Akceptacja wizualna bez zmian.** Zatwierdzone podstrony „Stomatologia dziecięca” PL i „Diagnostyka RTG” PL (lokalne prototypy z generatora P2 w katalogu testowym `kasiadent-prototypy/podstrony-test/uslugi/stomatologia-dziecieca.html` i `diagnostyka-rtg.html`) w wersjach desktopowej, tabletowej i mobilnej. Treść, kolejność sekcji, nagłówki, interpunkcja, meta title i meta description 1:1 z zatwierdzonych plików `content/stomatologia-dziecieca_pl.md` i `content/diagnostyka-rtg_pl.md`; bez dodatkowych CTA, ikon, ilustracji i dekoracji; bez odrębnej kolorystyki Stomatologii dziecięcej. (2) **Istniejący system wizualny bez nowych komponentów.** Zastosowane wyłącznie zatwierdzone elementy A2.4 i D-152–D-154: Stomatologia dziecięca – sekcje H2 z akapitami i lista z pogrubionym początkiem w wariancie A; Diagnostyka RTG – sekcje H2 z akapitami i lista punktowana. Etap P2.3 potwierdził, że istniejący system wizualny jest wystarczający dla wszystkich siedmiu indywidualnych usług PL; bez nowych komponentów i standardów wizualnych. (3) **Fotografie hero (D-148).** Stomatologia dziecięca – `bear-dziecieca-hero.png` (główny obiekt: miś ze szczoteczką); Diagnostyka RTG – `rtg-hero.png` (główny obiekt: monitor ze zdjęciem RTG; status tymczasowy – D-161). Kopie WebP w sześciu szerokościach (640, 960, 1280, 1600, 1920 i 2400 px; kodowanie w Chrome, jakość 0,8); oryginały PNG i ich kolorystyka bez zmian. Ustawienia w klasach modyfikujących wspólnego arkusza `usluga.css`: `.usluga-hero--dziecieca` – `--usluga-h1-wiersze: 1`; do 1023 px `object-position: 80% 50%`; od 1024 px wysokość zdjęcia `clamp(330px, calc(330px + (100vw - 1024px) * .07212), 360px)` – maksymalnie 360 px zamiast 410 px w pozostałych usługach, aby miś był widoczny w całości; przesunięcie w pionie `clamp(-18px, calc(-5px - (100vw - 1024px) * .03125), -5px)`; zdjęcie dosunięte do prawej krawędzi (`--usluga-foto-prawo: 0px`); gradient z koloru `#0B2147`: krycie 96% w 0%, 94% w 18%, 86% w 30%, 55% w 37%, 18% w 42% i przezroczystość od 45% szerokości zdjęcia (przed szczoteczką, bez przyciemniania misia); `sizes`: `(min-width: 1024px) 846px, (min-width: 750px) 104vw, (min-width: 440px) 775px, 176vw`. `.usluga-hero--rtg` – `--usluga-h1-wiersze: 1`; do 1023 px `object-position: 100% 50%`; od 1024 px wysokość zdjęcia `clamp(330px, calc(330px + (100vw - 1024px) * .19231), 410px)`; przesunięcie w pionie `clamp(-20px, calc(-5px - (100vw - 1024px) * .03606), -5px)` – mniejsze niż w pozostałych usługach, aby ekran monitora był widoczny w całości; `--usluga-foto-prawo: 0px`; gradient z koloru `#0B2147`: 91,27% w 0%, 90% w 13,294%, 80% w 34,223%, 40% w 43,192%, 8% w 50,667% i przezroczystość od 55,152%; `sizes`: `(min-width: 1024px) 963px, (min-width: 750px) 104vw, (min-width: 440px) 775px, 176vw`. Tytuły od 1024 px w jednym wierszu, położone jak przy wyśrodkowaniu w pionie (D-152); frazy tytułu: „Stomatologia” | „dziecięca” oraz „Diagnostyka RTG” (jedna fraza – skrót nie przechodzi sam do nowego wiersza). (4) **Kadrowanie i spójność.** Zatwierdzone kadrowanie przy 1024, 1100 i 1180 px oraz spójność wizualna hero wszystkich siedmiu usług PL; główny obiekt widoczny w całości przy szerokościach 320–1920 px, bez nachodzenia na tytuł. (5) **Kontrast tytułu** (piksele tła pod literami; szerokości 320, 390, 768, 1023, 1024, 1100, 1150, 1180, 1440 i 1920 px): Stomatologia dziecięca – minimum 15,04:1 w Chromium, 14,81:1 w Firefox i 15,01:1 w WebKit, każde przy 1024 px; Diagnostyka RTG – 15,88:1 w Chromium i WebKit przy wszystkich szerokościach oraz 15,69:1 w Firefox przy 1024, 1100, 1150 i 1180 px. Projektowy próg 4,5:1 (D-148) spełniony; warunkowe odstępstwo D-156 nie dotyczy tych usług. (6) **Fotografia RTG:** akceptacja dotyczy wyglądu, kompozycji, kadrowania i gradientu; poprawność anatomiczna niepotwierdzona – status tymczasowy i obowiązek wymiany przed publikacją według D-161. (7) **Dokumentacja zatwierdzonego wyglądu:** dziewięć plansz P2.3 w lokalnym raporcie podstron (`kasiadent-podstrony-raport/plansze/`) – `p2-3-dziecieca-desktop.png`, `p2-3-dziecieca-tablet.png`, `p2-3-dziecieca-telefon.png`, `p2-3-rtg-desktop.png`, `p2-3-rtg-tablet.png`, `p2-3-rtg-telefon.png`, `p2-3-spojnosc-hero.png`, `p2-3-hero-1024-1180.png` i `p2-3-rtg-ocena-anatomiczna.png`; plansze zachowane bez zmian.
- **Uzasadnienie:** Analiza dziewięciu plansz P2.3 i raportu technicznego (testy w Chromium, Firefox i WebKit; walidacja HTML i CSS; regresja zatwierdzonych usług).
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-161 – Tymczasowa akceptacja fotografii hero „Diagnostyka RTG” i odłożenie jej wymiany przed publikacją (zmiana warunku D-148 pkt 2)
- **Data:** 2026-11-28
- **Obszar:** materiały graficzne / proces
- **Opis:** (1) **Decyzja właściciela z 28.11.2026:** obecna fotografia `rtg-hero.png` tymczasowo zaakceptowana na potrzeby dalszych prac. Akceptacja dotyczy wyglądu, kompozycji, kadrowania i gradientu; nie oznacza potwierdzenia poprawności anatomicznej przedstawionych zębów i korzeni – poprawność anatomiczna pozostaje niepotwierdzona. (2) **Zakres zmiany D-148:** niniejsza decyzja zastępuje wyłącznie warunek z D-148 pkt 2 dotyczący terminu wymaganej oceny fotografii RTG (ostateczna akceptacja fotografii przez lekarza przed zamknięciem podstrony „Diagnostyka RTG”). Brak potwierdzenia poprawności anatomicznej obecnej fotografii nie blokuje formalnego zamknięcia P2.3, dalszych etapów P2, przygotowania wersji EN ani przeniesienia podstron do katalogu docelowego zgodnie z D-155. Pozostałe ustalenia D-148 bez zmian; treść D-148 bez zmian; zgodnie z modelem rejestru (statusy wyłącznie dla całych decyzji) status D-148 pozostaje bez zmian, a relację opisuje niniejsza decyzja. (3) **Obowiązkowo przed publikacją strony:** (a) wymiana `rtg-hero.png` na fotografię z poprawnym anatomicznie obrazem RTG; (b) akceptacja nowej fotografii przez lekarza dentystę; (c) przygotowanie nowych kopii WebP; (d) kontrola kadrowania, kontrastu i regresji odpowiednich podstron PL i EN, jeżeli obie wersje będą już istniały; (e) przedstawienie nowej fotografii i wyniku zmian do akceptacji właściciela. Zmiana zaakceptowanej podstrony wyłącznie procedurą kontrolowanej aktualizacji (D-154); podstrona pozostaje zablokowana w generatorze do czasu takiej aktualizacji. (4) Wymiana fotografii pozostaje na liście zadań odłożonych (`docs/WZORZEC_PODSTRON_USLUG.md`, pkt 7), ale jest obowiązkowa przed publikacją. Obecnej fotografii nie oznacza się jako poprawnej anatomicznie i nie retuszuje się jej ani nie zastępuje bez osobnej decyzji właściciela.
- **Uzasadnienie:** Wcześniej zgłoszone wątpliwości dotyczące poprawności anatomicznej przedstawionych zębów i korzeni; plansza `p2-3-rtg-ocena-anatomiczna.png` (oryginał i zbliżenie bez gradientu); odłożenie wymiany, aby nie blokować prac projektowych, przy zachowaniu obowiązku wymiany przed publikacją.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona; częściowo zastąpiona przez D-310 w zakresie obowiązku wymiany fotografii przed publikacją

### D-162 – Ustalenia techniczne etapu P2.3: kontrolowana aktualizacja linków siedmiu usług PL i zablokowanie wszystkich usług w generatorze
- **Data:** 2026-11-28
- **Obszar:** architektura / proces
- **Opis:** (1) **Kontrolowana aktualizacja (procedura D-154)** wszystkich siedmiu zaakceptowanych usług PL – Endodoncji mikroskopowej, Stomatologii zachowawczej, Protetyki, Stomatologii estetycznej, Profilaktyki, Stomatologii dziecięcej i Diagnostyki RTG: aktywne linki między wszystkimi siedmioma indywidualnymi usługami w podmenu „Usługi”, menu mobilnym i stopce; usunięcie roboczych oznaczeń etapu P2.3 wyłącznie z odnośników do Stomatologii dziecięcej i Diagnostyki RTG; pozostałe odnośniki oczekujące na kolejne etapy (P2.4, wersje EN, P3–P7) bez zmian, zgodnie z D-151; aktualizacja statusów usług w konfiguracji generatora, w tym tymczasowego statusu fotografii RTG i obowiązku jej wymiany (D-161), bez potwierdzania poprawności anatomicznej. (2) **Przebieg i wynik kontroli zakresu zmian:** kopie siedmiu zaakceptowanych wersji z sumami SHA-256 → kandydaci w odrębnym katalogu testowym → pełny diff HTML i automatyczna kontrola zakresu: Endodoncja, Stomatologia zachowawcza, Protetyka, Stomatologia estetyczna i Profilaktyka – po 12 zmienionych linii diff, wyłącznie usunięcie atrybutu `data-proto-etap="P2.3"` z sześciu odnośników do Stomatologii dziecięcej i Diagnostyki RTG (podmenu, menu mobilne, stopka); Stomatologia dziecięca i Diagnostyka RTG – pliki identyczne z wersjami zaakceptowanymi (linki do siedmiu usług aktywne od wygenerowania); tekst wszystkich stron bez zmian → kontrola linków (42 kierunki po 3 odnośniki) i regresja wizualna kandydatów w Chromium, Firefox i WebKit przy ośmiu szerokościach – 0 różnic względem wersji zaakceptowanych, Endodoncja względem A2.4 wyłącznie z zaakceptowanym odstępstwem paska prototypu → wpisanie zatwierdzonych sum do konfiguracji → zastąpienie plików przez generator → pliki identyczne bajt w bajt z przetestowanymi kandydatami. Treść, metadane, struktura sekcji, fotografie i wygląd bez zmian. (3) **Zablokowanie:** wszystkie siedem zaakceptowanych usług PL na liście „zablokowane” konfiguracji generatora z zatwierdzonymi sumami SHA-256; wcześniejsze wersje na listach „poprzednie” z kopiami archiwalnymi o zgodnych sumach. Tymczasowy status fotografii RTG nie zwalnia podstrony z blokady; jej późniejsza wymiana wymaga osobnej akceptacji i kontrolowanej aktualizacji. Testy potwierdziły: obecność siedmiu zatwierdzonych sum, zgodność kopii archiwalnych, odmowę zapisu niezatwierdzonej wersji, poprawne działanie kontrolowanej aktualizacji, deterministyczność generatora, obowiązkowe metadane i ochronę katalogów. (4) **Zachowane wersje i zabezpieczenia:** archiwum zaakceptowanych wersji z P2.0–P2.3 z sumami kontrolnymi; dotychczasowe zabezpieczenia (D-149, D-154); kod generatora bez zmian w P2.3 (suma pliku identyczna jak przed P2.2). Wspólny arkusz `usluga.css` rozszerzony wyłącznie o modyfikatory hero dwóch nowych usług; regresja pięciu wcześniej zatwierdzonych usług po tej zmianie – 0 różnic.
- **Uzasadnienie:** Akceptacja aktualizacji linków i zablokowania nowych podstron przez właściciela; wyniki kontroli zakresu zmian, regresji wizualnej i testów generatora.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-163 – Formalne zamknięcie etapu P2.3
- **Data:** 2026-11-28
- **Obszar:** proces
- **Opis:** (1) **Zamknięcie P2.3.** Etap P2.3 (Stomatologia dziecięca i Diagnostyka RTG PL) zatwierdzony i zakończony; rozstrzygnięcia w D-160 (akceptacja podstron), D-161 (tymczasowa akceptacja fotografii RTG i odłożenie jej wymiany) i D-162 (kontrolowana aktualizacja linków siedmiu usług i zablokowanie wszystkich usług w generatorze). (2) **Wyniki testów końcowych** siedmiu zatwierdzonych usług PL po aktualizacji, w Chromium, Firefox i WebKit: treść, meta title i meta description zgodne z zatwierdzonymi źródłami; poprawna hierarchia nagłówków i semantyka list; aktywne linki między siedmioma usługami w podmenu, menu mobilnym i stopce, 0 rzeczywistych błędów linków; menu desktopowe i mobilne, obsługa klawiaturą, widoczny i niezasłonięty fokus; axe-core bez naruszeń WCAG 2.2 A/AA; walidacja HTML i CSS bez błędów; brak przewijania poziomego przy 320–1920 px; generator – 40 sprawdzeń bez błędów (deterministyczny, z działającą blokadą i kontrolowaną aktualizacją, z obowiązkowymi metadanymi i ochroną katalogów). Regresja wizualna przy ośmiu szerokościach (320, 390, 768, 1023, 1024, 1150, 1440 i 1920 px): 0 różnic siedmiu usług względem wersji zaakceptowanych; Endodoncja względem A2.4 – wyłącznie zaakceptowane odstępstwo paska prototypu (D-151 pkt 2). Warunkowe odstępstwo D-156 (kontrast tytułu Endodoncji w WebKit przy 1440 px, 4,43:1) – bez zmian zakresu, wynik poniżej progu nadal zapisany; odstępstwo nie obowiązuje dla nowych usług; brak nowych wyników poniżej wymagań projektowych. (3) **Siedem zatwierdzonych indywidualnych usług PL** – Endodoncja mikroskopowa, Stomatologia zachowawcza, Protetyka, Stomatologia estetyczna, Profilaktyka, Stomatologia dziecięca i Diagnostyka RTG (z tymczasową fotografią – D-161) – w katalogu testowym `podstrony-test/`, zablokowane w generatorze, nieprzeniesione; postęp PL – 7 z 8 zatwierdzonych stron (pozostaje strona zbiorcza „Usługi” – P2.4), EN – 0 z 8. (4) Harmonogram D-151 i harmonogram przenoszenia D-155 bez zmian. (5) Aktualna lista zadań odłożonych (`docs/WZORZEC_PODSTRON_USLUG.md`, pkt 7): optymalizacja fontów; urządzenia Apple i Safari (w tym listy z VoiceOver – D-154, kontrast hero Endodoncji – D-156); kontrast desktopowego hero PL strony głównej w WebKit; margines nagłówka PL w Firefoksie przy 1100 px; wymiana fotografii `rtg-hero.png` – obowiązkowo przed publikacją, z akceptacją nowej fotografii przez lekarza dentystę, nowymi kopiami WebP, kontrolą kadrowania, kontrastu i regresji oraz akceptacją właściciela (D-161). (6) Etap P2.4 rozpoczyna się po scaleniu PR z decyzjami D-160–D-163 i osobnej zgodzie właściciela.
- **Uzasadnienie:** Zrealizowane decyzje właściciela z 28.11.2026 i wyniki testów końcowych P2.3.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-164 – Akceptacja zbiorczej strony „Usługi” PL (etap P2.4, wariant B)
- **Data:** 2026-11-28
- **Obszar:** wygląd / treść
- **Opis:** (1) **Akceptacja końcowa** wygenerowanej zbiorczej strony „Usługi” PL – wariant B (kafelki fotograficzne) – na desktopie, tablecie i telefonie; adres docelowy `/uslugi`, lokalny prototyp z generatora P2 w katalogu testowym `kasiadent-prototypy/podstrony-test/uslugi.html` (konwencja `podstrony/uslugi.html`, D-149); źródło treści `content/uslugi_pl.md`. (2) **Treść i SEO (1:1, twarde spacje D-144 w HTML):** H1 „Usługi”; wprowadzenie „W gabinecie dr KASIA DENT w Redzie oferujemy opiekę stomatologiczną dla dorosłych i dzieci. Zakres usług obejmuje profilaktykę, diagnostykę oraz leczenie zębów z wykorzystaniem nowoczesnych metod i technologii.”; siedem kafelków w zatwierdzonej kolejności – Stomatologia zachowawcza, Endodoncja mikroskopowa, Protetyka, Stomatologia estetyczna, Profilaktyka, Stomatologia dziecięca, Diagnostyka RTG – z zatwierdzonymi opisami i odnośnikami do podstron według mapy URL; na każdym kafelku etykieta „Dowiedz się więcej” (`docs/UI_LABELS_PL_EN.md`, wariant C); meta title „Usługi stomatologiczne – Reda | dr KASIA DENT”; meta description „Poznaj zakres usług gabinetu dr KASIA DENT w Redzie: leczenie zębów, endodoncja mikroskopowa, protetyka, stomatologia estetyczna, profilaktyka i RTG.”. (3) **Struktura:** nagłówek i nawigacja prototypu D → granatowy baner z H1, bez fotografii → okruszki „Start › Usługi” (etykieta „Start” zgodnie z D-145) → wprowadzenie na tle #DCE7F7 → siedem kafelków → stopka D; mobilny pasek kontaktowy D; bez dodatkowych CTA, opinii, statystyk, wyróżników, FAQ, ikon i dekoracji. (4) **Parametry (arkusz `uslugi-zbiorcza.css`, wyłącznie tokeny D i zmienne `usluga.css`):** baner – tło #0B2147, padding pionowy 32/36 px (poniżej 768 px), 40/44 px (768–1023 px), 56/56 px (od 1024 px), kreska 56 × 2 px #6EA8FF z marginesem dolnym 16/20/22 px, H1 Source Serif 4 600 w kolorze białym – 32–38 px do 1023 px (`clamp(2rem, 1.2rem + 2.6vw, 2.375rem)`, interlinia 1,15) i `clamp(38px, calc(38px + (100vw - 1024px) * .02404), 48px)` od 1024 px (interlinia 1,14), wysokość banera 123 px (320–390 px), 150 px (768–1023 px), 179–191 px (1024–1920 px); okruszki – biały pas z linią dolną 1 px #C9D3E0 (jak podstrony usług); wprowadzenie – pas #DCE7F7 na całą szerokość ekranu, padding 32/34, 44/46 i 56/56 px, tekst Source Sans 3 20 px, interlinia 1,6, #1A2230, szerokość do 720 px, nazwa „dr KASIA DENT” niedzielona (konwencja D); siatka – kontener 1320 px z marginesem 20 px (poniżej 1100 px) i 40 px (od 1100 px), odstęp przed siatką 40/48/56 px, odstępy między kafelkami 24 px (1 kolumna), 32 × 24 px (2 kolumny) i 40 × 32 px (3 kolumny), odstęp przed stopką `clamp(64px, 4rem + 4vw, 128px)`; kafelek – biała karta, linia 1 px #C9D3E0, promień 4 px, bez cienia i gradientów, padding: nagłówek 22/24 px, opis 10/24 px, odnośnik 20/24/24 px; H2 Source Serif 4 600, 20,8 px, interlinia 1,25, #113269; opis Source Sans 3 18 px, interlinia 1,55, #5C6B80; „Dowiedz się więcej” 13,6 px, 600, wersaliki, odstęp liter 0,08 em, #113269, strzałka 18 px. (5) **Fotografie:** siedem fotografii hero podstron (D-148) w kopiach WebP, proporcje 3 : 2, `object-fit: cover`, kadry `object-position`: Stomatologia zachowawcza 100% 50%, Endodoncja mikroskopowa 90% 50%, Protetyka 88% 50%, Stomatologia estetyczna 100% 50%, Profilaktyka 100% 50%, Stomatologia dziecięca 85% 50%, Diagnostyka RTG 100% 50% (fotografia tymczasowa – D-161, D-167); `srcset` 640/960/1280/1600/1920 w, `sizes` `(min-width: 1320px) 614px, (min-width: 1100px) calc(52.2vw - 75px), (min-width: 1024px) calc(52.2vw - 54px), (min-width: 640px) calc(78.3vw - 50px), calc(157vw - 63px)`; `width`/`height` 3120 × 1328, `decoding="async"`, `loading="lazy"` od czwartego kafelka; główny obiekt każdej fotografii w kadrze przy wszystkich szerokościach. (6) **Układ:** 1 kolumna poniżej 640 px, 2 kolumny przy 640–1023 px, 3 kolumny od 1024 px; siódmy kafelek wyśrodkowany i tej samej szerokości (3 + 3 + 1 oraz 2 + 2 + 2 + 1); nagłówki, opisy i odnośniki wyrównane w rzędach (subgrid). (7) **Interakcje:** cały kafelek klikalny – jeden odnośnik (nazwa usługi w H2) rozciągnięty na kartę, jeden przystanek Tab, dostępna nazwa = nazwa usługi, „Dowiedz się więcej” i fotografia jako elementy wizualne; hover (kursor) – granatowa linia karty, fotografia ×1,03, strzałka +4 px; focus-visible – obrys 3 px #2563EB z odstępem 3 px wokół karty i stan jak przy hover; `prefers-reduced-motion: reduce` – bez przejść i powiększenia. (8) **Wszystkie odstępy bez zmian** – w tym przed pierwszym rzędem kafelków i między ostatnim kafelkiem a stopką. (9) **Dokumentacja wyglądu:** sześć zatwierdzonych plansz projektowych `p2-4-b-desktop.png`, `p2-4-b-tablet.png`, `p2-4-b-telefon.png`, `p2-4-b-kafelki.png`, `p2-4-b-responsywnosc.png`, `p2-4-b-spojnosc.png` oraz trzy końcowe plansze porównawcze `p2-4-final-porownanie-desktop.png`, `p2-4-final-porownanie-tablet.png`, `p2-4-final-porownanie-telefon.png` (lokalny raport podstron, `kasiadent-podstrony-raport/plansze/`).
- **Uzasadnienie:** Analiza sześciu plansz projektowych, raportu końcowego implementacji i trzech plansz porównawczych szkic B ↔ strona z generatora.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-165 – Implementacja, integracja i zabezpieczenia etapu P2.4
- **Data:** 2026-11-28
- **Obszar:** architektura / proces
- **Opis:** (1) **Rozszerzenie istniejącego generatora P2** (Python, biblioteka standardowa, bez nowych zależności i obowiązkowego build-stepu): opcja `--zbiorcza` (łączona z `--usluga`, PL/EN); osobny szablon zbiorczej strony i osobny arkusz `uslugi-zbiorcza.css` (utrzymywany ręcznie w katalogu testowym; reguły 1:1 z zatwierdzonego szkicu B); elementy wspólne – nagłówek, nawigacja, stopka i mobilny pasek – z tego samego szablonu D co podstrony usług; parser treści strony zbiorczej z kontrolą kompletu siedmiu usług i zgodności nazw z konfiguracją; kontrola wyniku (treść i metadane = Markdown, jeden odnośnik na kafelek, atrybuty fotografii, etykieta, H1 → H2) oraz wspólna część kontroli wydzielona z kontroli podstron usług – wynik dla usług bez zmian (potwierdzone bajt w bajt). Gotowość strony zbiorczej warunkuje aktywność odnośników „Usługi” na generowanych stronach. Konfiguracja przygotowana dla przyszłej strony `/en/services` (treść EN nieustalona – bez treści, HTML i projektu EN). Zachowane: deterministyczność, obowiązkowe metadane, kontrola zgodności z Markdown, ochrona katalogów (także katalogu szkicu B), blokady SHA-256 z odmową nadpisania, kontrolowana aktualizacja D-154, generowanie pojedynczych stron i wersji językowych. Treść generowana z `content/uslugi_pl.md` (przed dodaniem do repozytorium – z katalogu tymczasowego wskazanego w konfiguracji, ten sam plik). (2) **Kontrolowana aktualizacja odnośników siedmiu zatwierdzonych usług PL (D-154):** kopie siedmiu zatwierdzonych HTML z sumami SHA-256 → kandydaci w odrębnym katalogu testowym → pełny diff HTML: w każdej usłudze 12 zmienionych linii – wyłącznie usunięcie atrybutu `data-proto-etap="P2.4"` z sześciu odnośników do strony zbiorczej (menu, podmenu „Wszystkie usługi”, menu mobilne, menu mobilne „Wszystkie usługi”, okruszki, stopka); tekst stron bez zmian → kontrola odnośników (0 błędów) → regresja wizualna kandydatów (D-166) → zatwierdzone sumy w konfiguracji → zastąpienie plików przez generator → pliki końcowe identyczne bajt w bajt z przetestowanymi kandydatami. Odnośniki do stron kolejnych etapów i wersji EN bez zmian. Treść, metadane, fotografie, układ i style podstron usług bez zmian. (3) **Zabezpieczenia ośmiu stron PL:** lista „zablokowane” konfiguracji generatora – siedem usług z nowymi sumami SHA-256 (wersje z P2.3 na listach „poprzednie” z kopiami archiwalnymi o zgodnych sumach) oraz strona zbiorcza `podstrony-test/uslugi.html` (sha256 `7f50384327fec1e1d6832ea7d0dc60f66cfb5250629c78e6c28ee2f8c608fedb`); archiwum zaakceptowanych wersji (P2.0–P2.4) – 29 plików z sumami kontrolnymi; zatwierdzony szkic B i jego plansze zachowane bez zmian jako wzorzec referencyjny. (4) **Prototyp D bez zmian:** aktywacja jego odnośników do zbiorczej strony „Usługi” – w etapie P2.5.
- **Uzasadnienie:** Akceptacja końcowej implementacji przez właściciela; wyniki kontroli zakresu zmian, porównań, testów generatora i zgodności sum kontrolnych.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-166 – Wyniki testów i formalne zamknięcie etapu P2.4
- **Data:** 2026-11-28
- **Obszar:** proces
- **Opis:** (1) **Zamknięcie P2.4.** Etap P2.4 (zbiorcza strona „Usługi” PL) zatwierdzony i zakończony; rozstrzygnięcia w D-164 (akceptacja strony), D-165 (implementacja, integracja i zabezpieczenia) i D-167 (zadanie RTG). Zakres testów ograniczony decyzją właściciela z 28.11.2026; zakończone testy nie były powtarzane. (2) **Testy wykonane w zestawie końcowym:** strona zbiorcza w Chromium (23 sprawdzenia OK, jeden wynik kontroli CLS – pkt 5), Firefox (21 OK) i WebKit (21 OK): treść i SEO = `content/uslugi_pl.md`, jeden H1 i siedem H2, kompletność i kolejność kafelków, fotografie (ładowanie, `srcset`, `sizes`), układ przy 12 szerokościach 320–1920 px z granicami 639/640 i 1023/1024 px, czytelność przy 320 px, klikalność fotografii, nagłówka, opisu i „Dowiedz się więcej” (28 punktów), klawiatura (7/7 przystanków z widocznym i niezasłoniętym fokusem), dostępne nazwy, hover, focus-visible, prefers-reduced-motion, kontrast, menu desktopowe i mobilne, okruszki, stopka, mobilny pasek, axe-core bez naruszeń reguł WCAG 2.2 A/AA sprawdzanych automatycznie; strona siedmiu usług w Chromium – 154 OK, 0 błędów (w tym sześć aktywnych odnośników do strony zbiorczej w każdej usłudze). (3) **Wykorzystane wcześniejsze wyniki P2.4:** porównanie zatwierdzonego szkicu B ze stroną z generatora w Chromium, Firefox i WebKit przy 12 szerokościach (dwa niezależne wczytania) – z paskiem prototypu ukrytym w obu stronach 0 różnic, fotografie załadowane we wszystkich wczytaniach, żaden zrzut nie wymagał ponowienia; regresja siedmiu kandydatów w trzech przeglądarkach przy ośmiu szerokościach – 0 różnic względem wersji z P2.3, Endodoncja względem A2.4 wyłącznie zaakceptowane odstępstwo paska prototypu; test generatora – 54/54; walidacja HTML i CSS – 0 błędów; kontrola zakresu diff – 0 błędów; kontrola odnośników – 0 błędów; zgodność sum kontrolnych. Wyniki zakończone przed ograniczeniem zakresu i zachowane: strona siedmiu usług w Firefox (119 OK) i WebKit (118 OK), dostępność siedmiu usług w Chromium (78 OK). (4) **Pominięte decyzją właściciela:** dostępność siedmiu usług w Firefox i WebKit; ponowna regresja wizualna plików końcowych (identycznych bajt w bajt z przetestowanymi kandydatami). (5) **Zaakceptowane różnice wyłącznie technicznego paska prototypu:** w pełnej stronie różnice tylko w pasie paska (oznaczenie robocze szkicu i strony z generatora); przy 639 i 640 px pasek strony z generatora o jeden wiersz wyższy (+23 px) z przesunięciem pozostałej części strony; CLS 0,032 przy 390 px w Chromium – źródło: zmiana liczby wierszy paska przy podmianie fontu (fotografie nie powodują przesunięć układu). Odstępstwo dotyczy wyłącznie technicznego paska prototypu, którego nie będzie na stronie produkcyjnej, i nie stanowi ogólnego obniżenia wymagań jakościowych. Warunkowe odstępstwo D-156 bez zmian; nie dotyczy strony zbiorczej. (6) **Stan:** PL – 8/8 formalnie zaakceptowanych stron usług (siedem podstron usług i zbiorcza strona „Usługi”), EN – 0/8; strony PL pozostają w katalogu testowym do etapu P2.5 (D-155). (7) Wyniki automatyczne nie stanowią deklaracji pełnej zgodności z WCAG; testy na urządzeniach Apple i z VoiceOver – na liście zadań odłożonych. (8) Etap P2.5 rozpoczyna się po scaleniu PR z decyzjami D-164–D-169 i osobnej zgodzie właściciela.
- **Uzasadnienie:** Raport końcowy P2.4, zachowane wyniki testów i plansze porównawcze; decyzja właściciela z 28.11.2026.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-167 – Aktualizacja zadania odłożonego: wymiana fotografii RTG obejmuje stronę zbiorczą i przyszłą wersję EN
- **Data:** 2026-11-28
- **Obszar:** materiały graficzne / proces
- **Opis:** (1) Istniejące zadanie z D-161 zostaje rozszerzone – bez tworzenia drugiego zadania dotyczącego tej samej fotografii. Obowiązkowa wymiana fotografii `rtg-hero.png` przed publikacją strony PL obejmuje: hero podstrony „Diagnostyka RTG” PL; kafelek „Diagnostyka RTG” na zbiorczej stronie „Usługi” PL; odpowiednie elementy przyszłej wersji EN (hero podstrony i kafelek strony „Services”), jeżeli będą już istniały. (2) Wymogi bez zmian: poprawność anatomiczna obrazu RTG; akceptacja nowej fotografii przez lekarza dentystę; przygotowanie nowych kopii WebP; kontrola kadrowania (hero i kafelek) oraz kontrastu; regresja wszystkich stron wykorzystujących fotografię; przedstawienie wyniku do osobnej akceptacji właściciela; zmiana zaakceptowanych stron wyłącznie kontrolowaną aktualizacją (D-154). (3) Obecna fotografia pozostaje tymczasowo zaakceptowana wizualnie, bez potwierdzenia poprawności anatomicznej; nie wymienia się jej bez osobnej decyzji. Pozostałe ustalenia D-161 bez zmian.
- **Uzasadnienie:** Wykorzystanie fotografii RTG także w kafelku zbiorczej strony „Usługi” (D-164).
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona; częściowo zastąpiona przez D-310 w zakresie obowiązku wymiany fotografii przed publikacją

### D-168 – Strategia testowania A/B/C
- **Data:** 2026-11-28
- **Obszar:** proces
- **Opis:** (1) **Poziom A – drobna zmiana** (dokumentacja, metadane, odnośniki, drobne zmiany techniczne): testowanie wyłącznie zmienionych elementów; Chromium, jeżeli potrzebny jest test przeglądarkowy; 1–2 reprezentatywne szerokości; kontrola diff, treści, odnośników i sum kontrolnych odpowiednio do zakresu; dostępność tylko w zakresie, na który wpływa zmiana; bez pełnej regresji serwisu i Lighthouse. Zmiany wyłącznie dokumentacyjne nie wymagają testów przeglądarkowych. (2) **Poziom B – nowa podstrona lub komponent:** Chromium, Firefox i WebKit; 3–5 reprezentatywnych szerokości z uwzględnieniem istotnych progów; testy treści, SEO, odnośników i funkcjonalności; podstawowe testy dostępności; regresja nowej strony i elementów rzeczywiście objętych zmianą; Lighthouse tylko w uzasadnionych przypadkach. (3) **Poziom C – przed publikacją lub przy istotnej zmianie wspólnej architektury:** Chromium, Firefox i WebKit; 8–10 reprezentatywnych szerokości; pełna regresja odpowiedniego zakresu serwisu; testy integracyjne; pełny audyt dostępności; Lighthouse; wymagane testy na rzeczywistych urządzeniach przed publikacją. Także na poziomie C wykorzystuje się wcześniejsze wyniki, jeżeli pozostają aktualne. Liczby przeglądarek i szerokości są zakresami domyślnymi, a nie sztywnym obowiązkiem niezależnym od charakteru zmiany. (4) **Zasady oszczędnego testowania:** (a) testuje się przede wszystkim to, co rzeczywiście zostało zmienione; (b) przed uruchomieniem testów sprawdza się dostępność aktualnych wcześniejszych wyników; (c) nie powtarza się pozytywnie zakończonych testów, jeżeli pliki, zależności i istotne warunki testowe pozostają niezmienione; (d) identyczność przetestowanych kandydatów z plikami końcowymi potwierdza się sumami kontrolnymi – przy równoważnych zasobach i warunkach działania nie powtarza się pełnej regresji; (e) zmiana wspólnego komponentu wymaga analizy rzeczywistego zakresu oddziaływania, a nie automatycznego testowania całego serwisu; (f) nie generuje się ponownie istniejących plansz bez konkretnej potrzeby; (g) nie rozbudowuje się infrastruktury testowej ani raportowej bez uzasadnienia; (h) przed kosztownymi testami przedstawia się właścicielowi zakres, liczbę przebiegów, uzasadnienie, możliwość wykorzystania wcześniejszych wyników i szacowany czas, a następnie czeka się na akceptację; (i) nie rozszerza się zatwierdzonego zakresu kosztownych testów bez kolejnej zgody; (j) w raportach rozróżnia się nowe wyniki, wykorzystane wcześniejsze wyniki i pominięte testy; (k) nie obniża się wymagań jakościowych, dostępności, bezpieczeństwa ani poprawności działania. Celem jest ograniczenie czasu pracy i zużycia tokenów przez eliminację czynności redundantnych. (5) **Zastąpione wcześniejsze wymagania** – wyłącznie w zakresie liczby przeglądarek, szerokości, zakresu i częstotliwości testów (treść i statusy historycznych wpisów bez zmian, pozostałe ustalenia tych decyzji obowiązują): D-150 pkt 2 (zakres testów etapu „P2.6 – testy końcowe i zamknięcie P2”) i pkt 4 (rozszerzone testy regresji przy zmianach wspólnych elementów i na zakończenie P2); D-151 pkt 5 („P2.5” – rozszerzone testy regresji; „P2.8” – zakres testów końcowych) i pkt 6 (rozszerzone testy regresji przy zmianach wspólnych elementów); D-154 pkt 2 – w procedurze kontrolowanej aktualizacji wymóg regresji wizualnej w Chromium, Firefox i WebKit przy ośmiu szerokościach zastępuje regresja w zakresie odpowiednim do poziomu A/B/C (pozostałe kroki procedury – kopia archiwalna z sumą, kandydat w odrębnym katalogu, pełny diff i kontrola zakresu, kontrola odnośników, zatwierdzona suma, zastąpienie przez generator, potwierdzenie identyczności – bez zmian). Bez zmian pozostają m.in.: D-015 (rozszerzone testy na urządzeniach i w przeglądarkach przed publikacją – element poziomu C), D-016 (cel Lighthouse co najmniej 90 – weryfikowany na poziomie C), D-148 pkt 5 (progi kontrastu tytułu), D-156 oraz wymagania WCAG 2.2 AA. (6) Zasada obowiązuje od etapu P2.5; zwięzłe odwołanie – `CLAUDE.md` pkt 11 i `docs/WZORZEC_PODSTRON_USLUG.md` pkt 5.
- **Uzasadnienie:** Doświadczenia etapów P2.0–P2.4: wielokrotne pełne przebiegi testów przy zmianach o ograniczonym zakresie; potrzeba ograniczenia czasu i zużycia tokenów bez obniżania jakości.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-169 – Zmiana harmonogramu projektu: najpierw kompletna strona PL i jej publikacja, następnie wersja EN
- **Data:** 2026-11-28
- **Obszar:** proces
- **Opis:** (1) **Decyzja:** najpierw przygotowuje się kompletną stronę internetową w języku polskim i publikuje ją na hostingu; prace nad wersją angielską rozpoczynają się dopiero po publikacji wersji PL. (2) **Kolejność dalszych prac:** 1. P2.4 – formalne zamknięcie zbiorczej strony „Usługi” PL i PR H; 2. P2.5 – zamknięcie i integracja kompletu stron usług PL; 3. Kontakt PL; 4. Cennik PL; 5. Blog PL; 6. O mnie PL; 7. pozostałe elementy wymagane do kompletności strony PL – po osobnym uzgodnieniu z właścicielem; 8. przygotowanie kompletnej strony PL do publikacji; 9. publikacja strony PL na hostingu; 10. dopiero po publikacji PL – rozpoczęcie prac nad wersją EN. Kolejność Kontakt → Cennik → Blog → O mnie jest zatwierdzona i nie podlega zmianie bez decyzji właściciela. (3) Zakładka „Pierwsza wizyta” pozostaje w zakresie kompletnej strony PL; jej miejsce w harmonogramie wymaga osobnej akceptacji właściciela. (4) **P2.5** obejmuje: kompletność i integrację ośmiu stron usług PL, integrację nawigacji, aktualizację odnośników prototypu D do zbiorczej strony „Usługi” oraz przygotowanie bezpiecznego przeniesienia stron zgodnie z D-155 (etap 1); testy – według strategii A/B/C (D-168), z wykorzystaniem istniejących wyników. (5) **Wersja EN:** etapy P2.6 (Endodoncja EN), P2.7 (pozostałe podstrony EN i „Services”) i P2.8 (testy końcowe i integracja PL/EN) zostają odłożone do czasu publikacji strony PL – nie są usuwane. Zachowane bez zmian: istniejące treści EN, mapa URL PL/EN, przygotowana architektura (w tym obsługa wersji EN w generatorze), zatwierdzone zasady nawigacji i wielojęzyczności. (6) Przed publikacją PL należy osobno uzgodnić sposób działania przełącznika języka, tak aby użytkownicy nie trafiali na niedokończone strony EN; decyzja o wyglądzie i funkcjonalności przełącznika nie jest podejmowana teraz. (7) Przed publikacją PL należy uwzględnić wszystkie obowiązkowe zadania odłożone (w tym D-161 i D-167), integracje, SEO, optymalizację, kwestie prawne i testy końcowe (poziom C, D-168); szczegółowy plan publikacji – osobno. Hosting i technologia kolejnych podstron nie są teraz wybierane. (8) **Częściowo zastąpione:** D-151 pkt 3 i pkt 5 – w zakresie terminu prac EN (dotychczas bezpośrednio po P2.5; obecnie po publikacji strony PL) i kolejności etapów P2.6–P2.8; D-155 pkt 2 i pkt 3 – etap 2 (przeniesienie podstron EN) i P2.8 (testy 16 podstron) odłożone do czasu po publikacji PL; etap 1 (po P2.5) bez zmian; dotychczasowe oznaczenia etapów kolejnych stron w prototypach i raporcie (P3–P7) nie wyznaczają kolejności prac – obowiązuje kolejność z pkt 2. Treść i statusy historycznych decyzji bez zmian; pozostałe wymagania jakościowe, architektura, zabezpieczenia i procedury akceptacji obowiązują.
- **Uzasadnienie:** Priorytet szybszego uruchomienia kompletnej polskiej strony gabinetu.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zastąpiona przez D-296 (w zakresie kolejności publikacji; treść historyczna bez zmian, D-300 pkt 5)

### D-170 – Akceptacja mechanizmu integracji i przeniesienia stron Usług PL
- **Data:** 2026-11-28
- **Obszar:** proces / prototypy
- **Opis:** (1) **Kopiowanie zamiast przenoszenia.** Zaakceptowane strony usług PL są kopiowane bajt w bajt z `kasiadent-prototypy/podstrony-test/`, który pozostaje katalogiem roboczym generatora P2 (D-149, D-154). Katalogiem docelowym zaakceptowanych prototypów jest `kasiadent-prototypy/podstrony/` (chroniony przed zapisem generatora). Kolejne zmiany zaakceptowanych stron: generator → kontrolowana aktualizacja (D-154) → ponowne skopiowanie za osobną zgodą właściciela. (2) **Mechanizm** `kasiadent-podstrony-raport/narzedzia/przenies-p2-5.py` (Python, wyłącznie biblioteka standardowa): tryb domyślny – dry-run bez zmian plików; dokładny manifest (13 pozycji: 9 nowych plików, 1 zastąpienie, 1 modyfikacja, 2 pliki bez zmian) z sumami SHA-256 przed operacją i oczekiwanymi po niej; kontrola kompletności; zgodność sum źródeł z sumami zatwierdzonymi (blokady generatora i kopie archiwalne arkuszy); wykrywanie konfliktów (istniejący cel nowego pliku, cel o nieoczekiwanej sumie, istniejące katalogi archiwum i kopii) z odmową wykonania; ochrona przed nadpisaniem; kontrola zakresu zmian `podstrony/index.html` (wyłącznie usunięcie atrybutów `data-proto-etap="P2"` w odnośnikach do zatwierdzonych stron); statyczna kontrola odnośników i zasobów stron PL i EN. (3) **Wykonanie (`--wykonaj`):** ponowna kontrola → kopie zapasowe zmienianych plików (`index.html`, S1 PL) i dziennik operacji z manifestem → archiwizacja S1 PL z sumą SHA-256 i opisem → kopiowanie nowych plików → zastąpienie S1 → zapis `index.html` → kontrola na rzeczywistych plikach docelowych (sumy, identyczność ze źródłami, zakres diff `index.html`, pliki chronione, odnośniki i zasoby). (4) **Przywracanie (`--przywroc`)** na podstawie dziennika, kopii zapasowych i sum – również po częściowo wykonanej lub przerwanej operacji, w tym gdy przerwanie nastąpiło po zmianie pliku, a przed zapisaniem kroku w dzienniku. Pliki dodane i zmienione są przenoszone do `kasiadent-prototypy/wycofane-p2-5-<data-czas>/`, zmienione pliki są przywracane z kopii; pliki nie są usuwane; na końcu weryfikacja sum stanu sprzed operacji i plików chronionych. (5) **Próba na kopii tymczasowej (28.11.2026) – pięć wariantów, wszystkie pozytywne** (stan `podstrony/` po przywróceniu identyczny ze stanem początkowym, źródła bez zmian, pliki przeniesione do katalogu wycofanych): a) pełne wykonanie i przywrócenie; b) przerwanie w trakcie kopiowania (po piątym pliku, przed zapisem dziennika); c) przerwanie po zastąpieniu S1, przed zapisem dziennika; d) jak c), z symulowanym częściowym zapisem `index.html`; e) przerwanie po zapisie `index.html`, przed zapisem dziennika. Pierwsze podejście do próby zatrzymały kontrole wstępne z powodu niekompletnej kopii tymczasowej (brak strony raportu, do której prowadzi pasek prototypu) – bez zmian plików; uzupełniono kopię, nie skrypt. (6) **Zabezpieczenia opcji testowych:** `--katalog-glowny` (próba na kopii) odmawia wskazania rzeczywistego katalogu; `--test-przerwij` (symulowane przerwanie) działa wyłącznie z `--katalog-glowny`; plik wyniku wykonania jest zapisywany wyłącznie dla rzeczywistego katalogu. (7) **Lokalizacje (poza repozytorium):** skrypt – `kasiadent-podstrony-raport/narzedzia/przenies-p2-5.py`; archiwum S1 PL – `kasiadent-prototypy/archiwum/2026-11-p2-5-s1-endodoncja-pl/` (`podstrony/uslugi/leczenie-kanalowe-pod-mikroskopem.html`, `SUMY-SHA256.txt`, `CZYTAJ.txt`); kopie zapasowe i dziennik – `kasiadent-podstrony-raport/narzedzia/kopie-przed-p2-5-przeniesienie/` (`index.html`, `leczenie-kanalowe-pod-mikroskopem.html`, `dziennik.json`); wyniki – `kasiadent-podstrony-raport/narzedzia/wynik-p2-5-*`. (8) **Ograniczenia:** ponowne `--wykonaj` odmawia działania, ponieważ pliki docelowe, archiwum i kopie zapasowe już istnieją (ochrona przed nadpisaniem); po ewentualnym przywróceniu ponowne wykonanie wymaga decyzji o nazwach istniejących katalogów archiwum i kopii; skrypt obsługuje wyłącznie zatwierdzony manifest P2.5 – kolejne kopiowanie wymaga nowego manifestu i osobnej zgody. (9) **Zaakceptowane poprawki po wykonaniu:** plik `SUMY-SHA256.txt` archiwum, zapisany z końcami wierszy CRLF, był nieczytelny dla `sha256sum -c` – przepisany z LF (treść i suma S1 bez zmian, suma potwierdzona); w skrypcie poprawiono zapis tego pliku oraz wprowadzono datowane nazwy wyników kolejnych dry-run (D-172 pkt 5); błąd składni powstały przy pierwszej poprawce skryptu usunięto przed dalszym użyciem. Po wykonaniu skrypt zmienił się wyłącznie w zapisie plików wynikowych. (10) **Zgodność z D-155:** mechanizm realizuje etap 1 (archiwizacja S1 PL, przeniesienie kompletu stron usług PL ze wspólnymi arkuszami i zasobami, weryfikacja linków i zasobów; S1 EN – do etapu 2); każde kolejne przeniesienie wymaga osobnej zgody właściciela.
- **Uzasadnienie:** Bezpieczna i odwracalna integracja zaakceptowanych stron w katalogu docelowym przy zachowaniu katalogu roboczego generatora.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-171 – Akceptacja integracji ośmiu stron Usług PL
- **Data:** 2026-11-28
- **Obszar:** prototypy / podstrony usług
- **Opis:** (1) Osiem zaakceptowanych stron usług PL – zbiorcza strona „Usługi” oraz Stomatologia zachowawcza, Endodoncja mikroskopowa, Protetyka, Stomatologia estetyczna, Profilaktyka, Stomatologia dziecięca i Diagnostyka RTG – znajduje się w katalogu docelowym `kasiadent-prototypy/podstrony/` (operacja P2.5.2, 28.11.2026, mechanizm D-170). (2) **Zakres:** 9 nowych plików (`uslugi.html`, sześć stron usług w `uslugi/`, `assets/css/usluga.css`, `assets/css/uslugi-zbiorcza.css`); 1 zastąpiony plik – S1 Endodoncji PL `uslugi/leczenie-kanalowe-pod-mikroskopem.html` (SHA-256 `e6c125ea…` → wersja A2.4 z generatora `d3500e5b…`), po archiwizacji (D-170 pkt 7); 1 zmodyfikowany plik – `podstrony/index.html` (`ad180254…` → `22c9281e…`). (3) Zgodność skopiowanych plików ze źródłami w `podstrony-test/` i z sumami zatwierdzonymi (blokady generatora, kopie archiwalne arkuszy) potwierdzona sumami SHA-256 rzeczywistych plików docelowych. (4) `podstrony/index.html` zaktualizowany wyłącznie przez usunięcie 31 atrybutów `data-proto-etap="P2"` z odnośników do zatwierdzonych stron (31 zmienionych wierszy: „Usługi” i „Wszystkie usługi” – 6; sześć usług po 4 odnośniki; Stomatologia zachowawcza – dodatkowo 1 odnośnik w treści; Endodoncja – aktywna wcześniej); brak stylów dla atrybutu – wygląd bez zmian. (5) **Bez zmian (potwierdzone sumami, 18 plików chronionych):** oryginalny `d/index.html` (zatwierdzony prototyp D, szablon generatora); S1 EN (`podstrony/en/services/root-canal-treatment.html`); strona główna EN (`podstrony/en/index.html`); wcześniejsze szkice (`podstrony/szkice/`, 15 plików). Bez zmian także: wspólne `assets/css/podstrony.css` i `assets/js/podstrony.js` (identyczne bajt w bajt ze źródłami); katalog roboczy `podstrony-test/`; zatwierdzony szkic B `szkice-p2-4/` (poza manifestem). (6) Fotografie WebP (42 pliki w `hero/zoptymalizowane/`), fonty, logotypy, `d/style.css`, `shared/proto.js` i pozostałe zasoby wykorzystane z istniejących lokalizacji – bez ponownego kopiowania. (7) Techniczny napis „PODSTRONY-TEST” w pasku prototypu zachowany (pliki identyczne ze źródłami). (8) Blokady generatora 8/8 zachowane: generator w trybie bez zapisu – 8 stron, sumy równe blokadom; kontrola zgodności – 8/8. (9) Bez zmian zatwierdzonego wyglądu, treści, SEO i fotografii.
- **Uzasadnienie:** Zakończenie fazy stron usług PL i udostępnienie kompletu w katalogu zaakceptowanych prototypów.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-172 – Wyniki testów i formalne zamknięcie etapu P2.5
- **Data:** 2026-11-28
- **Obszar:** proces / testy
- **Opis:** (1) **Strategia (D-168):** poziom A z ukierunkowanym testem integracyjnym; skopiowane pliki są identyczne bajt w bajt z wersjami przetestowanymi i zatwierdzonymi w P2.0–P2.4 (sumy SHA-256). (2) **Nowe wyniki:** dry-run przed wykonaniem (dwukrotnie, w tym bezpośrednio przed operacją) – brak konfliktów, sumy zgodne; próba przywracania – 5/5 wariantów pozytywnych (D-170 pkt 5); kontrola po wykonaniu na rzeczywistych plikach docelowych – sumy, identyczność ze źródłami, zakres diff `index.html` (31 wierszy), 18 plików chronionych bez zmian; statyczna kontrola stron PL i EN w `podstrony/` – 203 zasoby i 338 aktywnych odnośników do istniejących stron, 0 braków; 289 odnośników to zapowiedzi kolejnych etapów (`data-proto-etap`), 44 – odnośniki zewnętrzne i kotwice; generator bez zapisu i kontrola blokad – 8/8; test Chromium (`test-p2-5-integracja.cjs`, Chrome 158) przy 390 i 1440 px, 11 stron: strona główna PL, „Usługi”, siedem usług, strona główna EN, S1 Endodoncji EN. (3) **Wynik końcowy Chromium – 4/4 OK:** brak błędów HTTP, błędów konsoli i nieudanych żądań; wszystkie arkusze i fotografie załadowane (w tym `loading="lazy"` po przewinięciu); brak zapowiedzi etapu P2 na 9 stronach PL; 10/10 przejść nawigacyjnych: strona główna → „Usługi” (menu), → kafelek „Protetyka”, → stopka „Stomatologia dziecięca”; „Usługi” → kafelek „Diagnostyka RTG”; okruszki „Usługi” i „Start”; S1 Endodoncji EN → przełącznik PL → Endodoncja PL (A2.4); Endodoncja PL → przełącznik EN → S1 EN; menu mobilne 390 px → „Usługi” oraz podmenu → „Profilaktyka”. (4) **Dwa przebiegi Chromium zamiast jednego.** Pierwszy przebieg (43 s; 2 OK, 2 BŁĄD) zawierał dwa błędne założenia testu, nie błędy stron: a) test oczekiwał na Endodoncji PL przełącznika EN z zapowiedzią etapu, podczas gdy zatwierdzona strona od P2.0 prowadzi do istniejącej S1 EN; b) test uznał za błąd jedno żądanie fotografii `protetyka-konsultacja-1280.webp` anulowane (`net::ERR_ABORTED`) przez kliknięcie przejścia w trakcie ładowania strony. Po poprawieniu oczekiwań (przełącznik → S1 EN; żądania anulowane przez nawigację w teście przejść liczone osobno, informacyjnie; przy ładowaniu stron nadal traktowane jako błąd) drugi przebieg (41 s) – 4/4 OK, 1 żądanie anulowane przez nawigację. Wyniki obu przebiegów zachowane: `kasiadent-podstrony-raport/narzedzia/wynik-p2-5-integracja-pierwotny.txt` i `wynik-p2-5-integracja.txt`. (5) **Zaakceptowane odstępstwo – wyniki dry-run:** kontrolny dry-run po wykonaniu (oczekiwane konflikty – potwierdzenie ochrony przed nadpisaniem) nadpisał pliki wyników dry-run sprzed wykonania; zachowano je pod nazwami `*-po-wykonaniu`, wynik sprzed wykonania odtworzono z wydruku konsoli (`wynik-p2-5-dry-run-przed-wykonaniem.txt`; pełny manifest z sumami – w dzienniku operacji); kolejne dry-run zapisują wyniki z datą i godziną w nazwie. (6) **Wykorzystane wcześniejsze wyniki:** testy, regresja wizualna, dostępność i walidacja stron z P2.0–P2.4 (Chromium, Firefox, WebKit) – pliki identyczne. **Pominięte celowo:** regresja wizualna, Firefox i WebKit, pełne testy dostępności, Lighthouse, walidacja HTML/CSS, pełne testy generatora i nowe plansze – pliki i zasoby bez zmian względem wersji przetestowanych. (7) **Przełącznik języka** – działanie bez zmian do czasu przygotowania publikacji PL (D-169 pkt 6): Endodoncja PL prowadzi do istniejącej S1 EN; pozostałe usługi i strona „Usługi” pokazują zapowiedź etapu. (8) **P2.5 zatwierdzony i formalnie zakończony; etap 1 z D-155 zakończony.** Etap 2 (EN) i P2.8 – odłożone do czasu publikacji strony PL (D-169). (9) **Stan:** PL – 8/8 stron usług zaakceptowanych i zintegrowanych w `podstrony/`; EN – 0/8 nowych zaakceptowanych stron (S1 EN i strona główna EN bez zmian), prace odłożone do czasu publikacji PL (D-169). (10) **Obowiązkowe zadania odłożone przed publikacją PL – bez zmian**, w szczególności: weryfikacja kontrastu hero Endodoncji w Safari na urządzeniu Apple i ponowna ocena warunkowego odstępstwa (D-156); wymiana fotografii `rtg-hero.png` – hero Diagnostyki RTG PL, kafelek strony „Usługi” PL i przyszłe elementy EN (D-161, D-167); ustalenie działania przełącznika języka (D-169 pkt 6); testy końcowe poziomu C (D-168). (11) **Następne zadanie:** Kontakt PL – po scaleniu PR I i osobnej zgodzie właściciela. Harmonogram D-169 bez zmian: Kontakt → Cennik → Blog → O mnie → pozostałe wymagane elementy PL → przygotowanie do publikacji → publikacja PL → dopiero potem EN; miejsce zakładki „Pierwsza wizyta” – do osobnej decyzji właściciela.
- **Uzasadnienie:** Potwierdzenie poprawności integracji przy wykorzystaniu wcześniejszych wyników i zakończenie fazy stron usług PL.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT)
- **Status:** Zatwierdzona

### D-173 – Kontakt PL: treść i dane kontaktowe
- **Data:** 2026-11-28
- **Obszar:** treść / Kontakt
- **Opis:** (1) **Korekty `content/kontakt_pl.md`** (wyłącznie cztery): „ok 8min.” → „ok. 8 min.”; „na[ Google Maps]” → „na [Google Maps]”; „przy ul. Osadnicza 3/B33” → „przy ul. Osadniczej 3/B33”; „Email:” → „E-mail:”. Pozostała treść, struktura, odnośniki i metadane (`metaTitle`, `metaDescription`) bez zmian. (2) Wiersz zastępczy logo pozostaje w Markdown, ale nie jest wyświetlany; bez dodatkowego logo w treści Kontaktu; logo w nagłówku i stopce – bez zmian. Nazwa „dr KASIA DENT” – pierwszy wiersz bloku adresowego. (3) Godziny przyjęć: poniedziałek 9:00–18:00, czwartek 13:00–19:00 (decyzja 53, D-038) – bez informacji o innych dniach, bez „nieczynne” i bez wskaźnika „otwarte teraz”. (4) Telefon: link `tel:` na urządzeniach mobilnych, zwykły tekst na komputerze (D-036, D-097, D-145); e-mail – standardowy link `mailto:` działający bez JavaScriptu, bez zaciemniania (doprecyzowanie D-084). (5) Zatwierdzone informacje o dojeździe, parkingach, leczeniu prywatnym i płatnościach – bez zmian; płatności tekstem, bez logotypów operatorów. (6) Pierwsza wersja PL bez fotografii gabinetu i wejścia, bez zdjęć stockowych i obrazów AI wnętrza, bez pustych miejsc na przyszłe fotografie (D-182 – TO DO LATER). Szczegóły: `docs/WZORZEC_KONTAKTU.md` pkt 1.
- **Uzasadnienie:** Poprawność językowa i techniczna zatwierdzonej treści bez zmiany jej zakresu.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – K1, K2
- **Status:** Zatwierdzona

### D-174 – Kontakt PL: kompozycja wizualna – wariant A
- **Data:** 2026-11-28
- **Obszar:** wygląd / Kontakt
- **Opis:** (1) Ostateczna akceptacja jednego wariantu A – klasyczny układ inspirowany funkcjonalnie i kompozycyjnie stroną OWS Stomatologia (bez przejmowania jej kolorystyki, fontów i identyfikacji), spójny z prototypem D i stronami Usług; wariant B i inne koncepcje – odrzucone. (2) Kolejność: nagłówek i nawigacja z aktywną zakładką Kontakt → granatowy baner H1 „Kontakt” bez fotografii (wzorzec strony „Usługi”) → okruszki „Start › Kontakt” → sekcja kontaktowa: na komputerze dane kontaktowe i godziny przyjęć po lewej, formularz „Napisz do nas” po prawej (kolumny 5 : 7, odstęp 64 px, lewa kolumna bez mechanizmu sticky) → sekcja „Jak do nas dojechać?” (opis, kolumny „Komunikacją miejską” i „Samochodem”, przycisk „Wyznacz trasę” wyrównany do lewej, jasne tło) → mapa Google na pełną szerokość bezpośrednio nad stopką → stopka. Tablet: dane i godziny obok siebie, formularz poniżej na pełną szerokość kontenera; telefon: jedna kolumna. Przyciski „Umów wizytę” i „Umów się na wizytę” na stronie Kontakt prowadzą do bloku danych kontaktowych bez przeładowania. Wspólne komponenty (nagłówek, menu, stopka, dolny pasek, typografia, paleta, przyciski, okruszki, kontener) – bez zmian. (3) **Częściowo zastąpione:** D-115 – wyłącznie w zakresie kolejności i rozmieszczenia elementów (dotychczas: telefon i adres, godziny, mapa, formularz; obecnie: dane i godziny obok formularza, następnie dojazd, mapa na końcu strony nad stopką). W mocy pozostaje: telefon i adres przed godzinami przyjęć oraz dane kontaktowe i godziny przed mapą; treść i status D-115 bez zmian. Szczegóły: `docs/WZORZEC_KONTAKTU.md` pkt 2.
- **Uzasadnienie:** Szybkie odnalezienie telefonu, adresu i godzin; formularz w zasięgu wzroku; mapa jako uzupełnienie dojazdu.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – K2, K3
- **Status:** Zatwierdzona

### D-175 – Kontakt PL: parametry wizualne projektu K3
- **Data:** 2026-11-28
- **Obszar:** wygląd / Kontakt
- **Opis:** Zaakceptowane parametry (komputer / tablet / telefon): nazwa gabinetu 28 / 26 / 24 px; numer telefonu 32 / 28 / 26 px (największy element danych, granat); nagłówek „Godziny przyjęć:” – semantyczny H2 w stylu H3 podstron usług, 20,8 px na komputerze i tablecie, 19 px na telefonie; pola jednowierszowe 50 px; pole wiadomości 140 px z powiększaniem w pionie; odstęp między polami 16 px; przycisk wysyłania na pełną szerokość na telefonie; gwiazdki przy polach obowiązkowych ze zdaniem wyjaśniającym; kolory błędów #B42318 i #FDECEA – wyłącznie w formularzu; ramka pola z błędem 2 px; mapa 500 / 420 / 360 px. Wiążący zestaw parametrów i stanów formularza: `docs/WZORZEC_KONTAKTU.md` pkt 3.
- **Uzasadnienie:** Większe znaczenie danych kontaktowych i lepsze proporcje kolumn (K3).
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – K2, K3
- **Status:** Zatwierdzona

### D-176 – Kontakt PL: formularz kontaktowy – teksty i działanie
- **Data:** 2026-11-28
- **Obszar:** formularz / Kontakt
- **Opis:** (1) Zatwierdzone teksty formularza (K2, z dwiema korektami K3) – pełny wykaz w `docs/WZORZEC_KONTAKTU.md` pkt 4, w tym: nagłówek „Napisz do nas”; etykiety „Imię”, „Adres e-mail”, „Numer telefonu”, „Wiadomość”; ostrzeżenie „Prosimy nie podawać w wiadomości danych medycznych, np. informacji o stanie zdrowia czy wyników badań.”; pole „Zapoznałem się z polityką prywatności.” i komunikat „Potwierdź zapoznanie się z polityką prywatności.”; przycisk „Wyślij wiadomość”; komunikaty walidacji, wysyłania, sukcesu („Dziękujemy! Wiadomość została wysłana.”) i błędu wysyłki; teksty dla czytników ekranu. (2) Działanie: pola obowiązkowe; limit 2000 znaków i wyróżnienie licznika od 1800 znaków; obsługa krajowych i zagranicznych numerów telefonów; blokada przycisku w trakcie wysyłania; zachowanie wpisanych danych po błędzie; fokus na pierwszym błędnym polu i komunikaty dla czytników ekranu (`aria-invalid`, `aria-describedby`, `role="status"`); dekoracyjny znak „!” ukryty przed czytnikami ekranu; bez załączników. (3) Wcześniejsze decyzje dotyczące formularza obowiązują (m.in. D-003, D-018, D-039, D-050–D-055, D-057, D-071, D-077, D-080–D-082, D-095–D-099, D-116–D-118). (4) Akceptacja wyglądu i tekstów formularza demonstracyjnego nie zamyka weryfikacji prawnej (w tym D-051) ani nie zatwierdza produkcyjnego mechanizmu wysyłki. `docs/UI_LABELS_PL_EN.md` – aktualizacja przy przygotowaniu wersji EN.
- **Uzasadnienie:** Czytelny i dostępny formularz zgodny z wcześniejszymi wymaganiami.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – K2, K3
- **Status:** Zastąpiona przez D-213

### D-177 – Kontakt PL: mapa Google – wariant A
- **Data:** 2026-11-28
- **Obszar:** mapa / Kontakt
- **Opis:** (1) Docelowo rzeczywista interaktywna mapa Google (inspiracja OWS Stomatologia): pełna szerokość strony, bezpośrednio nad stopką, wysokość 500 / 420 / 360 px, `loading="lazy"`, bez dodatkowego kliknięcia wymaganego do załadowania – pod warunkiem pozytywnej weryfikacji prawnej. Wariant z ładowaniem po kliknięciu – odrzucony. D-105, D-037 i D-119 obowiązują. (2) Przed publikacją obowiązkowo: potwierdzenie pinezki, danych Profilu Firmy, adresu osadzenia mapy, działania odnośnika „Wyznacz trasę” oraz zgodności sposobu ładowania mapy z wymaganiami prawnymi i prywatności. (3) Lazy loading nie rozstrzyga kwestii RODO; jeżeli konieczna będzie zgoda użytkownika przed załadowaniem mapy – rozwiązanie wymaga odrębnej akceptacji właściciela. (4) Do czasu wdrożenia – reprezentacja demonstracyjna w prototypie. Szczegóły: `docs/WZORZEC_KONTAKTU.md` pkt 5.
- **Uzasadnienie:** Mapa jak w referencji, bez dodatkowej czynności użytkownika, przy zachowaniu warunku zgodności z prywatnością.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – K1–K4
- **Status:** Zatwierdzona

### D-178 – Kontakt PL: architektura B+
- **Data:** 2026-11-28
- **Obszar:** architektura / Kontakt
- **Opis:** (1) Kontakt budowany osobnym skryptem `buduj-kontakt.py`, który wykorzystuje funkcje istniejącego generatora Usług (nagłówek, nawigacja, stopka, dolny pasek, ścieżki, twarde spacje, metadane, blokady, zapis) bez zmiany jego kodu; osobny szablon treści `kontakt-main.html`; kontrola zgodności HTML z zatwierdzonym Markdown, tekstów formularza, metadanych, struktury i zasobów; osobny arkusz `kontakt.css`; rozdzielone skrypty `kontakt-formularz.js` i `kontakt-demo.js`; istniejące wspólne arkusze i skrypty. (2) Wynik – statyczny HTML, bez obowiązkowego build-stepu strony internetowej; architektura Usług bez zmian. (3) Lokalizacje: repozytorium Git – `content/kontakt_pl.md`, dokumentacja; lokalne środowisko prototypowe (poza repozytorium) – narzędzia w `kasiadent-podstrony-raport/narzedzia/` i strona z zasobami w `kasiadent-prototypy/podstrony/` (wykaz: `docs/WZORZEC_KONTAKTU.md` pkt 6). (4) B+ zatwierdzona dla Kontaktu; nie przesądza architektury Cennika, Bloga, O mnie ani Pierwszej wizyty; bez decyzji o migracji do Astro.
- **Uzasadnienie:** Jedno źródło elementów wspólnych i kontrola treści bez ryzyka dla zablokowanych stron Usług.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – K4.1, K4.2
- **Status:** Zatwierdzona

### D-179 – Kontakt PL: bezpieczeństwo formularza demonstracyjnego i kontrola przedpublikacyjna
- **Data:** 2026-11-28
- **Obszar:** bezpieczeństwo / formularz
- **Opis:** (1) Logika formularza oddzielona od modułu wysyłki; zasada „bez modułu wysyłki nigdy sukces” – bez modułu formularz pokazuje komunikat błędu z telefonem i e-mailem i zachowuje dane. (2) Moduł demonstracyjny nie wysyła i nie zapisuje danych formularza; działa wyłącznie w środowisku prototypowym (łącznie: adres lokalny, pasek prototypu, oznaczenie skryptu). (3) Bez JavaScriptu formularz nie przesyła danych i nie umieszcza ich w adresie. (4) **Obowiązkowa automatyczna kontrola przedpublikacyjna** wykrywa co najmniej: `kontakt-demo.js` i odwołania do modułu demonstracyjnego, mechanizm demonstracyjnego sukcesu, parametry demonstracyjne, paski prototypowe, demonstracyjną mapę i jej komunikaty (pełna lista: `docs/WZORZEC_KONTAKTU.md` pkt 7). Sam brak paska prototypowego nie jest wystarczającym zabezpieczeniem. Kontrola – do wdrożenia przed publikacją PL.
- **Uzasadnienie:** Wykluczenie publikacji formularza, który pozornie potwierdza wysłanie wiadomości.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – K4.1, K4.2
- **Status:** Zatwierdzona

### D-180 – Kontakt PL: integracja (K5) i ochrona zaakceptowanej wersji
- **Data:** 2026-11-28
- **Obszar:** proces / prototypy
- **Opis:** (1) Kontakt PL zintegrowany w `kasiadent-prototypy/podstrony/kontakt.html` z trzema nowymi zasobami (`kontakt.css`, `kontakt-formularz.js`, `kontakt-demo.js`). (2) Aktywowano 57 odnośników do Kontaktu – strona główna 9, „Usługi” 6, siedem usług 42 – wyłącznie przez usunięcie zapowiedzi etapu; wersja EN i pozostałe zapowiedzi etapów bez zmian. (3) Kandydaci 8 stron Usług z generatora i kandydat strony głównej – 9/9 zgodnych bajtowo z wersjami przewidzianymi w dry-run; blokada `kontakt.html` w `uslugi.json` aktywna; 8 stron Usług z nowymi sumami blokad (poprzednie wersje – kopie archiwalne P2.4); generator nadal obejmuje 7 usług i 8 stron Usług, blokady 9/9 zgodne. (4) Mechanizm kontrolowanego przenoszenia P2.5 (D-170) dostosowany do Kontaktu (`przenies-k5.py`): jeden proces z dry-run, manifestem, kopiami bezpieczeństwa, dziennikiem, kontrolą kandydatów i możliwością pełnego wycofania; próba wycofania na kopii – 4/4 scenariusze poprawne; manifest, archiwum, kopie i dziennik zachowane lokalnie. (5) Dalsze aktualizacje zaakceptowanego Kontaktu – wyłącznie kontrolowanym procesem zgodnym z D-154 i D-168.
- **Uzasadnienie:** Bezpieczna integracja z pełną odwracalnością i ochroną zaakceptowanych stron.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – K4.1, K5
- **Status:** Zatwierdzona

### D-181 – Kontakt PL: wyniki testów i formalne zamknięcie etapu prototypowego
- **Data:** 2026-11-28
- **Obszar:** testy / proces
- **Opis:** (1) **K4.2 (poziom A):** 0 różnic pikselowych względem projektu K3 przy 390, 768 i 1440 px (Chromium, pełna strona, pasek prototypu ukryty w obu wersjach); 11/11 kontroli formularza i transmisji danych; 62/62 chronionych plików bez zmian. (2) **K5 (poziom B, D-168):** Chromium 11/11 (320 i 1024 px, stany formularza, zabezpieczenia, dostępność), Firefox 8/8 i WebKit 7/8 (390, 768, 1024, 1440 px; jedno ostrzeżenie – D-182); przebieg integracyjny Chromium 19/19; odnośniki i zasoby 10 stron PL – 603 aktywne, 149 zapowiedzi przyszłych etapów, 0 brakujących; axe-core – 0 automatycznie wykrytych naruszeń WCAG w badanym zakresie (nie jest to pełne potwierdzenie zgodności z WCAG 2.2 AA); walidator HTML – 0 błędów, 1 ostrzeżenie. (3) Wykorzystano aktualne wyniki K2, K3 i K4.2 zgodnie z D-168; pominięto Lighthouse, pełną regresję, wersję EN i urządzenia rzeczywiste. (4) **Formalna akceptacja K1–K5 przez właściciela; etap prototypowy Kontaktu PL zamknięty** – status „prototyp zaakceptowany i zintegrowany”. Zamknięcie etapu nie oznacza gotowości strony do publicznej publikacji (D-182).
- **Uzasadnienie:** Potwierdzenie jakości integracji przy proporcjonalnym zakresie testów.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – K4.2, K5, K6
- **Status:** Zatwierdzona

### D-182 – Kontakt PL: ostrzeżenia, obowiązkowe zadania przedpublikacyjne i zadania odłożone
- **Data:** 2026-11-28
- **Obszar:** proces / publikacja
- **Opis:** (1) **Ostrzeżenie WebKit (390 px):** przy przewijaniu do fokusu WebKit nie uwzględnia odstępu dla dolnego paska (D-144) – pole „Wiadomość” zachodzi pod pasek na 91 px, pola jednowierszowe stykają się z paskiem (0–1 px). Minimalne wymaganie WCAG 2.4.11 jest spełnione, wymaganie projektu (D-114, D-144) – bardziej rygorystyczne. Obowiązkowa weryfikacja na rzeczywistym iPhonie z Safari przed publikacją; przy potwierdzeniu lub niespełnieniu wymagań – rozwiązanie do akceptacji właściciela; odłożenie nie stanowi trwałego odstępstwa. (2) **axe-core „region”** (pasek prototypu, dolny pasek; analogicznie na zaakceptowanej stronie Protetyki) – ocena semantyki wspólnego komponentu we wspólnym przeglądzie przedpublikacyjnym. (3) **Walidator HTML** – komentarz z „--bg-alt”: poprawka przy najbliższej kontrolowanej aktualizacji szablonu Kontaktu. (4) **Kontrast:** podpis demonstracyjnej mapy – kontrola nierozstrzygnięta (element prototypowy usuwany przed publikacją wraz z komunikatami demonstracji); obowiązkowa ręczna ocena kontrastu elementów docelowych przed publikacją. (5) **Obowiązkowe zadania przed publikacją PL – Kontakt** (18 pozycji: mapa Google, pinezka i Profil Firmy, „Wyznacz trasę”, weryfikacja prawna mapy, mechanizm wysyłki, RODO, polityka prywatności, pole polityki prywatności, formularz bez JavaScriptu, Turnstile z weryfikacją po stronie serwera, test doręczania, kontrola elementów demonstracyjnych, JSON-LD, iPhone/Safari, „region”, komentarz HTML, kontrast, pozostałe kontrole) – `docs/WZORZEC_KONTAKTU.md` pkt 9; dotychczasowe zadania pozostałych stron (m.in. D-156, D-161, D-167) – bez zmian. (6) **TO DO LATER – Galeria gabinetu** (rzeczywiste fotografie gabinetu i wejścia, przygotowanie i optymalizacja, galeria, ewentualne zdjęcie wejścia w Kontakcie, osobna akceptacja wyglądu i rozmieszczenia; bez zdjęć stockowych i AI) oraz **TO DO LATER – Rezerwacja online IQDental** (po osobnych decyzjach; bez pustego miejsca w Kontakcie) – nie blokują publikacji PL. (7) Harmonogram D-169 bez zmian: Cennik PL → Blog PL → O mnie PL → pozostałe wymagane elementy PL → przygotowanie do publikacji → hosting i publikacja PL → wersja EN; miejsce Pierwszej wizyty – bez nowej decyzji.
- **Uzasadnienie:** Jawny zapis kwestii otwartych bez blokowania kolejnych etapów i bez trwałych odstępstw.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – K1, K5, K6
- **Status:** Zatwierdzona

### D-183 – Cennik PL: treść i metadane
- **Data:** 2026-11-29
- **Obszar:** treść / Cennik
- **Opis:** (1) `content/cennik_pl.md`: H1 „Cennik”; „Lakierowanie zębów preparatem z chlorheksydyną lub fluorem” → „Fluoryzacja lub lakierowanie zębów preparatem z chlorheksydyną” – 150 zł (Profilaktyka); „Lakierowanie zębów preparatem Duraphat / Fluor Protector” → „Fluoryzacja” – 220 zł (Stomatologia dziecięca); usunięta pozycja „Wybielanie zęba martwego – pierwsza i ostatnia wizyta”; poprawione dwie usterki Markdown (zamknięcie kursywy uwagi końcowej, kotwica `#stomatologia-dziecieca`); dodane dwa zatwierdzone zdania z Kontaktu („Gabinet prowadzi wyłącznie leczenie prywatne (nie realizujemy świadczeń na NFZ). Akceptujemy płatności gotówką, kartą i BLIK-iem.”) przed uwagą o orientacyjnym charakterze cen. (2) Bez zmian: pozostałe nazwy, ceny i kolejność; ceny wizyty adaptacyjnej (100 i 150 zł) i fluoryzacji (150 i 220 zł); jednostka „za punkt”; bez mostów i protez elastycznych. Stan: 7 kategorii, 41 pozycji. (3) Metadane: metaTitle „Cennik stomatologiczny – dentysta Reda | dr KASIA DENT”; metaDescription „Orientacyjne ceny usług stomatologicznych w gabinecie dr KASIA DENT w Redzie: leczenie zachowawcze, kanałowe, protetyka, profilaktyka, estetyka i RTG.”. Adres `/cennik` (decyzja 2, D-142). (4) `content/cennik_en.md` – bez zmian; odpowiednie korekty przy przygotowaniu wersji EN (D-188). Szczegóły: `docs/WZORZEC_CENNIKA.md` pkt 1.
- **Uzasadnienie:** Spójne nazewnictwo (fluoryzacja), usunięcie niejednoznacznej pozycji, poprawny Markdown i kompletne metadane.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – C1, C2
- **Status:** Zatwierdzona

### D-184 – Cennik PL: funkcjonalność
- **Data:** 2026-11-29
- **Obszar:** funkcjonalność / Cennik
- **Opis:** Wszystkie ceny widoczne bez rozwijania; nawigacja kotwicowa do 7 kategorii; bez wyszukiwarki, zwijanych kategorii i przyklejonej nawigacji kategorii; nazwy kategorii jako odnośniki do podstron usług; bez dodatkowego bloku CTA (uwaga końcowa i wspólny dolny pasek kontaktowy wystarczają); bez daty obowiązywania cen, chyba że weryfikacja prawna wykaże taki wymóg; treść i nawigacja kategorii dostępne bez JavaScriptu. Odnośniki ze stron Usług prowadzą do strony Cennika bez kotwic kategorii – ewentualna zmiana (SEO.md pkt 7.4) wymaga osobnej decyzji i kontrolowanej aktualizacji stron Usług.
- **Uzasadnienie:** Najprostsze rozwiązanie zapewniające szybkie odnalezienie ceny przy 41 pozycjach.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – C1
- **Status:** Zatwierdzona

### D-185 – Cennik PL: projekt wizualny C2
- **Data:** 2026-11-29
- **Obszar:** wygląd / Cennik
- **Opis:** Ostateczna akceptacja jednego wariantu C2: granatowy baner H1 bez fotografii (wzorzec „Usługi” i Kontaktu); okruszki „Start › Cennik”; nawigacja kategorii (obszar dotyku ≥ 44 px; etykieta dla czytników „Kategorie cennika”); kategorie oddzielone linią, na komputerze nazwa kategorii po lewej i ceny po prawej (siatka podstron usług 30 : 70); nazwy kategorii z podkreśleniem; wiersze „zabieg – cena” (kwoty bez łamania, ceny opisowe zawijane w kolumnie ceny – obecna szerokość także na telefonie); nagłówki kolumn „Usługa” i „Cena” niewidoczne wizualnie, dostępne dla czytników ekranu; blok informacji końcowych (tło #DCE7F7, odnośniki w granacie – kontrast); kolejność informacji końcowych: leczenie prywatne i płatności, następnie uwaga o orientacyjnym charakterze cen; wspólne komponenty bez zmian; bez zdjęć, ilustracji, kart i ikon. Wiążący opis: `docs/WZORZEC_CENNIKA.md` pkt 2.
- **Uzasadnienie:** Czytelność cen i spójność z zaakceptowanymi stronami.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – C2, C3
- **Status:** Zatwierdzona

### D-186 – Cennik PL: generowanie z Markdown i procedura aktualizacji cen
- **Data:** 2026-11-29
- **Obszar:** architektura / proces
- **Opis:** (1) Rozwiązanie analogiczne do B+ (D-178): skrypt `buduj-cennik.py` (lokalnie, poza repozytorium) wykorzystuje funkcje generatora Usług bez zmiany jego kodu; **cała treść strony generowana z `content/cennik_pl.md`** (bez osobnego szablonu treści); odnośniki kategorii z `uslugi.json`; arkusz `cennik.css`; kontrola struktury źródła, zapisu cen, zgodności HTML ze źródłem, metadanych, kotwic i zasobów; zapis wyłącznie do katalogu roboczego; blokada przed nadpisaniem; brak build-stepu strony internetowej, CMS i bazy danych. (2) Jedno źródło cen: `content/cennik_pl.md` w repozytorium; lokalna kopia robocza – wyłącznie do czasu scalenia zmian treści. (3) **Procedura aktualizacji cen** (doprecyzowanie D-091): zmiana w źródle → zestawienie zmian i kontrola formatu (`buduj-cennik.py --zmiany --bez-zapisu`) → pull request w GitHub i akceptacja właściciela → kontrolowana aktualizacja zablokowanej strony (D-154) z kopią archiwalną poprzedniej wersji i możliwością wycofania. Szczegóły: `docs/WZORZEC_CENNIKA.md` pkt 3–4.
- **Uzasadnienie:** Zmiana ceny bez ręcznej edycji HTML, z kontrolą różnic i akceptacją.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – C1, C3
- **Status:** Zatwierdzona

### D-187 – Cennik PL: integracja (C3), blokady i wycofanie
- **Data:** 2026-11-29
- **Obszar:** proces / prototypy
- **Opis:** (1) Cennik PL w `kasiadent-prototypy/podstrony/cennik.html` z arkuszem `cennik.css`; aktywowano 31 odnośników – strona główna 4, „Usługi” 3, siedem usług 21, Kontakt 3 – wyłącznie przez usunięcie zapowiedzi etapu; pozostałe zapowiedzi i wersja EN bez zmian. (2) Mechanizm K5 (D-180) dostosowany do Cennika (`przenies-c3.py`): dry-run, manifest, kopie z sumami, dziennik, kandydaci (8 stron Usług z generatora, Kontakt ze skryptu budującego, strona główna) – 10/10 bajtowo zgodnych z przewidywanymi, jedna operacja z automatycznym wycofaniem całości; próba wycofania na kopii – 3/3 poprawne. (3) Blokady 10/10: nowa blokada `cennik.html` i nowe sumy 8 stron Usług oraz Kontaktu (poprzednie wersje – kopie archiwalne); generator – 7 usług, 8 stron Usług; skrypty budujące Kontakt i Cennik zgodne z blokadami. (4) Komentarz HTML Kontaktu „(pas --bg-alt)” zastąpiony komentarzem bez „--” – realizacja D-182 pkt 3. (5) **Pierwsza próba wykonania przerwana** błędem skryptu integracji (zapis szablonu Kontaktu czyścił plik przed odczytem) – automatyczne wycofanie przywróciło cały stan początkowy (potwierdzone sumami); poprawka kolejności odczytu i zapisu wraz z kontrolą zapisu; druga próba – poprawna. Kopie i pliki nieudanej próby zachowane. (6) Dalsze aktualizacje Cennika – wyłącznie procedurą D-186 pkt 3 i D-154.
- **Uzasadnienie:** Bezpieczna integracja z pełną odwracalnością; zapis zdarzenia i poprawki dla przejrzystości procesu.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – C3
- **Status:** Zatwierdzona

### D-188 – Cennik PL: wyniki testów, zamknięcie etapu prototypowego i zadania odłożone
- **Data:** 2026-11-29
- **Obszar:** testy / proces
- **Opis:** (1) **Testy poziomu B (D-168):** Chromium 17/17 (320–1440 px; treść 41/41 i metadane; 7 kotwic i 7 odnośników kategorii; „Umów konsultację”; klawiatura i fokus; axe-core – 0 automatycznie wykrytych naruszeń WCAG w badanym zakresie; działanie bez JavaScriptu; 0 różnic pikselowych względem projektu C2 przy 390, 768 i 1440 px); Firefox 9/9 i WebKit 9/9 (390, 768, 1024, 1440 px); walidator HTML – 0 błędów i 0 ostrzeżeń; po integracji: odnośniki i zasoby 11 stron PL – 0 braków, przejścia do Cennika w Chromium 14/14. Wykorzystano wyniki C2; pominięto Lighthouse, pełną regresję, wersję EN i urządzenia rzeczywiste. (2) **Formalna akceptacja C1–C4; etap prototypowy Cennika PL zamknięty** – „prototyp zaakceptowany i zintegrowany”; strona nie jest gotowa do publikacji. (3) **Przed publikacją PL:** weryfikacja prawna Cennika (`docs/WZORZEC_CENNIKA.md` pkt 6); Cennik w końcowych testach poziomu C; pozostałe obowiązkowe zadania przedpublikacyjne bez zmian (m.in. D-156, D-161, D-167, D-182). (4) **Wersja EN:** korekty treści i metadanych `content/cennik_en.md` odpowiadające D-183; zgodność kwot PL i EN. (5) **TO DO LATER** (nie blokuje publikacji): przenośność lokalnych narzędzi – ograniczenie zależności od bezwzględnych ścieżek, aby umożliwić pełniejsze testowanie integracji na kopiach.
- **Uzasadnienie:** Proporcjonalne testy z wykorzystaniem wcześniejszych wyników i jawne zadania przed publikacją.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – C3, C4
- **Status:** Zatwierdzona

### D-189 – Harmonogram: Cennik w czterech etapach, wspólny cykl Bloga i Pierwszej wizyty
- **Data:** 2026-11-29
- **Obszar:** proces
- **Opis:** (1) Cennik PL zrealizowano w czterech etapach: C1 – analiza; C2 – projekt wizualny i korekty; C3 – analiza techniczna, implementacja, testy i integracja; C4 – dokumentacja i PR. (2) Dalsza kolejność: 1. Blog PL i Pierwsza wizyta PL – równolegle, w jednym wspólnym cyklu prac (wspólne testy, integracja, dokumentacja i jeden PR); 2. O mnie PL; 3. pozostałe wymagane elementy PL; 4. przygotowanie kompletnej strony PL do publikacji; 5. hosting i publikacja PL; 6. dopiero po publikacji PL – wersja EN. (3) Ograniczenie liczby etapów, raportów i poleceń; obowiązek akceptacji istotnych decyzji oraz wymagania jakościowe i bezpieczeństwa – bez zmian. (4) **Częściowo zastąpione:** D-169 pkt 2 – wyłącznie w zakresie kolejności prac po Cenniku (dotychczas: Blog → O mnie → pozostałe elementy, w tym Pierwsza wizyta z miejscem do akceptacji; obecnie: Blog i Pierwsza wizyta razem, następnie O mnie) i D-169 pkt 3 – miejsce Pierwszej wizyty rozstrzygnięte. Pozostałe postanowienia D-169 (najpierw publikacja PL, potem EN; przełącznik języka; zadania przed publikacją) obowiązują; treść i status D-169 bez zmian.
- **Uzasadnienie:** Szybsze ukończenie strony PL przy zachowaniu kontroli jakości.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – C2, C4
- **Status:** Zatwierdzona

### D-190 – Blog PL: strona zbiorcza, wzorzec artykułu i zdjęcia kart
- **Data:** 2026-11-29
- **Obszar:** wygląd / treść / Blog
- **Opis:** (1) Strona zbiorcza `/blog` (projekt BP1): granatowy baner z H1 „Blog” bez fotografii; okruszki „Start › Blog”; wprowadzenie na pasie #DCE7F7 – „Porady dotyczące codziennej higieny, profilaktyki i leczenia stomatologicznego – przygotowane w gabinecie dr KASIA DENT w Redzie. Artykuły mają charakter informacyjny i nie zastępują badania ani konsultacji stomatologicznej.” (źródło: `content/blog_pl.md`); karty artykułów 1:1 z kafelkami strony „Usługi” (D-164): 3/2/1 kolumny, cała karta klikalna, jeden przystanek Tab, zdjęcie 3 : 2, tytuł H2, opis, „Czytaj więcej” (D-026); opis karty = `metaDescription` artykułu; na kartach bez dat, autora i kategorii. (2) Zdjęcia kart – wariant A: zatwierdzone fotografie powiązanych usług (D-148) – Licówki: Stomatologia estetyczna, Leczenie kanałowe: Endodoncja mikroskopowa, Mycie zębów: Profilaktyka; kolejne artykuły – fotografia usługi lub zdjęcie dedykowane; leniwe ładowanie zdjęć od czwartej karty. (3) Wzorzec artykułu `/blog/<slug>`: granatowy baner z H1 (do 18 em; 28–38 px poniżej 1024 px, 38–48 px od 1024 px) i „Autor: dr KASIA DENT” (D-028); okruszki „Start › Blog › tytuł” – ostatni element w jednym wierszu, skracany wielokropkiem; treść w układzie podstron usług A2.4; tabela porównawcza z układem na telefon (D-193 pkt 5); bez wyświetlanych dat (D-027), powiązanych artykułów (D-031), udostępniania (D-034), bloku CTA (D-145) i odnośnika „wróć”; obecne artykuły bez zdjęć w treści. (4) Treść artykułów bez zmian. Bez wyszukiwarki (D-030), filtrów, kategorii, komentarzy, newslettera i paginacji (paginacja – do rozważenia przy ok. 12–15 artykułach). Wzorzec: `docs/WZORZEC_BLOGA_I_PIERWSZEJ_WIZYTY.md`.
- **Uzasadnienie:** Spójność z zaakceptowanymi stronami, czytelność tekstu i skala 5–6 artykułów rocznie.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – BP1, BP2
- **Status:** Zatwierdzona

### D-191 – Pierwsza wizyta PL: projekt, korekty i odnośniki
- **Data:** 2026-11-29
- **Obszar:** wygląd / treść / Pierwsza wizyta
- **Opis:** (1) Projekt BP1: granatowy baner z H1 „Pierwsza wizyta” bez fotografii; okruszki „Start › Pierwsza wizyta”; treść w układzie podstron usług A2.4 (etapy 1–4 jako podsekcje H3, jak w tekście); bez nowych komponentów, zdjęć i arkuszy. (2) Korekty `content/pierwsza-wizyta_pl.md`: „w[ Google Maps]” → „w [Google Maps]” (jak D-173); zdanie ujednolicone z Kontaktem i Cennikiem: „Gabinet prowadzi wyłącznie leczenie prywatne (nie realizujemy świadczeń na NFZ). Akceptujemy płatności gotówką, kartą i BLIK-iem.”; pozostała treść i kolejność informacji bez zmian. (3) Odnośniki w istniejących słowach (tekst bez zmian): „orientacyjne koszty” → Cennik, „punktowe zdjęcia RTG zębów” → Diagnostyka RTG, „wizyty adaptacyjne” → Stomatologia dziecięca; bez dodatkowego odnośnika do Kontaktu (telefon i e-mail w treści, „Kontakt” w menu, „Umów wizytę” w dolnym pasku – D-145). (4) E-mail `drkasiadent@gmail.com` – zgodny z Kontaktem; adres `/pierwsza-wizyta` potwierdzony; bez IQDental i nowych funkcji rejestracji.
- **Uzasadnienie:** Zatwierdzona treść w sprawdzonym układzie, spójne informacje o płatnościach i przydatne powiązania z Cennikiem i usługami.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – BP1, BP2
- **Status:** Zatwierdzona

### D-192 – Blog i Pierwsza wizyta PL: metadane, front matter i daty publikacji
- **Data:** 2026-11-29
- **Obszar:** treść / SEO / Blog
- **Opis:** (1) Metadane: `/blog` – „Blog – porady stomatologiczne | dr KASIA DENT” / „Porady stomatologiczne z gabinetu dr KASIA DENT w Redzie: higiena jamy ustnej, profilaktyka, leczenie i estetyka zębów – artykuły dla pacjentów.”; `/pierwsza-wizyta` – „Pierwsza wizyta u dentysty – Reda | dr KASIA DENT” / „Jak wygląda pierwsza wizyta w gabinecie dr KASIA DENT w Redzie: rejestracja, badanie, RTG i plan leczenia. Co zabrać, wizyta dziecka, dojazd i parking.”; artykuły – tytuł strony = dotychczasowy `meta_title` + „ | dr KASIA DENT”, opisy zatwierdzone w BP1 (zapisane w `content/blog-*_pl.md`). (2) Front matter artykułu: `metaTitle` (zamiast `meta_title`), `metaDescription`, `author: "dr KASIA DENT"` (zgodnie z D-028 i D-074), `datePublished`, opcjonalnie `dateModified`, `kolejnosc`, opcjonalnie `zdjecie`; `title`, `slug`, `focus_keyword` i `status` bez zmian. Nowe źródło `content/blog_pl.md` (metadane i wprowadzenie strony zbiorczej); `content/pierwsza-wizyta_pl.md` – front matter z metadanymi. Wersje EN bez zmian. (3) Daty: do faktycznej publikacji `datePublished: ""` – bez fikcyjnych dat; do publikacji kolejność według `kolejnosc` (Licówki 1, Leczenie kanałowe 2, Mycie zębów 3 – kolejność projektu BP1); po publikacji – rzeczywiste daty, od najnowszej; `dateModified` wyłącznie przy rzeczywistej aktualizacji treści; daty niewidoczne dla użytkownika (D-027). (4) **Częściowo zastąpione:** D-074 – wyłącznie w zakresie planowanych dat publikacji (2026-11-15, 2026-11-20, 2026-11-25); obowiązują rzeczywiste daty ustalane przy publikacji. Pozostałe postanowienia D-074 (BlogPosting z autorem dr KASIA DENT, daty w metadanych, bez wyświetlania dat, nieoznaczanie artykułu jako opublikowanego przed publikacją) obowiązują; treść i status D-074 bez zmian.
- **Uzasadnienie:** Jedno źródło treści i metadanych, zgodne z decyzjami o autorze i datach, bez dat niezgodnych z rzeczywistą publikacją.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – BP1, BP2
- **Status:** Zatwierdzona

### D-193 – Blog i Pierwsza wizyta PL: generowanie z Markdown, przyszłe artykuły i tabela ARIA
- **Data:** 2026-11-29
- **Obszar:** architektura / proces
- **Opis:** (1) Wspólny skrypt `buduj-blog-pw.py` (lokalnie, poza repozytorium; rozwiązanie analogiczne do D-186): funkcje generatora usług bez zmiany jego kodu; cała treść z Markdown, bez osobnych szablonów; lista artykułów tworzona automatycznie z `content/blog-*_pl.md`; jeden nowy arkusz `blog.css`; kontrole – wymagane pola i metadane, zgodność slugu z nazwą pliku i mapą URL, unikalność slugów i kolejności, format dat (bez dat w przyszłości), autor, zgodność tekstu 1:1, odnośniki wyłącznie do tras z mapy URL, zasoby; zapis wyłącznie do katalogu roboczego; blokady (D-154); bez build-stepu strony, CMS i bazy danych. (2) Źródła: repozytorium, jeżeli plik zawiera `metaTitle` (po scaleniu zmian treści), w przeciwnym razie kopia robocza; kopie robocze – do archiwum po scaleniu i potwierdzeniu korzystania z repozytorium. (3) Dodanie artykułu: `content/blog-<slug>_pl.md` → trasy PL i EN w `content/docs/URL_MAP_PL_EN.md` → opcjonalnie zdjęcia (`kasiadent-prototypy/zdjecia-blog/`) → kontrola skryptem bez zapisu → pull request i akceptacja (D-023, D-090) → kontrolowana aktualizacja: nowa strona i nowa wersja strony zbiorczej z blokadami, archiwum i wycofaniem (D-154). (4) Przyszłe zdjęcia: w treści – osobny akapit `![tekst alternatywny](plik "podpis")` → `figure` (tekst alternatywny wymagany, wymiary z pliku, podpis opcjonalny); karta bez zdjęcia – pole w kolorze banera z kreską (wiersze kart wyrównane). (5) Tabela w treści – struktura ARIA (`table`, `rowgroup`, `row`, `columnheader`, `rowheader`, `cell`) zamiast natywnej tabeli z rolami (niezgodnej z HTML); wygląd projektu BP1 bez zmian. **Akceptacja warunkowa:** przed publikacją sprawdzenie rzeczywistym czytnikiem ekranu (odczyt nagłówków i komórek, powiązanie nagłówków z komórkami); przy problemach – poprawka przed publikacją. (6) Paginacja – do rozważenia przy ok. 12–15 artykułach.
- **Uzasadnienie:** Łatwe dodawanie artykułów bez ręcznej edycji HTML, rozdzielenie treści od prezentacji i zgodność z przyszłą migracją do Astro (Markdown z front matter).
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – BP1, BP2
- **Status:** Zatwierdzona

### D-194 – Blog i Pierwsza wizyta PL: testy (BP2) i wspólna integracja
- **Data:** 2026-11-29
- **Obszar:** testy / proces / prototypy
- **Opis:** (1) **Testy poziomu B (D-168):** Chromium 23/23 (320–1440 px), Firefox 11/11 i WebKit 11/11 (390–1440 px) – układ, metadane, odnośniki i zasoby, karty (kolejność, klikalność, jeden przystanek Tab), klawiatura i fokus, semantyka tabeli w drzewie dostępności, axe-core – 0 naruszeń, treść bez JavaScriptu; 0 różnic pikselowych względem projektów BP1 (390, 768, 1440 px); walidator HTML – 0 błędów (ostrzeżenia jak na zatwierdzonych stronach usług); skrypt na odseparowanych danych testowych – 35/35 (przyszłe artykuły, zdjęcia, nieustalone daty, 22 scenariusze odmowy, wybór źródeł po scaleniu – symulacja 5/5). WebKit (Playwright): Tab pomija odnośniki (jak Safari) – fokus sprawdzony programowo. (2) **Integracja** – jedna operacja (`przenies-bp2.py`, mechanizm P2.5, K5 i C3): 6 nowych plików w `podstrony/` (strona zbiorcza, 3 artykuły, Pierwsza wizyta, `blog.css`); 67 odnośników aktywowanych na 11 stronach (Blog 33, Pierwsza wizyta 34) wyłącznie przez usunięcie zapowiedzi etapów; kandydaci 8 stron Usług, Kontaktu i Cennika zweryfikowani prawdziwymi skryptami przed integracją (10/10) i 11/11 przed podmianą; zapis konfiguracji przez plik tymczasowy z kontrolą (wniosek z C3, D-187); przejścia 22/22; 16 zintegrowanych stron PL, braki zasobów 0. (3) **Ochrona:** blokady 15 (5 nowych, 10 nowych sum; poprzednie wersje z kopiami archiwalnymi), archiwum – 15 nowych kopii; kopie bezpieczeństwa i dziennik; wycofanie całości – `przenies-bp2.py --przywroc`; próby wycofania na kopiach 3/3. Generator i skrypty budujące – zgodne z blokadami.
- **Uzasadnienie:** Jedna, odwracalna integracja obu podstron bez dwukrotnej aktualizacji zaakceptowanych stron.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – BP2
- **Status:** Zatwierdzona

### D-195 – Blog i Pierwsza wizyta PL: zamknięcie etapu prototypowego i zadania przed publikacją
- **Data:** 2026-11-29
- **Obszar:** proces
- **Opis:** (1) Formalna akceptacja BP1–BP3; etap prototypowy Bloga PL i Pierwszej wizyty PL zamknięty – „prototypy zaakceptowane i zintegrowane”; strony nie są gotowe do publikacji. (2) **Przed publikacją PL:** weryfikacja medyczna wszystkich artykułów; ustalenie rzeczywistych dat publikacji (D-192); dane strukturalne BlogPosting (D-074); rozstrzygnięcie FAQ (decyzja 23, D-086); klawiatura w rzeczywistym Safari, w tym Option+Tab; tabela ARIA – rzeczywisty czytnik ekranu (nagłówki, komórki i ich powiązania; przy problemach – poprawka przed publikacją, D-193 pkt 5); końcowe testy poziomu C (D-168); pozostałe obowiązkowe zadania przedpublikacyjne i TO DO LATER bez zmian (m.in. D-156, D-161, D-167, D-182, D-188). (3) Wersja EN – po publikacji PL (D-189). (4) Następny etap: O mnie PL (D-189).
- **Uzasadnienie:** Jawne warunki publikacji i ciągłość harmonogramu.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – BP2, BP3
- **Status:** Zatwierdzona

### D-196 – O mnie PL: treść, metadane, odnośniki i kompozycja
- **Data:** 2026-11-29
- **Obszar:** treść / wygląd / O mnie
- **Opis:** (1) `content/o-mnie_pl.md` – treść w pierwszej osobie bez zmian, z wyjątkiem zatwierdzonych korekt: nagłówki `###` → `##` (poziomy nagłówków po H1); „Przyjmuje pacjentów anglojęzycznych” → „Przyjmuję pacjentów anglojęzycznych”; odnośniki z 6 pozycji listy „Czym się zajmuję?” do podstron usług (tekst pozycji bez zmian); zdjęcia w treści i sekcja „Galeria” zapisane w Markdown (D-199). (2) Metadane bez zmian: „Katarzyna Dostatnia – dentysta Reda | dr KASIA DENT” / „Poznaj lek. dent. Katarzynę Dostatnią. Stomatologia zachowawcza, leczenie kanałowe pod mikroskopem, protetyka i stomatologia dziecięca w Redzie.”. Adres `/o-mnie` (EN `/en/about`) potwierdzony. (3) Kompozycja (projekt O1): granatowy baner H1 „O mnie”, okruszki „Start › O mnie”; blok 1 – imię i nazwisko, wprowadzenie (akapit wiodący), „Czym się zajmuję?” z listą, portret po prawej (komputer); blok 2 – zdjęcie przy mikroskopie po lewej, akapity o leczeniu i podejściu do pacjenta, „Przyjmuję pacjentów anglojęzycznych” (wyśrodkowane w pionie); na telefonie i tablecie jedna kolumna: imię, zdjęcie, tekst; tekst do 600 px; na końcu minigaleria (D-198); bez dodatkowych CTA (D-145), animacji dekoracyjnych i karuzeli. Sekcja O mnie na stronie głównej – nadal odłożona (decyzja 43). Wzorzec: `docs/WZORZEC_O_MNIE.md`.
- **Uzasadnienie:** Zatwierdzona treść w czytelnej, indywidualnej kompozycji spójnej z pozostałymi podstronami.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – O1, O2
- **Status:** Zatwierdzona; częściowo zastąpiona przez D-238 (szerokość tekstu bloku 1) i D-239 (forma listy usług); pozostałe ustalenia bez zmian

### D-197 – O mnie PL: fotografie i kadrowanie
- **Data:** 2026-11-29
- **Obszar:** materiały graficzne / O mnie
- **Opis:** (1) Cztery autentyczne fotografie w `kasiadent-prototypy/o-mnie-zdjecia/` (poza repozytorium): 15114 – portret, wprowadzenie, po prawej; 15125 – przy mikroskopie, treść o leczeniu, po lewej (oba bez powiększania); 15121 i 15123 – minigaleria. Kopie WebP w `zoptymalizowane/` (szerokości do szerokości oryginału); oryginały bez retuszu i zmian; bez nowych ani generowanych fotografii. (2) Zdjęcia w treści w kadrze 4 : 5 (ustawienia kadru – modyfikatory `.o-mnie-zdjecie--<nazwa pliku>` w `o-mnie.css`, jak D-148): **15114 – ostateczny kadr: skala 1,08, położenie 50% 36%** (bez czerwonego paska i listwy szafek przy górnej krawędzi, naturalny margines nad głową; wielkość elementu bez zmian); 15125 – położenie 55% 30%. (3) Teksty alternatywne: 15114 – „Lek. dent. Katarzyna Dostatnia w gabinecie dr KASIA DENT”; 15125 – „Lek. dent. Katarzyna Dostatnia podczas leczenia z użyciem mikroskopu stomatologicznego”; 15121 – „Lek. dent. Katarzyna Dostatnia na tle logo gabinetu dr KASIA DENT”; 15123 – „Leczenie pod mikroskopem w gabinecie dr KASIA DENT”. (4) Fotografie pozostają poza repozytorium do czasu potwierdzenia praw i zgód (D-201, CLAUDE.md pkt 6).
- **Uzasadnienie:** Autentyczne zdjęcia lekarza budują zaufanie (decyzja 26); kadr dopasowany do układu bez ingerencji w oryginał.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – O1, O2
- **Status:** Zatwierdzona; częściowo zastąpiona przez D-235 (pliki, WebP, teksty alternatywne, kadry); pkt 4 (fotografie poza repozytorium) obowiązuje dalej (D-236)

### D-198 – O mnie PL: minigaleria i lightbox
- **Data:** 2026-11-29
- **Obszar:** wygląd / funkcjonalność / dostępność
- **Opis:** (1) Minigaleria: nagłówek „Galeria”; 1 kolumna (telefon), 2 (tablet), 3 (komputer); niepełny ostatni rząd wyśrodkowany (przy dwóch zdjęciach – dwie środkowe kolumny); miniatury 3 : 2; subtelna ikona powiększenia, kursor powiększenia, widoczny fokus; nazwa odnośnika – tekst alternatywny z dopiskiem dla czytników „– powiększ zdjęcie”; bez karuzeli i automatycznego przewijania. Powiększanie wyłącznie zdjęć galerii (15114 i 15125 – nieklikalne). (2) Lightbox (`galeria.js`, bez bibliotek): natywny `<dialog>`; zdjęcie **maksymalnie 200% szerokości i wysokości wyświetlanej miniatury**, dodatkowo ograniczone do ekranu z przyciskami, podpisem i marginesami, proporcje fotografii; wyśrodkowanie na przyciemnionym tle; bez trybu pełnoekranowego i dodatkowego powiększania; zamknięcie – X, Escape, kliknięcie poza oknem; przyciski „Zamknij”, „Poprzednie zdjęcie”, „Następne zdjęcie”, strzałki ←/→, Home/End, gest przesunięcia w oknie, licznik „Zdjęcie n z m”, podpis i nazwa okna – tekst alternatywny; po zamknięciu fokus na miniaturze bieżącego zdjęcia; etykiety z atrybutów HTML (wersja EN – inne etykiety). (3) Bez JavaScriptu (lub bez obsługi `<dialog>`) – odnośnik do wariantu 960 px (nie do oryginału ani wersji 1600 px). (4) **Ostrzeżenia (akceptowane):** Tab po ostatnim przycisku okna przechodzi do interfejsu przeglądarki (zachowanie natywnego `<dialog>`), nigdy do treści strony; przy otwartym lightboxie przewijanie strony jest zablokowane – na komputerach z klasycznym paskiem przewijania treść za przyciemnionym tłem przesuwa się o szerokość paska; walidator – ostrzeżenie o zbędnej roli „list” (jak na zatwierdzonych stronach).
- **Uzasadnienie:** Prosta, dostępna galeria bez nadmiernego powiększania zdjęć o ograniczonej rozdzielczości.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – O1, O2
- **Status:** Zatwierdzona; częściowo zastąpiona przez D-237 w zakresie układu minigalerii (pkt 1); lightbox i pozostałe ustalenia bez zmian

### D-199 – O mnie PL: generowanie z Markdown, dodawanie zdjęć, WebP i poprawka generatora Bloga
- **Data:** 2026-11-29
- **Obszar:** architektura / proces
- **Opis:** (1) `buduj-o-mnie.py` (lokalnie, poza repozytorium): funkcje `buduj-blog-pw.py` i generatora usług (D-193, D-186) bez zmiany ich zasad; cała treść z `content/o-mnie_pl.md` – akapity przed pierwszym zdjęciem: podpis wprowadzenia; akapit `![tekst alternatywny](plik.jpg)`: blok „zdjęcie + tekst” (na zmianę po prawej i po lewej); `## Galeria` z wierszami zdjęć – minigaleria na końcu; kontrole: metadane, tekst 1:1, teksty alternatywne i wymiary, kopie WebP, struktura, zasoby; zapis wyłącznie do katalogu roboczego; blokada (D-154). Źródło: repozytorium, gdy zawiera zdjęcia (format O2), w przeciwnym razie kopia robocza – do archiwizacji po scaleniu i potwierdzeniu zgodności z blokadą. (2) Dodanie zdjęcia do galerii: oryginał do `kasiadent-prototypy/o-mnie-zdjecia/` → kopie WebP (`webp-hero.cjs --katalog o-mnie-zdjecia --rozszerzenie jpg --szerokosci 640,960,1280,1600 <nazwa>`) → wiersz `![tekst alternatywny](<nazwa>.jpg)` pod `## Galeria` → kontrola skryptem bez zapisu → pull request i akceptacja → kontrolowana aktualizacja (D-154); przed publikacją – prawa i zgody (D-201). (3) `webp-hero.cjs` – uogólniony (opcje `--katalog`, `--rozszerzenie`, `--szerokosci`; bez powiększania ponad oryginał) z zachowaniem dotychczasowego działania (tryb domyślny – fotografie hero; istniejące kopie nie są generowane ponownie). (4) **Poprawka `buduj-blog-pw.py` (decyzja 11 O1):** komentarze HTML zawierają stałą logiczną ścieżkę `content/<plik>`, niezależną od fizycznego położenia źródła; treść i wygląd Bloga i Pierwszej wizyty bez zmian; nowe wersje 5 stron wprowadzone w integracji O2 (D-200).
- **Uzasadnienie:** Łatwe dodawanie zdjęć przez Markdown, wynik niezależny od położenia źródła i zgodny z blokadami.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – O1, O2
- **Status:** Zatwierdzona; częściowo zastąpiona przez D-235 w zakresie kodowania WebP (jakość 80 %) i D-241 w zakresie generatora; pozostałe ustalenia bez zmian

### D-200 – O mnie PL: testy (O2) i kontrolowana integracja
- **Data:** 2026-11-29
- **Obszar:** testy / proces / prototypy
- **Opis:** (1) **Testy poziomu B (D-168):** Chromium 10/10 (układ 320–1440 px, metadane, odnośniki i zasoby, klawiatura, zgodność z O1 – 0 różnych pikseli poza zaakceptowanymi korektami, lightbox 1440×900, 1024×600 i 390×844 z dotykiem, bez JavaScriptu, axe-core – 0 naruszeń, także z otwartym lightboxem); Firefox 5/5 i WebKit 5/5 (390–1440 px, lightbox, axe-core); limit powiększenia – 2,000× (1440 px), przy mniejszych ekranach ograniczenie ekranem; walidator HTML – 0 błędów; skrypt na odseparowanych danych – 17/17 (kolejne zdjęcie galerii przez Markdown, 10 odmów, tryby `webp-hero.cjs`, wybór źródła po scaleniu – symulacja). (2) **Integracja** – jedna operacja (`przenies-o2.py`, mechanizm BP2): 3 nowe pliki w `podstrony/` (`o-mnie.html`, `o-mnie.css`, `galeria.js`); 48 odnośników do O mnie aktywowanych na 16 stronach; w 5 stronach Bloga i Pierwszej wizyty – stała ścieżka źródła w komentarzach (D-199 pkt 4); kandydaci zweryfikowani prawdziwymi skryptami przed zmianami (15/15) i przed podmianą (16/16); przejścia 9/9; 17 zintegrowanych stron PL, braki zasobów 0. (3) **Ochrona:** blokady 16 (1 nowa, 15 nowych sum; poprzednie wersje – kopie archiwalne), archiwum – 16 nowych kopii; kopie bezpieczeństwa i dziennik; wycofanie całości – `przenies-o2.py --przywroc`; próby wycofania na kopiach 3/3. Generator i 4 skrypty budujące – zgodne z blokadami.
- **Uzasadnienie:** Jedna, odwracalna integracja nowej podstrony i poprawki generatora Bloga.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – O2
- **Status:** Zatwierdzona; częściowo zastąpiona przez D-241 w zakresie sumy SHA-256 wpisu podstrony-test/o-mnie.html (pkt 3); pozostałe ustalenia bez zmian

### D-201 – O mnie PL: zamknięcie etapu prototypowego i zadania przed publikacją
- **Data:** 2026-11-29
- **Obszar:** proces
- **Opis:** (1) Formalna akceptacja O1–O3; etap prototypowy O mnie PL zamknięty – „prototyp zaakceptowany i zintegrowany”; strona nie jest gotowa do publikacji. (2) **Przed publikacją PL:** potwierdzenie praw do fotografii (licencja autora zdjęć); zgody na publikację wizerunku pacjenta na zdjęciach 15123 i 15125 (pacjent prawdopodobnie małoletni – zgoda opiekuna prawnego; RODO, tajemnica lekarska); do tego czasu fotografie poza repozytorium; galeria i lightbox w końcowych testach poziomu C – rzeczywiste Safari (w tym Option+Tab) i czytnik ekranu; `knowsLanguage` w danych strukturalnych – do potwierdzenia (SEO.md); pozostałe obowiązkowe zadania przedpublikacyjne i TO DO LATER bez zmian (m.in. D-156, D-161, D-167, D-182, D-188, D-195). (3) Wersja EN – po publikacji PL (D-189). (4) Następny etap: ustalenie pozostałych wymaganych elementów PL (D-189 pkt 2, krok 3).
- **Uzasadnienie:** Jawne warunki publikacji zdjęć z wizerunkiem i ciągłość harmonogramu.
- **Źródło:** własna decyzja właściciela (po konsultacji z ChatGPT) – O2, O3
- **Status:** Zatwierdzona; częściowo zastąpiona przez D-236 w zakresie zasady zgód na wizerunek (pkt 2); warunek publikacji pozostaje

### D-202 – Ujednolicenie kluczy metadanych: metaTitle i metaDescription
- **Data:** 2026-12-04
- **Obszar:** treść / proces
- **Opis:** (1) Zatwierdzony standard nazw kluczy metadanych w plikach Markdown: `metaTitle` i `metaDescription`. (2) Klucze `meta_title` i `meta_description` ujednolicono do tego standardu w pięciu plikach: `content/strona-glowna_pl.md`, `content/strona-glowna_en.md`, `content/blog-jak-prawidlowo-myc-zeby_en.md`, `content/blog-leczenie-kanalowe-czego-sie-spodziewac_en.md`, `content/blog-licowki-porcelanowe-czy-kompozytowe_en.md`. (3) Zmieniono wyłącznie nazwy kluczy; wartości metadanych, treść stron, pozostałe pola YAML, struktura plików i formatowanie pozostają bez zmian. (4) Nie dodano brakujących metadanych do plików EN (w plikach blogowych EN nie ma `metaDescription`; uzupełnienie wymaga osobnej decyzji na etapie wersji angielskiej). (5) Generatory bez zmian.
- **Uzasadnienie:** Ujednolicenie techniczne: funkcja `metadane()` i walidacje generatorów odczytują `metaTitle` i `metaDescription` (D-154, D-192). Zatwierdzone wartości metadanych nie zmieniają się; pozostają ustalone w D-141 (strona główna) i D-192 (artykuły blogowe).
- **Źródło:** własna decyzja właściciela (zadanie SEO-3, SEO-D1-A); odniesienia: D-141, D-154, D-192
- **Status:** Zatwierdzona

### D-203 – Projektowy plik .gitignore
- **Data:** 2026-12-04
- **Obszar:** proces / repozytorium
- **Opis:** (1) Utworzono plik `.gitignore` w katalogu głównym repozytorium z regułami: `.claude/settings.local.json`, `__pycache__/`, `*.pyc`, `.env`, `.env.*`, `.DS_Store`, `Thumbs.db`. (2) Lista nie została rozszerzona; pliki z historii Git nie zostały usunięte; globalne ustawienia Git nie zostały zmienione. (3) Poprawność reguł sprawdzono poleceniem `git check-ignore`.
- **Uzasadnienie:** Zabezpieczenie plików lokalnych i danych wrażliwych przed przypadkowym dodaniem do publicznego repozytorium (`CLAUDE.md`, punkt 6; D-140, pkt 3).
- **Źródło:** własna decyzja właściciela (zadanie SEO-3, SEO-D2-A)
- **Status:** Zatwierdzona

### D-204 – Statusy zastąpionych decyzji D-009 i D-042
- **Data:** 2026-12-04
- **Obszar:** proces / rejestr
- **Opis:** (1) Status D-009 (decyzja 63, wizytówka Google) zmieniono na „Zastąpiona przez D-130”. (2) Status D-042 (decyzja 96, dostępność) zmieniono na „Zastąpiona przez D-127”. (3) Treść, daty i identyfikatory obu wpisów pozostają bez zmian. (4) Statusy pozostałych decyzji nie zostały zmienione; częściowe zastąpienia nie są podstawą do zmiany statusu.
- **Uzasadnienie:** Zgodność rejestru z wpisami D-130 i D-127, które zastępują wcześniejsze wymagania (D-130 – utworzenie wizytówki przed startem; D-127 – zakaz linku „Przejdź do treści”).
- **Źródło:** własna decyzja właściciela (zadanie SEO-3, SEO-D3-A)
- **Status:** Zatwierdzona

### D-205 – Formalizacja okruszków nawigacyjnych
- **Data:** 2026-12-04
- **Obszar:** nawigacja / SEO
- **Opis:** (1) Zatwierdzony wzorzec okruszków: (a) strony główne sekcji i pozostałe zatwierdzone strony drugiego poziomu: „Start › Nazwa strony”; (b) podstrony usług: „Start › Usługi › Nazwa usługi”; (c) artykuły blogowe: „Start › Blog › Tytuł artykułu”. (2) Dane strukturalne BreadcrumbList muszą być zgodne z zatwierdzoną widoczną nawigacją. (3) Wygląd, etykiety, adresy URL, położenie na stronie i zasady dostępności bez zmian. (4) Wzorca nie rozszerza się automatycznie na strony, dla których okruszki nie zostały zatwierdzone.
- **Uzasadnienie:** Formalizacja istniejącego, już zatwierdzonego wzorca (okruszki pod hero) oraz zgodność znaczników z widoczną nawigacją.
- **Źródło:** własna decyzja właściciela (zadanie SEO-3, SEO-D4-A); odniesienia: D-145, D-154, D-164, D-174, D-185, D-187, D-190, D-191, D-196
- **Status:** Zatwierdzona

### D-206 – Automatyczna sitemap.xml (doprecyzowanie D-045 i D-056)
- **Data:** 2026-12-04
- **Obszar:** SEO / publikacja
- **Opis:** (1) Realizacja D-045 (automatyczna sitemap.xml z PL/EN) przez osobny skrypt Python uruchamiany podczas przygotowywania strony do publikacji i przy aktualizacjach. (2) Bez obowiązkowego kroku build. (3) Wykluczenie tras testowych (D-056). (4) Sitemap zawiera wyłącznie właściwe, opublikowane i przeznaczone do indeksowania adresy kanoniczne; wersje PL i EN zgodnie z rzeczywistym stanem publikacji; w produkcyjnym pliku nie ma nieopublikowanych adresów EN. (5) Skrypt ani plik `sitemap.xml` nie zostały utworzone w zadaniu SEO-3; realizacja techniczna na późniejszym etapie.
- **Uzasadnienie:** Doprecyzowanie metody utrzymania pliku bez zmiany decyzji D-045 i D-056 oraz zgodnie z zasadą braku obowiązkowego kroku budowania (`CLAUDE.md`, punkt 3).
- **Źródło:** własna decyzja właściciela (zadanie SEO-3, SEO-D5-A); odniesienia: D-045, D-056
- **Status:** Zatwierdzona

### D-207 – Polityka prywatności: osobna podstrona, administrator i retencja korespondencji
- **Data:** 2026-12-04
- **Obszar:** Prywatność
- **Opis:** (1) Polityka prywatności jest osobną podstroną zgodnie z zatwierdzoną mapą URL (PL: `/polityka-prywatnosci`; EN: `/en/privacy-policy`). (2) Dane administratora zostaną umieszczone w polityce prywatności. Zatwierdzony zapis: „Administratorem danych osobowych jest Katarzyna Dostatnia, prowadząca Indywidualną Praktykę Dentystyczną.” (3) Okres przechowywania zwykłej korespondencji organizacyjnej wynosi 180 dni od jej zakończenia. (4) Uwzględnić wyjątki wynikające z przepisów prawa, dokumentacji medycznej oraz uzasadnionej konieczności ochrony roszczeń. (5) Inspektor ochrony danych (IOD) nie jest wyznaczany, pod warunkiem potwierdzenia braku ustawowego obowiązku jego wyznaczenia.
- **Uzasadnienie:** Decyzja właściciela (zadanie PR1). Pełna nazwa działalności w CEIDG, adres rejestrowy i REGON nie są tu zatwierdzone i wymagają potwierdzenia. Treść polityki oraz ostateczne brzmienie zapisu o retencji wymagają odrębnej akceptacji.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie dokumentacyjne, PR1)
- **Status:** Zatwierdzona

### D-208 – Formularz kontaktowy: zakres, odbiorca, ostrzeżenie i klauzula
- **Data:** 2026-12-04
- **Obszar:** Formularz
- **Opis:** (1) Pozostaje klasyczny formularz kontaktowy z polem treści wiadomości. (2) Adres odbiorcy wiadomości: drkasiadent@gmail.com. (3) Formularz nie umożliwia przesyłania załączników. (4) Nie tworzy się dodatkowej bazy danych przechowującej kopie wiadomości. (5) Zatwierdzony tekst ostrzeżenia: „Formularz służy wyłącznie do kontaktu organizacyjnego z gabinetem. Prosimy nie podawać informacji dotyczących stanu zdrowia ani danych zawartych w dokumentacji medycznej.” (6) Zatwierdzony tekst skróconej klauzuli informacyjnej: „Dane osobowe przetwarzane są w celu obsługi zapytania. Szczegółowe informacje dotyczące przetwarzania danych osobowych znajdują się w Polityce prywatności.” Słowa „Polityce prywatności” są aktywnym odnośnikiem do podstrony z D-207. (7) Nie wymaga się obowiązkowego checkboxa zgody RODO, jeżeli istnieje inna właściwa podstawa prawna przetwarzania danych.
- **Uzasadnienie:** Zachowanie adresu nie oznacza zatwierdzenia bezpośredniego przesyłania danych pacjentów do Gmaila; kwestia pozostaje otwarta i wymaga rozstrzygnięcia przed uruchomieniem formularza. Podstawa prawna przetwarzania nie została ustalona. Konflikty do rozstrzygnięcia, bez zmiany statusów wpisów: (a) pkt 7 a obowiązkowe zaznaczenie pola w D-051 i D-176; (b) pkt 5 a tekst ostrzeżenia w D-176. Wdrożenie zatwierdzonych tekstów wymaga osobnego zadania.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie dokumentacyjne, FO1)
- **Status:** Zastąpiona przez D-213 i D-214

### D-209 – Google Analytics 4: przygotowanie i zasady zgód
- **Data:** 2026-12-04
- **Obszar:** Analityka / prywatność
- **Opis:** (1) Strona jest przygotowywana do integracji Google Analytics 4. (2) Zatwierdzono Google Consent Mode v2 w wariancie Basic. (3) Nie włącza się Google Signals. (4) Nie włącza się personalizacji reklam. (5) Do analityki nie przekazuje się treści formularza ani danych identyfikujących pacjentów. (6) Przed wdrożeniem wymagana jest weryfikacja ryzyka ujawniania informacji dotyczących zdrowia przez adresy URL, zdarzenia i parametry analityczne.
- **Uzasadnienie:** Termin uruchomienia GA4 nie jest tu ustalony; D-132 (GA4 odłożone na start) pozostaje bez zmian. Szczegółowa konfiguracja GA4 jest kwestią otwartą. Zgodność Consent Mode v2 Basic z zasadą „bez bannera cookies, jeśli prawo na to pozwala” (1-55, pkt 20) do rozstrzygnięcia razem z D-210.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie dokumentacyjne, GA4)
- **Status:** Zatwierdzona

### D-210 – Cookies i ustawienia prywatności: stały odnośnik w stopce
- **Data:** 2026-12-04
- **Obszar:** Prywatność / cookies
- **Opis:** (1) W stopce strony będzie dostępny stały odnośnik umożliwiający zmianę i wycofanie zgód. (2) Konkretny mechanizm zarządzania zgodami nie został tą decyzją ustalony.
- **Uzasadnienie:** Mechanizm (własny lub zewnętrzny, pozycja R7) jest kwestią otwartą. Zgodność z zasadą z 1-55, pkt 20 do rozstrzygnięcia.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie dokumentacyjne, cookies)
- **Status:** Zatwierdzona

### D-211 – IQdental: integracja po pierwszej publikacji
- **Data:** 2026-12-04
- **Obszar:** Integracje / rezerwacje
- **Opis:** (1) Integracja IQdental nie będzie dostępna podczas pierwszej publikacji strony. (2) Planowane wdrożenie nastąpi w ciągu miesiąca od pierwszej publikacji. (3) Przed uruchomieniem integracji należy zaktualizować politykę prywatności i zweryfikować wymagania dotyczące ochrony danych.
- **Uzasadnienie:** Uszczegółowienie zapisu „IQ Dental później” (1-55, pkt 14 i To Do Later, pkt 2).
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie dokumentacyjne, IQdental)
- **Status:** Zatwierdzona

### D-212 – Zgody w formularzu kontaktowym: zastąpienie D-051
- **Data:** 2026-12-04
- **Obszar:** Prywatność / formularz
- **Opis:** (1) Zastępuje D-051 w całości. (2) Brak obowiązkowej zgody marketingowej. (3) Brak obowiązkowego checkboxa zgody RODO, jeżeli istnieje inna właściwa podstawa prawna przetwarzania danych. (4) Podstawa prawna przetwarzania danych z formularza wymaga potwierdzenia przed wdrożeniem formularza. (5) Ostateczne brzmienie i podstawa prawna podlegają kontroli prawnej.
- **Uzasadnienie:** Korekta R1 po review PR #28, zaakceptowana przez właściciela. Pkt 2 i 5 zachowują treść D-051. Wpis nie rozstrzyga, czy checkbox jest obowiązkowy, gdy nie ma innej podstawy prawnej.
- **Źródło:** rozmowa właściciela z 2026-12-04 (korekta R1, PR #28)
- **Status:** Zatwierdzona

### D-213 – Formularz kontaktowy PL: kompletny wpis (zastępuje D-176 i D-208)
- **Data:** 2026-12-04
- **Obszar:** Formularz / Kontakt
- **Opis:** (1) Teksty formularza: nagłówek „Napisz do nas”; etykiety „Imię”, „Adres e-mail”, „Numer telefonu”, „Wiadomość”; przycisk „Wyślij wiadomość”; komunikaty walidacji, wysyłania, sukcesu („Dziękujemy! Wiadomość została wysłana.”) i błędu wysyłki; teksty dla czytników ekranu. Pełny wykaz zatwierdzonych tekstów: `docs/WZORZEC_KONTAKTU.md` pkt 4, z zastrzeżeniami z pkt 5–7 niniejszego wpisu. (2) Działanie: klasyczny formularz z polem treści wiadomości; pola obowiązkowe zgodnie z D-050; limit 2000 znaków i wyróżnienie licznika od 1800 znaków; obsługa krajowych i zagranicznych numerów telefonów; blokada przycisku w trakcie wysyłania; zachowanie wpisanych danych po błędzie; fokus na pierwszym błędnym polu i komunikaty dla czytników ekranu (`aria-invalid`, `aria-describedby`, `role="status"`); dekoracyjny znak „!” ukryty przed czytnikami ekranu; bez załączników. (3) Wcześniejsze decyzje wymienione w D-176 pkt 3 (m.in. D-003, D-018, D-039, D-050–D-055, D-057, D-071, D-077, D-080–D-082, D-095–D-099, D-116–D-118) obowiązują z wyjątkami: D-003 zastąpiona przez D-214; D-051 zastąpiona przez D-212; D-052 w zakresie adresu odbiorcy zastąpiona przez D-214; D-055 zastąpiona przez D-215; D-018 zmieniona w zakresie treści ostrzeżenia przez pkt 5 (bez zmiany statusu, D-204 pkt 4). (4) Akceptacja wyglądu i tekstów formularza demonstracyjnego nie zamyka weryfikacji prawnej (w tym D-212) ani nie zatwierdza produkcyjnego mechanizmu wysyłki (D-214). Aktualizacja `docs/UI_LABELS_PL_EN.md` przy przygotowaniu wersji EN. (5) Zatwierdzony tekst ostrzeżenia, zastępujący ostrzeżenie z D-176 pkt 1: „Formularz służy wyłącznie do kontaktu organizacyjnego z gabinetem. Prosimy nie podawać informacji dotyczących stanu zdrowia ani danych zawartych w dokumentacji medycznej.” (6) Zatwierdzony tekst skróconej klauzuli informacyjnej: „Dane osobowe przetwarzane są w celu obsługi zapytania. Szczegółowe informacje dotyczące przetwarzania danych osobowych znajdują się w Polityce prywatności.” Słowa „Polityce prywatności” są aktywnym odnośnikiem do `/polityka-prywatnosci` (D-207). (7) Pole „Zapoznałem się z polityką prywatności.” jest warunkowe zgodnie z D-212; komunikat „Potwierdź zapoznanie się z polityką prywatności.” stosuje się tylko wtedy, gdy pole jest obowiązkowe.
- **Uzasadnienie:** Korekta R2 po review PR #28: zastąpienie D-176 kompletnym wpisem. Zachowano wymagania D-176 (teksty, działanie, dostępność, zachowanie danych po błędzie). Uwzględniono nowe ostrzeżenie, klauzulę i warunkowy checkbox. Wpis zastępuje też D-208. Zmiana tekstów na stronie i we wzorcu wymaga osobnego zadania wdrożeniowego; zatwierdzonych tekstów nie zmienia się „dla spójności”.
- **Źródło:** rozmowa właściciela z 2026-12-04 (korekta R2, PR #28); zastąpiony wpis: D-176 (K2, K3)
- **Status:** Zatwierdzona

### D-214 – Technologia, odbiorca i poczta formularza (zastępuje D-003)
- **Data:** 2026-12-04
- **Obszar:** Formularz / poczta / hosting formularza
- **Opis:** (1) Architektura: klasyczny formularz kontaktowy; PHP po stronie serwera; PHPMailer; uwierzytelniony SMTP Hostido z szyfrowaniem; HTTPS; walidacja po stronie serwera; brak dodatkowej bazy danych wiadomości; brak załączników; brak zewnętrznych płatnych usług obsługujących formularz. (2) Dane uwierzytelniające SMTP nie mogą znajdować się w publicznym repozytorium ani być dostępne z poziomu przeglądarki. (3) Odbiorcą wiadomości z formularza jest kontakt@kasiadent.pl; skrzynka jest utrzymywana na Hostido. (4) Wiadomości z formularza nie są automatycznie przekazywane do Gmaila. (5) Adres drkasiadent@gmail.com pozostaje dotychczasowym adresem kontaktowym gabinetu; nie jest odbiorcą wiadomości z formularza. Nie zmienia się automatycznie zatwierdzonych treści podstron ani widocznych danych kontaktowych. (6) Przed uruchomieniem formularza należy zweryfikować umowę powierzenia z Hostido, zakres obsługi poczty, kopie zapasowe, retencję i zabezpieczenia dostępu. (7) Szczegóły implementacyjne pozostają na właściwy etap techniczny.
- **Uzasadnienie:** Korekty R4 i R5 po review PR #28. Zastępuje D-003 w całości (Formspree zastąpiony architekturą Hostido i PHP). Zastępuje też D-208 w zakresie adresu odbiorcy i wysyłki (razem z D-213). W zakresie adresu odbiorcy zmienia część D-052; pozostała część D-052 (Reply-To) obowiązuje bez zmian, a status D-052 nie zmienia się (D-204 pkt 4).
- **Źródło:** rozmowa właściciela z 2026-12-04 (korekty R4, R5, PR #28)
- **Status:** Zatwierdzona

### D-215 – Zabezpieczenia antyspamowe (zastępuje D-055)
- **Data:** 2026-12-04
- **Obszar:** Formularz / antyspam
- **Opis:** (1) Zatwierdzono podstawowe zabezpieczenia: honeypot; kontrola minimalnego czasu wypełniania formularza; ograniczenie częstotliwości wysyłania; walidacja po stronie serwera; ochrona przed wstrzykiwaniem nagłówków pocztowych. (2) Na start nie stosuje się Google reCAPTCHA ani Cloudflare Turnstile. (3) Dodatkowe rozwiązania są rozważane tylko w przypadku rzeczywistej potrzeby. (4) Progi i algorytmy nie są ustalone w tym wpisie.
- **Uzasadnienie:** Korekta FO1-R5 po review PR #28. Zastępuje D-055 (Cloudflare Turnstile) w całości. Wykrywanie duplikatów, zapisane w 1-55 pkt 17, nie zostało ujęte w tym wpisie; wymaga potwierdzenia właściciela.
- **Źródło:** rozmowa właściciela z 2026-12-04 (korekta FO1-R5, PR #28)
- **Status:** Zatwierdzona

### D-216 – Mechanizm zarządzania zgodami (uzupełnia D-210)
- **Data:** 2026-12-04
- **Obszar:** Prywatność / cookies
- **Opis:** (1) Zatwierdzono własny, prosty mechanizm zarządzania zgodami, bez płatnego abonamentu. (2) Wymagania: zgodność z Google Consent Mode v2 Basic przy przyszłym wdrożeniu GA4 (D-209); faktyczne blokowanie opcjonalnych technologii przed uzyskaniem wymaganej zgody; równie łatwe zaakceptowanie i odrzucenie opcjonalnych zgód; możliwość wyboru kategorii; zapamiętanie wyboru; możliwość zmiany i wycofania zgody; dostęp do ustawień prywatności ze stopki (D-210). (3) Przy pierwszej publikacji mechanizm jest wymagany tylko wtedy, gdy rzeczywiste funkcje strony wymagają uzyskiwania zgód (D-217). (4) Wygląd i finalne teksty mechanizmu nie są ustalone w tym wpisie.
- **Uzasadnienie:** Korekta FO1-R7 po review PR #28. Uzupełnia D-210 o konkretny mechanizm (D-210 pkt 2 był otwarty); status D-210 bez zmian (D-204 pkt 4). Własne rozwiązanie uzasadnia brak płatnego abonamentu i ograniczenie zależności od zewnętrznych dostawców (D-221).
- **Źródło:** rozmowa właściciela z 2026-12-04 (korekta FO1-R7, PR #28)
- **Status:** Zatwierdzona

### D-217 – Pierwsza publikacja: cookies, GA4 i usługi zewnętrzne
- **Data:** 2026-12-04
- **Obszar:** Publikacja / prywatność / analityka
- **Opis:** (1) Pierwsza publikacja bez bannera cookies, pod warunkiem potwierdzenia przed publikacją, że rzeczywiste działanie strony nie wymaga uzyskiwania uprzednich zgód. Brak bannera nie jest bezwarunkową decyzją. (2) Zakres pierwszej publikacji: Google Search Console; GA4 nieaktywne; lokalne czcionki i biblioteki (D-219); formularz kontaktowy bez zbędnych usług zewnętrznych; lokalna grafika zastępcza mapy lub odnośnik do Google Maps, jeżeli interaktywna mapa wymaga zgody (D-220). (3) Przed publikacją należy zweryfikować cookies, pamięć przeglądarki, połączenia zewnętrzne oraz pozostałe technologie mogące wymagać zgody. (4) Jeżeli weryfikacja wykaże konieczność uzyskiwania zgód, mechanizm zgód (D-216) musi zostać wdrożony przed uruchomieniem odpowiednich funkcji. (5) GA4 pozostaje odłożone zgodnie z D-132. Wymagania przyszłej integracji określa D-209; nie nakładają obowiązku jej uruchomienia podczas pierwszej publikacji.
- **Uzasadnienie:** Korekty R3 i R4 po review PR #28. Zakres pierwszej publikacji doprecyzowuje zasadę „bez bannera cookies, jeśli prawo na to pozwala” (1-55 pkt 20); dokument historyczny nie jest zmieniany. Wcześniejsze ograniczenia dotyczące GA4 (D-132, D-209) pozostają bez zmian.
- **Źródło:** rozmowa właściciela z 2026-12-04 (korekty R3, R4, PR #28)
- **Status:** Zatwierdzona

### D-218 – Hosting: Hostido (zastępuje D-002)
- **Data:** 2026-12-04
- **Obszar:** Hosting
- **Opis:** (1) Wybrany dostawca hostingu: Hostido. (2) Wybór dostawcy nie oznacza potwierdzenia zakupu konkretnego pakietu ani zakończenia konfiguracji produkcyjnej. (3) Przed uruchomieniem należy zweryfikować parametry wybranego pakietu, pocztę, PHP, SMTP, zabezpieczenia i warunki powierzenia danych.
- **Uzasadnienie:** Korekta HO1 po review PR #28. Zastępuje D-002 (wybór odłożony do etapu przed publikacją). Częściowo zmienia D-139 (w części „bez wyboru konkretnego hostingu”) i D-140 pkt 1 (w części dotyczącej wyboru); statusy tych wpisów bez zmian (D-204 pkt 4). Ten wpis nie potwierdza zakupu pakietu.
- **Źródło:** rozmowa właściciela z 2026-12-04 (korekta HO1, PR #28)
- **Status:** Zatwierdzona

### D-219 – Czcionki i biblioteki JavaScript: lokalne przechowywanie
- **Data:** 2026-12-04
- **Obszar:** Wydajność / licencje / architektura
- **Opis:** (1) Zatwierdzono lokalne przechowywanie czcionek i bibliotek JavaScript zamiast pobierania przez przeglądarkę z zewnętrznych CDN. (2) Dotyczy również bibliotek GSAP, ScrollTrigger i Lenis. (3) Zachować obowiązujące licencje, wymagane informacje licencyjne, kontrolę wersji oraz wcześniej zatwierdzony wygląd i funkcjonalność. (4) Tym wpisem nie pobiera się bibliotek ani czcionek.
- **Uzasadnienie:** Korekta FO1-R9 po review PR #28. W rejestrze nie znaleziono wcześniejszej decyzji dopuszczającej CDN ani wpisu zatwierdzającego GSAP, ScrollTrigger i Lenis. Wpis nie zastępuje żadnej decyzji. Podstawę zatwierdzenia tych bibliotek należy potwierdzić, bo nie jest zapisana w repozytorium.
- **Źródło:** rozmowa właściciela z 2026-12-04 (korekta FO1-R9, PR #28)
- **Status:** Zatwierdzona

### D-220 – Google Maps: zachowanie przed zgodą (uzupełnia D-177)
- **Data:** 2026-12-04
- **Obszar:** Mapa / Kontakt / prywatność
- **Opis:** (1) Docelowo zachowuje się preferencję interaktywnej mapy Google na stronie Kontakt (zgodnie z D-105 i D-177). (2) Nie zatwierdzono ładowania zasobów Google przed wymaganą zgodą. (3) Jeżeli mapa wymaga zgody, przed jej uzyskaniem wyświetla się lokalny element zastępczy lub odnośnik do Google Maps. (4) Wybór konkretnego wyglądu i technicznego sposobu integracji nie jest rozstrzygnięty w tym wpisie.
- **Uzasadnienie:** Korekta po review PR #28. Uzupełnia D-177 pkt 3 (rozwiązanie na wypadek wymaganej zgody). D-177 pkt 1 (bez dodatkowego kliknięcia) pozostaje w zakresie, w którym mapa nie wymaga zgody; status D-177 bez zmian (D-204 pkt 4). Do potwierdzenia przez właściciela: relacja pkt 3 do wariantu „z ładowaniem po kliknięciu”, odrzuconego w D-177.
- **Źródło:** rozmowa właściciela z 2026-12-04 (korekta, PR #28)
- **Status:** Zatwierdzona

### D-221 – Zasada projektowa: prostota, koszty i samodzielność
- **Data:** 2026-12-04
- **Obszar:** Zasady ogólne projektu
- **Opis:** (1) Minimalizujemy złożoność techniczną i nakład pracy. (2) Ograniczamy koszty stałe i zależność od zewnętrznych dostawców. (3) Preferujemy samodzielność i proste rozwiązania. (4) Korzystamy ze sprawdzonych darmowych bibliotek i narzędzi, jeżeli pozwalają uniknąć zbędnej pracy. (5) Nie tworzymy własnych odpowiedników istniejących rozwiązań bez uzasadnienia. (6) Nie wprowadzamy płatnych usług, abonamentów ani dodatkowych zależności bez uzasadnienia i akceptacji właściciela. (7) Prostota i oszczędność nie mogą ograniczać bezpieczeństwa, dostępności, ochrony danych ani zgodności z prawem.
- **Uzasadnienie:** Ogólny kierunek rozwoju zatwierdzony przez właściciela 2026-12-04. Nie zmienia ról ani zasad współpracy określonych w `CLAUDE.md` i w D-001.
- **Źródło:** rozmowa właściciela z 2026-12-04 (korekta PR #28, pkt 2)
- **Status:** Zatwierdzona

### D-222 – Polityka prywatności PL: treść zatwierdzona jako wersja przedpublikacyjna
- **Data:** 2026-12-04
- **Obszar:** Prywatność / treści
- **Opis:** (1) Zatwierdzono treść polityki prywatności PL jako wersję przedpublikacyjną: `content/polityka-prywatnosci_pl.md`, sekcje 1–11. Zmiany względem zatwierdzonego tekstu wyłącznie techniczne w formatowaniu, zgodnie z konwencją plików treści: usunięto końcowe spacje, a wiersze bloku adresowego zapisano jako osobne akapity. Słowa, interpunkcja i kolejność sekcji bez zmian. (2) Właściciel wyraził zgodę na umieszczenie w publicznej treści polityki oraz w repozytorium identyfikatorów działalności gospodarczej: NIP i REGON, wyłącznie danych zatwierdzonych w zadaniu PR1. Wydruk CEIDG i pozostałe dane z tego dokumentu nie są przechowywane w repozytorium. (3) Potwierdzenie lokalizacji serwerów Hostido pozostaje warunkiem publikacji; zdanie o serwerach w Polsce (sekcja 7) nie jest jeszcze potwierdzone. (4) Aktualizacja polityki przed uruchomieniem GA4 pozostaje obowiązkowa; zdanie o braku celów analitycznych (sekcja 9) dotyczy stanu przed uruchomieniem GA4. (5) Weryfikacja localStorage i innych technologii nastąpi na etapie testowania gotowej strony; treść nie jest w tym zakresie zmieniana. (6) Treść nie zawiera uwag roboczych ani list kontrolnych; warunki publikacji są w przewodniku wdrożenia (lista kontrolna, pozycja 8).
- **Uzasadnienie:** Rozstrzygnięcia właściciela R2–R6 w zadaniu PR1 z 2026-12-04. Zgodne z D-207 (osobna podstrona, dane administratora, retencja 180 dni, IOD warunkowo), D-214 (poczta formularza, brak przekazywania do Gmaila) oraz D-216 i D-217 (mechanizm zgód i pierwsza publikacja). Nie jest to zakończenie weryfikacji prawnej (D-004) ani potwierdzenie zgodności z konfiguracją produkcyjną. Według oświadczenia właściciela wydruk CEIDG z 2026-12-04 potwierdza nazwę działalności, NIP i REGON, ale nie zawiera jeszcze adresu gabinetu w Redzie; aktualizacja CEIDG jest warunkiem publikacji.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie PR1, rozstrzygnięcia R2–R6)
- **Status:** Zatwierdzona

### D-223 – Polityka prywatności PL: ustawienia SEO i metadane
- **Data:** 2026-12-04
- **Obszar:** SEO / prywatność
- **Opis:** (1) Adres PL: `/polityka-prywatnosci`; docelowy adres EN: `/en/privacy-policy` (wersja EN na późniejszym etapie). (2) H1: „Polityka prywatności”. (3) metaTitle: „Polityka prywatności | dr KASIA DENT”. (4) metaDescription: „Informacje dotyczące przetwarzania danych osobowych, formularza kontaktowego i plików cookies na stronie gabinetu dr KASIA DENT w Redzie.”. (5) Robots: noindex, follow. (6) Podstrona wykluczona z `sitemap.xml` i nieblokowana w `robots.txt`, aby robot mógł odczytać noindex. (7) Podstrona publicznie dostępna; odnośnik w stopce (D-210) oraz odnośnik przy formularzu kontaktowym (klauzula z D-213). (8) Zmiana zatwierdzonych wartości wymaga osobnej zgody.
- **Uzasadnienie:** Rozstrzygnięcie R1 (opcja 1): zachowanie zgodności z D-154 (generator wymaga metaDescription) i D-202 (klucze metaTitle i metaDescription). Zgodne z D-206 (sitemap zawiera tylko adresy przeznaczone do indeksowania). Decyzja nie zmienia generatora, jego walidacji ani D-154 i D-202.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie PR1, rozstrzygnięcie R1)
- **Status:** Zatwierdzona

### D-224 – Priorytet SEO projektu i audyt przed publikacją
- **Data:** 2026-12-04
- **Obszar:** SEO / publikacja
- **Opis:** (1) Widoczność strony w Google, szczególnie na lokalne frazy związane z usługami stomatologicznymi, jest jednym z głównych priorytetów projektu. (2) Przed publikacją strony wykonuje się obowiązkowy audyt SEO. Zakres: analiza słów kluczowych i intencji wyszukiwania; analiza konkurencji lokalnej w Redzie, Rumi i Wejherowie; weryfikacja przypisania fraz do podstron; kontrola meta title, meta description i H1; kontrola linkowania wewnętrznego; kontrola canonical, indeksowania, sitemap i robots.txt; weryfikacja danych strukturalnych; kontrola wydajności, wersji mobilnej i Core Web Vitals; przygotowanie Google Search Console; zapewnienie spójności danych gabinetu z Profilem Firmy w Google. (3) Cel: docelowo najważniejsze podstrony wyświetlane jako linki rozszerzone (sitelinks), podobnie jak w OWS Stomatologia. Nie gwarantuje się wyświetlania, liczby ani kolejności. (4) Audyt nie został wykonany w tym wpisie. (5) Metadane innych podstron nie zmieniają się; przyszłe rekomendacje zmian wymagają akceptacji właściciela.
- **Uzasadnienie:** Priorytet zatwierdzony przez właściciela w zadaniu PR1 z 2026-12-04. Nie zmienia zasady równego priorytetu siedmiu usług (D-128) ani zasad z D-206. Zakres audytu wynika z punktów 5, 7, 8, 9 i 12 dokumentu SEO.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie PR1, sekcja 6)
- **Status:** Zatwierdzona

### D-225 – Strona 404 PL: treść zatwierdzona
- **Data:** 2026-12-04
- **Obszar:** Strona 404 / treść
- **Opis:** (1) Zatwierdzona treść strony 404 PL: oznaczenie błędu „404”; H1 „Nie znaleziono strony”; tekst „Strona, której szukasz, nie istnieje lub została przeniesiona.”; przycisk „Wróć na stronę główną”. (2) Treść zapisana w `content/strona-404_pl.md`; zatwierdzonego tekstu nie zmieniano. (3) Treść jest zatwierdzona; strona HTML nie została wygenerowana.
- **Uzasadnienie:** Zatwierdzenie właściciela w zadaniu 404-PL z 2026-12-04. Uzupełnia D-044 (strona 404 PL/EN z linkiem do strony głównej i poprawnym kodem HTTP 404) bez zmiany jego zakresu.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie 404-PL, sekcja 2)
- **Status:** Zatwierdzona

### D-226 – Strona 404 PL: kierunek wizualny
- **Data:** 2026-12-04
- **Obszar:** Strona 404 / wygląd
- **Opis:** (1) Zaakceptowany kierunek: prosty, elegancki wygląd zgodny z dotychczasowym projektem; zatwierdzone logo, nagłówek i stopka; jasne tło głównej części strony; wyśrodkowana kompozycja; duże oznaczenie 404; krótka niebieska kreska dekoracyjna; H1; jednozdaniowy komunikat; jeden przycisk; bez zdjęć, ilustracji, animacji i dodatkowych sekcji. (2) Wykorzystać istniejące komponenty, tokeny kolorystyczne, typografię i style przycisków; nie tworzyć nowego systemu wizualnego. (3) Końcowe zatwierdzenie wyglądu nastąpi po ocenie prototypu lokalnego; prototyp w tym zadaniu nie został wykonany.
- **Uzasadnienie:** Akceptacja kierunku przez właściciela w zadaniu 404-PL. Zgodne z zasadą spójności nagłówka, stopki i przycisków (CLAUDE.md, pkt 4).
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie 404-PL, sekcja 4)
- **Status:** Zatwierdzona

### D-227 – Strona 404 PL: jeden przycisk powrotu
- **Data:** 2026-12-04
- **Obszar:** Strona 404 / nawigacja
- **Opis:** (1) Strona 404 ma jeden przycisk „Wróć na stronę główną” prowadzący do strony głównej PL. (2) Bez automatycznego przekierowania na stronę główną. (3) Sposób zapisu adresu odnośnika i ścieżek do zasobów przy nieistniejących adresach o dowolnej głębokości nie jest rozstrzygnięty tą decyzją; wymaga osobnej decyzji właściciela w związku z D-142 (względne ścieżki i środowisko `/test/`).
- **Uzasadnienie:** Zadanie 404-PL, sekcje 3 i 5. Zgodne z D-044 (link do strony głównej) oraz z D-142 (reguły 404 i adresy kanoniczne).
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie 404-PL, sekcje 3–5)
- **Status:** Zatwierdzona

### D-228 – Strona 404 PL: metadane i ustawienia SEO
- **Data:** 2026-12-04
- **Obszar:** SEO / strona 404
- **Opis:** (1) metaTitle: „Nie znaleziono strony (404) | dr KASIA DENT”. (2) metaDescription: „Nie znaleziono strony. Wróć na stronę główną gabinetu dr KASIA DENT w Redzie.”. (3) Robots: noindex, follow. (4) Wykluczenie z `sitemap.xml`; robots.txt nie blokuje odczytu noindex. (5) Docelowy kod odpowiedzi HTTP 404; bez automatycznego przekierowania na stronę główną. (6) Wersja EN – patrz D-229. (7) Zmiana generatora ani jego walidacji wymaga osobnej zgody.
- **Uzasadnienie:** Zatwierdzenie właściciela (zadanie 404-PL, sekcja 3). Zgodne z D-154 i D-202 (metaTitle i metaDescription z pliku treści), D-206 (sitemap tylko dla adresów przeznaczonych do indeksowania) oraz D-044 (kod 404).
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie 404-PL, sekcja 3)
- **Status:** Zatwierdzona

### D-229 – Strona 404: wersja angielska na etapie tłumaczenia
- **Data:** 2026-12-04
- **Obszar:** Strona 404 / EN
- **Opis:** Wersja angielska strony 404 (`/en/404`) zostanie przygotowana na etapie tłumaczenia całej strony; w zadaniu 404-PL nie jest tworzona ani zatwierdzana.
- **Uzasadnienie:** Zatwierdzenie właściciela (zadanie 404-PL, sekcja 6); zgodne z D-169 (najpierw kompletna strona PL, następnie wersja EN).
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie 404-PL, sekcja 6)
- **Status:** Zatwierdzona

### D-230 – Strona 404: wariant produkcyjny i testowy oraz ograniczony wyjątek od D-142
- **Data:** 2026-12-04
- **Obszar:** Strona 404 / adresy i zasoby
- **Opis:** (1) Zatwierdzono wariant B: jeden szablon strony 404 (nagłówek, nawigacja, stopka i dolny pasek z zatwierdzonego prototypu D; treść z `content/strona-404_pl.md`) z parametrem prefiksu środowiska: produkcja `/`, środowisko testowe `/test/`. Warianty generowane z tego samego źródła; nie utrzymuje się dwóch niezależnych szablonów. (2) Ograniczony wyjątek od D-142 wyłącznie dla dokumentów obsługi błędu 404: odnośniki i zasoby są adresami absolutnymi z prefiksem środowiska, dzięki czemu działają niezależnie od głębokości adresu, który wywołał błąd; w środowisku testowym nie prowadzą do produkcji. Wyjątek nie zmienia D-142 dla pozostałych stron; D-142 pozostaje bez zmian. (3) Docelowe wskazanie błędu 404 na hostingu: `ErrorDocument 404 /404.html` w katalogu głównym oraz `ErrorDocument 404 /test/404.html` w katalogu `/test/` (lokalny dokument błędu, z zachowaniem kodu HTTP 404). Dyrektywy wymagają konfiguracji hostingu, która nie nastąpiła w tym zadaniu. (4) Kod HTTP 404 nie został zweryfikowany: w środowisku brak Apache, a lokalny serwer podglądu nie obsługuje stron błędu. Kontrola jest obowiązkowym testem przedpublikacyjnym.
- **Uzasadnienie:** Rozstrzygnięcie właściciela (zadanie 404-PL, R1). Względne ścieżki z D-142 nie mogą zapewnić poprawnych zasobów i odnośników dla adresu o dowolnej głębokości. Zatwierdzone pliki (`d/style.css`, `shared/proto.js`, logo, fonty) są kopiowane bajt w bajt bez zmian.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie 404-PL, R1, R4)
- **Status:** Zatwierdzona

### D-231 – Strona 404: zmiana generatora (szablon S9, prefiks środowiska, rejestr)
- **Data:** 2026-12-04
- **Obszar:** Narzędzia / generator
- **Opis:** (1) Zgoda na minimalną zmianę `narzedzia/generuj.py` w `kasiadent-podstrony-raport`: szablon S9 dla strony 404 (przełącznik `--strona-404`), obsługa prefiksu środowiska, kontrola wariantu i zapis wyłącznie do katalogu `podstrony-test-*`, z zachowaniem wielkości liter w nazwach plików (osobna funkcja `zapisz_404`). Zgoda obejmuje także aktualizację wpisu 404 w rejestrze `dane/strony.js` (plik prototypu, status „do-akceptacji”, EN „nie-rozpoczeta”). (2) Ogólna walidacja, pozostałe szablony i wygląd innych podstron nie zmieniły się. Wynik `--sprawdz` oraz wynik generowania stron usług i strony zbiorczej (PL, bez zapisu) są identyczne (sha256) przed i po zmianie. (3) Zabezpieczenie: `narzedzia/kopie-przed-404-pl/` (generuj.py, strony.js, URL_MAP_PL_EN.md, sumy SHA-256). Przywrócenie: skopiowanie plików z tego katalogu na miejsce oryginałów. (4) Stała `STRONA` w generatorze wskazuje `D:/Temp/Dokumenty/Kuguar/Strona`, a na tym komputerze tej ścieżki nie ma; generator nie uruchomi się bez zmiany ścieżek. Zmiana ścieżek nie była objęta zgodą i nie została wykonana; do decyzji właściciela. Lokalne kontrole wykonano, uruchamiając generator z podmienioną w pamięci stałą `STRONA` (plik generatora pozostał bez tej zmiany).
- **Uzasadnienie:** Rozstrzygnięcie właściciela (zadanie 404-PL, R2). Generator nie miał szablonu S9, dlatego rejestr oznaczał stronę 404 jako „zablokowaną”.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie 404-PL, R2, R5)
- **Status:** Zatwierdzona

### D-232 – Mapa URL: dokument techniczny strona błędu 404
- **Data:** 2026-12-04
- **Obszar:** Mapa URL / SEO
- **Opis:** (1) Dodano do `content/docs/URL_MAP_PL_EN.md` wiersz „Strona błędu 404 (dokument techniczny, nie podstrona indeksowana)”: PL `/404`, EN `/en/404` (planowana; bez implementacji na tym etapie). (2) Dokument oznaczono jako specjalny dokument techniczny. Obowiązują: odpowiedź HTTP 404 (rzeczywisty kod), `noindex, follow` i wykluczenie z `sitemap.xml`. (3) Istniejące adresy pozostałych stron bez zmian.
- **Uzasadnienie:** Rozstrzygnięcie właściciela (zadanie 404-PL, R3); zgodne z D-044, D-206 i D-228.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie 404-PL, R3)
- **Status:** Zatwierdzona

### D-233 – Strona 404 PL: końcowa akceptacja wyglądu i blokada prototypu
- **Data:** 2026-12-04
- **Obszar:** Strona 404 / wygląd i kontrola zmian
- **Opis:** (1) Właściciel zaakceptował końcowy wygląd prototypu strony 404 bez poprawek: `kasiadent-prototypy/podstrony-test-404-pl-2/404.html` (produkcja, prefiks `/`) oraz `test/404.html` (środowisko testowe, prefiks `/test/`). Uzupełnia D-226 (kierunek wizualny) o końcową akceptację. (2) Zaakceptowano usunięcie paska przeglądu prototypu z wariantów 404 oraz atrybutu `aria-current` z pozycji „Start” na stronie błędu. (3) Zatwierdzony prototyp objęto istniejącym mechanizmem blokady generatora (lista „zablokowane” w `narzedzia/uslugi.json`): oba pliki HTML oraz arkusze `assets/css/blad-404.css` obu wariantów są chronione sumami SHA-256. Każda zmiana wymaga nowej zgody i kontrolowanej aktualizacji zgodnie z D-154. (4) Nie zmieniono ścieżek generatora (stała `STRONA`, D-231 pkt 4) ani funkcji `zapisz()`, która przez `normcase()` zmienia nazwy plików na małe litery na Windows; obie kwestie zostaną rozstrzygnięte w następnym zbiorczym pakiecie. Pliki stron 404 zapisuje osobna funkcja `zapisz_404` (D-231).
- **Uzasadnienie:** Akceptacja końcowa właściciela w zadaniu 404-PL. Blokada zgodna z mechanizmem kontrolowanej aktualizacji zaakceptowanych plików (D-154).
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie 404-PL, zamknięcie)
- **Status:** Zatwierdzona

### D-234 – Ikona menu mobilnego: trzy kreski 28 px i krzyżyk; globalne zastosowanie
- **Data:** 2026-12-04
- **Obszar:** Wygląd / nawigacja mobilna
- **Opis:** (1) Zaakceptowano ostateczny wygląd hamburgera i krzyżyka z wariantu roboczego `kasiadent-prototypy/d-ikona-menu/` (po porównaniu z mobilną wersją OWS Stomatologia) oraz globalne zastosowanie na stronie głównej i wszystkich podstronach. (2) Specyfikacja: hamburger – trzy jednakowe poziome kreski, długość 28 px, grubość 1,5 px, odstęp 6 px (środki kresek na wysokości 9, 15 i 21 px w ikonie 30 px, wyśrodkowane względem przycisku), zaokrąglone zakończenia, kolor `#113269`; powierzchnia dotykowa 48 × 48 px; krzyżyk – dwie zewnętrzne kreski przesunięte o 6 px do środka i obrócone o ±45°, środkowa znika, ta sama grubość i długość; animacja 200 ms, ease-out, tylko `transform` i `opacity`. (3) Zastąpione w zakresie wyglądu hamburgera i krzyżyka: specyfikacja C7 z D-138 (kreski równej długości 2,5 / 2,0 / 2,5 px, kwadratowe zakończenia, animacja ease 200 ms). Pozostałe ustalenia C7 bez zmian: kolor granatowy, klawiatura, Escape, kliknięcie poza menu, `aria-expanded`, dostępna etykieta, `prefers-reduced-motion` wyłącza ruch, nie działanie menu. (4) Zakres techniczny: zmieniono wyłącznie blok hamburgera w zatwierdzonym arkuszu `kasiadent-prototypy/d/style.css` (wspólnym dla strony głównej i podstron) oraz w kopiach arkusza wariantów 404 (produkcja i test), wygenerowanych generatorem. Markup (trzy kreski w przycisku i w krzyżyku panelu) i JavaScript bez zmian. (5) Blokady (D-154): zmiana dotyczy wyłącznie arkusza CSS, który nie jest zablokowany; zablokowane pliki HTML nie zmieniły sum SHA-256 (20 wpisów sprawdzonych, `narzedzia/uslugi.json` bez zmian; kopia przed zmianą w `narzedzia/kopie-przed-d234/`). Generator `--sprawdz` zgodny z blokadami. Generator nie wymagał zmiany szablonu: kopiuje zatwierdzony arkusz przy generowaniu wariantów 404 i wszystkie podstrony linkują go wprost. (6) Zasięg: strona główna i 202 aktywne strony z hamburgerem. Strony wycofane (`wycofane-c3-*`), archiwalne (`archiwum`) i zaakceptowane wersje w `kasiadent-podstrony-raport/narzedzia/zaakceptowane-wersje/` pozostają bez zmian jako historia.
- **Uzasadnienie:** Akceptacja ostatecznego wyglądu i zlecenie globalnego wdrożenia (2026-12-04). Zmiana wprowadzona kolejnym wpisem, bez edycji treści D-138; status D-138 zaktualizowano wyłącznie w zakresie zastąpionym.
- **Źródło:** rozmowa właściciela z 2026-12-04 (akceptacja wariantu d-ikona-menu i zadanie wdrożenia)
- **Status:** Zatwierdzona

### D-235 – O mnie PL: fotografie wariantu B – pliki, WebP 80 %, teksty alternatywne i kadry (R1, R3, R5)
- **Data:** 2026-12-04
- **Obszar:** materiały graficzne / O mnie
- **Opis:** (1) Zaakceptowano sześć fotografii: w treści 48 (portret, blok 1, po prawej) i 29 (przy mikroskopie, blok 2, po lewej); minigaleria 58, 35, 66, 67 (kolejność zgodna z `content/o-mnie_pl.md`). Oryginały JPG pozostają poza repozytorium w `kasiadent-prototypy/o-mnie-zdjecia/` pod nazwami `Kasia_28.11.2026-<numer>.jpg`. (2) (R1) Kopie WebP: jakość 80 %; szerokości 48, 29, 58, 67 – 480, 720, 960, 1280 px; 35, 66 – 640, 960, 1280, 1600 px. Oryginały nie są zmieniane; sumy SHA-256 w raporcie wdrożenia. (3) (R3) Teksty alternatywne: 48 – „Lek. dent. Katarzyna Dostatnia – portret w gabinecie dr KASIA DENT”; 29 – „Praca pod mikroskopem stomatologicznym w gabinecie dr KASIA DENT”; 58 – „Zespół dr KASIA DENT na tle logo gabinetu”; 35 – „Leczenie pod mikroskopem w gabinecie dr KASIA DENT”; 66 – „Wnętrze gabinetu dr KASIA DENT”; 67 – „Poczekalnia gabinetu dr KASIA DENT”. (4) (R5) Zdjęcia w treści w kadrze 4 : 5, bez powiększania; 48 – położenie 50 % 30 % (bez przybliżenia); 29 – 55 % 30 %; miniatury galerii bez kadrowania. Modyfikatory kadru według numeru z nazwy pliku. (5) Fotografie 15114, 15121, 15123 i 15125 pozostają w katalogu bez zmian, nie są usuwane ani przenoszone; ich identyfikatory nie występują w aktywnych plikach strony (zob. D-241).
- **Uzasadnienie:** Zaakceptowany wygląd fotografii, kadrów i tekstów alternatywnych; WebP 80 % zgodnie z zaakceptowanymi kopiami.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „Finalizacja aktualizacji podstrony O mnie (PL)”; akceptacje R1–R8 i B1–B5)
- **Status:** Zatwierdzona; częściowo zastąpiona przez D-258 w zakresie zdjęcia 48 (kadr i kopie WebP)

### D-236 – O mnie PL: zgody na wizerunek – zasada akceptacji i warunek publikacji (R2)
- **Data:** 2026-12-04
- **Obszar:** prawo / dane osobowe / O mnie
- **Opis:** (1) Właściciel zaakceptował zasadę: zgody na wizerunek na zdjęciach strony O mnie dotyczą wszystkich osób widocznych na fotografiach. (2) Akceptacja nie zastępuje dokumentacji zgód na publikację wizerunku (RODO, tajemnica lekarska; zgoda opiekuna prawnego, gdy osoba jest małoletnia). **Dokumentacja zgód nie została formalnie potwierdzona – jest warunkiem publikacji strony PL** (zob. D-201 pkt 2). (3) Do czasu potwierdzenia fotografie pozostają poza repozytorium (D-197 pkt 4, D-201 pkt 2).
- **Uzasadnienie:** Zasada zaakceptowana przez właściciela; formalne potwierdzenie zgód wymaga osobnego działania przed publikacją.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „Finalizacja aktualizacji podstrony O mnie (PL)”; akceptacje R1–R8 i B1–B5)
- **Status:** Zatwierdzona

### D-237 – O mnie PL: minigaleria czterech zdjęć (R4)
- **Data:** 2026-12-04
- **Obszar:** wygląd / O mnie
- **Opis:** (1) Zaakceptowano układ minigalerii: telefon – 1 kolumna; tablet (od 640 px) – 2 kolumny; komputer (od 1024 px) – jeden rząd czterech miniatur o szerokościach proporcjonalnych do proporcji zdjęć (58 : 35 : 66 : 67) i wspólnej wysokości. Miniatury bez stałego współczynnika proporcji i bez kadrowania. (2) Zastępuje w zakresie układu D-198 pkt 1 („1/2/3 kolumny”, „miniatury 3 : 2”). Lightbox, ikona powiększenia, fokus i odnośnik bez JavaScriptu (D-198 pkt 2–4) bez zmian.
- **Uzasadnienie:** Zaakceptowany układ jednego rzędu odpowiadający proporcjom czterech zdjęć.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „Finalizacja aktualizacji podstrony O mnie (PL)”; akceptacje R1–R8 i B1–B5)
- **Status:** Zatwierdzona

### D-238 – O mnie PL: pierwsza sekcja – szerokość tekstu i proporcje (B1; B4 w zakresie sekcji 1)
- **Data:** 2026-12-04
- **Obszar:** wygląd / układ / O mnie
- **Opis:** (1) Zaakceptowano pierwszą sekcję (blok 1) w wariancie B: od 1024 px – tekst i zdjęcie portretu 48 (kadr 4 : 5, po prawej) w kolumnach 1,52 fr : 1 fr z odstępem 52 px. (2) (B1) Tekst bloku 1 nie jest ograniczony do 600 px: od 768 px wypełnia dostępną szerokość (przy 768 px – 728 px), od 1024 px – kolumnę obok zdjęcia. Blok 2 (dalsza treść) zachowuje ograniczenie 600 px. (3) (B4) Akceptacja końcowa sekcji 1 w tym układzie przy 1440, 768 i 390 px. Zastępuje D-196 pkt 3 („tekst do 600 px”) wyłącznie dla bloku 1.
- **Uzasadnienie:** Zaakceptowana proporcja tekstu i zdjęcia; pusta przestrzeń przy 768 px usunięta.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „Finalizacja aktualizacji podstrony O mnie (PL)”; akceptacje R1–R8 i B1–B5)
- **Status:** Zatwierdzona

### D-239 – O mnie PL: sześć kafelków usług i odnośniki lokalne (B2; B4 w zakresie kafelków)
- **Data:** 2026-12-04
- **Obszar:** wygląd / nawigacja / dostępność / O mnie
- **Opis:** (1) (B4) Zaakceptowano listę „Na co dzień zajmuję się” w formie sześciu kafelków, w kolejności treści: Stomatologią zachowawczą; Endodoncją mikroskopową (leczeniem kanałowym); Protetyką; Stomatologią estetyczną; Profilaktyką; Stomatologią dziecięcą. Telefon – 1 kolumna; od 600 px – 2 kolumny; kolejność czytania rząd po rzędzie; wysokość kafelków w rzędzie wspólna; minimalna wysokość 52 px; odstęp 10 px (telefon) i 12 px (od 600 px); cała powierzchnia klikalna; tło `--bg-alt`, obramowanie 1 px `--line`, tekst `--navy`; bez podkreślenia, bez punktatorów, bez cieni i gradientów; mały szewron jako strzałka (dekoracyjny). Najechanie – tło z 6 % granatu, granatowe obramowanie, przesunięcie strzałki 3 px (wyłączone przy `prefers-reduced-motion`). Fokus – obrys 3 px w kolorze `--accent`, odstęp 3 px. (2) (B2) Odnośniki są względne (`uslugi/<nazwa>.html`) i prowadzą do sześciu podstron usług w strukturze lokalnej; sprawdzono ich otwarcie. Adresy i tekst pozycji bez zmian. Zastępuje D-196 pkt 1 w zakresie formy listy (zwykła lista → kafelki).
- **Uzasadnienie:** Zaakceptowana czytelna forma nawigacji do usług, zgodna z dostępnością i spójna z podstronami.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „Finalizacja aktualizacji podstrony O mnie (PL)”; akceptacje R1–R8 i B1–B5)
- **Status:** Zatwierdzona

### D-240 – O mnie PL: odnośniki lokalne bez zmian; pasek CTA w zrzutach (R6, R7, B3)
- **Data:** 2026-12-04
- **Obszar:** proces / prototypy / O mnie
- **Opis:** (1) (R6) Odnośniki lokalne (nawigacja, okruszki, stopka, odnośniki w treści) pozostają bez zmian – względne ścieżki prototypu; zmiana adresów wymagałaby osobnej decyzji. (2) (R7, B3) Stały pasek „UMÓW WIZYTĘ” przy dolnej krawędzi okna pojawia się w zrzutach pełnej strony w połowie wysokości; traktuje się go jako artefakt przechwytywania ekranu, pomijany przy ocenie wyglądu. Nie wymaga zmian w kodzie strony.
- **Uzasadnienie:** Zaakceptowane zasady techniczne bez zmian zakresu; wyjaśnienie artefaktu zrzutu.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „Finalizacja aktualizacji podstrony O mnie (PL)”; akceptacje R1–R8 i B1–B5)
- **Status:** Zatwierdzona

### D-241 – O mnie PL: kontrolowana aktualizacja blokady, generator i jeden Pull Request wariantu B (R8, B5)
- **Data:** 2026-12-04
- **Obszar:** proces / blokady / architektura / O mnie
- **Opis:** (1) (R8) Blokada zaktualizowana po końcowej akceptacji (D-154): wpis `podstrony-test/o-mnie.html` w `narzedzia/uslugi.json` ma sumę SHA-256 `1c228f4f3a3b58481cf96ee5dfb192b16c36bb380859e6d0ee454a8c06cec325`; poprzednie wersje – O2 (`5b9949cd…`) i wersja wstępna wariantu B (`f37f3f2b…`) – są w polu „poprzednie” z kopiami archiwalnymi w `narzedzia/kopie-przed-o-mnie-b/`. Wszystkie 20 wpisów rejestru zgodne z plikami. Oficjalna podstrona `podstrony/o-mnie.html` jest bajt w bajt zgodna z wygenerowaną wersją testową; arkusz `o-mnie.css` (obie kopie) zastąpiony zaakceptowanym arkuszem wariantu B. Arkusz i `galeria.js` nie mają wpisów blokad (mechanizm obejmuje wygenerowany HTML). (2) (B5) Zdjęcia, wariant B i zmiany dokumentacji wdrażane jednym Pull Requestem; fotografie nie są dodawane do repozytorium. (3) `buduj-o-mnie.py` (poza repozytorium) odtwarza zaakceptowany wygląd: numer zdjęcia z nazwy pliku jako modyfikator kadru, tabela szerokości galerii, źródło miniatur, atrybuty `width`/`height` z wymiarów pliku źródłowego, klasa listy kafelków, cztery zdjęcia w galerii; zapis wyłącznie do `podstrony-test/`. Różnica wobec wariantu B: wyłącznie ścieżki zdjęć (folder `o-mnie-zdjecia/`); po wyrównaniu ścieżek wynik generatora jest zgodny z zaakceptowanym plikiem we wszystkich 268 wierszach, a zrzuty pełnej strony są bajt w bajt identyczne z wariantem B (1440 i 1024 px; 768, 390 i 360 px po dekodowaniu obrazów). (4) D-200 pkt 3 w zakresie sumy blokady zastąpiony przez pkt 1 niniejszego wpisu.
- **Uzasadnienie:** Kontrolowana aktualizacja zaakceptowanej wersji z zachowaniem historii i kopii archiwalnej; jedna odwracalna zmiana.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „Finalizacja aktualizacji podstrony O mnie (PL)”; akceptacje R1–R8 i B1–B5)
- **Status:** Zatwierdzona

### D-242 – O mnie PL: blokady arkusza stylów strony (K1)
- **Data:** 2026-12-04
- **Obszar:** proces / blokady / O mnie
- **Opis:** (K1) Obie oficjalne kopie arkusza `assets/css/o-mnie.css` – `podstrony-test/` i `podstrony/` – są objęte blokadami w `narzedzia/uslugi.json` (pozycje zablokowane, SHA-256 `c9a4355b727adb25fd9e8406ed204876053875293d1e31b21a29172f3f35885b`). Poprzednia wersja (`a753b845…`, zatwierdzony wariant B przed korektą komentarza) zapisana w polu „poprzednie” z kopią w `narzedzia/kopie-przed-k1-k6/`.
- **Uzasadnienie:** Arkusz jest częścią zatwierdzonego wyglądu; blokada wykrywa każdą zmianę. Zastosowano istniejący mechanizm blokad (D-154).
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „O mnie PL – końcowe uzupełnienie PR #32 przed merge”, decyzja K1)
- **Status:** Zatwierdzona

### D-243 – O mnie PL: blokady skryptu galerii (K2)
- **Data:** 2026-12-04
- **Obszar:** proces / blokady / O mnie
- **Opis:** (K2) Zależności `assets/js/galeria.js` sprawdzone: skrypt wyszukuje wyłącznie `.galeria[data-lightbox]`; odwołują się do niego tylko podstrony O mnie (testowa i oficjalna) oraz kopie archiwalne (O2, zaakceptowany wariant B). Wspólne skrypty (`podstrony.js` i pozostałe) go nie ładują. Skrypt jest dedykowany podstronie O mnie: obie oficjalne kopie objęto blokadami (SHA-256 `2460ca8a…`, bez zmian kodu). Kopie w `podstrony-test-o2-dane-testowe/` i `o-mnie-wariant-b/` nie są oficjalne i nie są blokowane.
- **Uzasadnienie:** Skrypt dedykowany – blokada oficjalnych kopii; brak wspólnych zależności, więc blokada nie została wstrzymana.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „O mnie PL – końcowe uzupełnienie PR #32 przed merge”, decyzja K2)
- **Status:** Zatwierdzona

### D-244 – O mnie PL: korekty techniczne – komentarz CSS i literówka w D-200 (K3)
- **Data:** 2026-12-04
- **Obszar:** techniczne / O mnie / dokumentacja
- **Opis:** (1) Komentarz nad minigalerią w `o-mnie.css` (obie oficjalne kopie) wskazywał trzy kolumny na komputerze; zastąpiono go opisem zgodnym z regułami CSS: 1 kolumna (telefon), 2 od 640 px (tablet), 4 od 1024 px (komputer), cztery zdjęcia w galerii. Usunięto zdanie o wyśrodkowaniu niepełnego rzędu – takiej reguły nie ma w CSS, a przy czterech zdjęciach nie ma zastosowania. Zmieniono wyłącznie komentarz: CSS bez komentarzy jest identyczny z zaakceptowanym wariantem B. (2) W linii statusu D-200 poprawiono literówkę `podstony-test` na `podstrony-test`; treść decyzji bez zmian. (3) Korekta wykonana przed obliczeniem sum SHA-256 (D-242).
- **Uzasadnienie:** Komentarz ma odpowiadać aktualnemu układowi; korekta nie zmienia wyglądu (zrzuty 1440, 768 i 390 px identyczne).
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „O mnie PL – końcowe uzupełnienie PR #32 przed merge”, decyzja K3)
- **Status:** Zatwierdzona

### D-245 – O mnie PL: stare fotografie i ich pochodne pozostają na miejscu (K4)
- **Data:** 2026-12-04
- **Obszar:** fotografie / proces / O mnie
- **Opis:** (K4) Stare fotografie (15114, 15121, 15123, 15125) i ich pochodne WebP pozostają w obecnych lokalizacjach; niczego nie usunięto ani nie przeniesiono. Do repozytorium nie dodano fotografii.
- **Uzasadnienie:** Zachowanie materiału do ewentualnego przywrócenia i porównania; porządkowanie wymaga osobnej decyzji właściciela. Fotografie pozostają poza repozytorium (D-197 pkt 4).
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „O mnie PL – końcowe uzupełnienie PR #32 przed merge”, decyzja K4)
- **Status:** Zatwierdzona

### D-246 – O mnie PL: przenośność generatora – naprawa odłożona do osobnego zadania (K5)
- **Data:** 2026-12-04
- **Obszar:** narzędzia lokalne / przenośność
- **Opis:** (K5) Naprawa stałej `STRONA = r"D:/…"` (`generuj.py`, `generuj-p1.py`) oraz problemu `normcase()` (małe litery w nazwach plików) nie jest częścią PR #32. Odnotowano w istniejącym rejestrze zadań technicznych: `audyt-przedpublikacyjny-pl.md`, pozycja WP11 (opis rozszerzony). Skrypty generatorów nie zostały zmienione.
- **Uzasadnienie:** Oddzielenie zmian narzędzi od zadania O mnie (CLAUDE.md pkt 7).
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „O mnie PL – końcowe uzupełnienie PR #32 przed merge”, decyzja K5)
- **Status:** Zatwierdzona

### D-247 – O mnie PL: testy przedpublikacyjne do audytu; nieprzetestowane zamykanie lightboxa (K6)
- **Data:** 2026-12-04
- **Obszar:** testy / dostępność / O mnie
- **Opis:** (K6) Nie oznaczono jako zaliczone i pozostawiono do audytu przedpublikacyjnego: testy w Chrome, Firefox, WebKit i Safari, urządzenia dotykowe, czytniki ekranu (VoiceOver, NVDA), walidator HTML i axe-core. Odnotowano w `audyt-przedpublikacyjny-pl.md` (TE1, TE3, TE4 i lista znanych ostrzeżeń). Lightbox: przetestowano otwieranie, strzałki, klawisz Escape i powrót fokusu; **nieprzetestowano** zamykania przyciskiem X i kliknięciem poza oknem.
- **Uzasadnienie:** Testy niewykonane w PR #32 nie mogą być traktowane jako zaliczone.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „O mnie PL – końcowe uzupełnienie PR #32 przed merge”, decyzja K6)
- **Status:** Zatwierdzona

### D-248 – O mnie PL: blokada oficjalnej strony O mnie (K7)
- **Data:** 2026-12-04
- **Obszar:** proces / blokady / O mnie
- **Opis:** (K7) Oficjalna strona `podstrony/o-mnie.html` objęta blokadą w `narzedzia/uslugi.json` (25. wpis aktywny; SHA-256 `1c228f4f3a3b58481cf96ee5dfb192b16c36bb380859e6d0ee454a8c06cec325`, obliczony z aktualnego pliku). Wpis bez „poprzednie” – plik nie był wcześniej blokowany. Kopia `uslugi.json` sprzed zmiany: `narzedzia/kopie-przed-k7-k8/`. Pozostałe 24 wpisy bez zmian.
- **Uzasadnienie:** Strona jest zatwierdzonym wyglądem; blokada obejmuje ją tak samo jak kopię testową (D-241). Rozstrzyga punkt otwarty z uzupełnienia PR #32 (K1 obejmował tylko CSS).
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „O mnie PL – ostateczne zamknięcie PR #32”, decyzja K7)
- **Status:** Zatwierdzona

### D-249 – O mnie PL: komentarz CSS – usunięcie nieaktualnego zdania zaakceptowane (K8)
- **Data:** 2026-12-04
- **Obszar:** techniczne / O mnie
- **Opis:** (K8) Zaakceptowano usunięcie zdania „niepełny ostatni rząd wyśrodkowany – przy dwóch zdjęciach dwie środkowe kolumny” z komentarza nad minigalerią w `o-mnie.css` (obie oficjalne kopie). Zmiana została wykonana w ramach D-244, przed akceptacją; w tym zadaniu komentarz pozostaje w obecnej postaci i nie zmieniano CSS. SHA-256 obu kopii CSS bez zmian: `c9a4355b727adb25fd9e8406ed204876053875293d1e31b21a29172f3f35885b`.
- **Uzasadnienie:** Reguła nie jest zaimplementowana w CSS, a przy czterech zdjęciach nie ma zastosowania.
- **Źródło:** rozmowa właściciela z 2026-12-04 (zadanie „O mnie PL – ostateczne zamknięcie PR #32”, decyzja K8)
- **Status:** Zatwierdzona

### D-250 – Polityka prywatności PL: akceptacja wyglądu i blokada
- **Data:** 2026-12-05
- **Obszar:** wygląd / polityka prywatności
- **Opis:** (R1) Zaakceptowano wygląd strony `/polityka-prywatnosci` z pakietu P1: układ jak „Pierwsza wizyta” (baner bez fotografii, okruszki, treść), pierwsza sekcja bez linii i podwójnego odstępu, blok adresowy w jednym akapicie, telefon i e-mail jako odnośniki; treść i metadane bez zmian (D-222, D-223). Zastosowano blokady (D-154) w `narzedzia/uslugi.json`: `podstrony-test/polityka-prywatnosci.html` (SHA-256 `e9872ad04829e7d6b3b3bb72b079eb734f157b71fe8bad5ae5a4a1dee8732227`) i `podstrony-test/assets/css/polityka.css` (`8327e87d9aee797cb1701e6b0890f260fc828d42e678d97be9411a885d62c822`); 27 wpisów aktywnych. Akceptacja wyglądu nie zamyka warunków publikacji polityki.
- **Uzasadnienie:** Akceptacja właściciela po przedstawieniu strony w raporcie P1.
- **Źródło:** rozmowa właściciela z 2026-12-05 (akceptacja wyników pakietu P1, decyzja R1)
- **Status:** Zatwierdzona

### D-251 – Formularz kontaktowy PL: naprawa niezgodności w pakiecie P3
- **Data:** 2026-12-05
- **Obszar:** funkcjonalność / formularz / proces
- **Opis:** (R2) Niezgodność prototypu Kontaktu z D-212 i D-213 (brak zatwierdzonego ostrzeżenia i skróconej klauzuli z odnośnikiem do polityki; pole potwierdzenia nadal obowiązkowe) zostanie naprawiona w pakiecie P3, zgodnie z D-212 i D-213. Wymagania D-212 i D-213 bez zmian.
- **Uzasadnienie:** Oddzielenie naprawy formularza od pakietów P1 i P2.
- **Źródło:** rozmowa właściciela z 2026-12-05 (akceptacja wyników pakietu P1, decyzja R2)
- **Status:** Zatwierdzona

### D-252 – O mnie PL: kompletna galeria; dopuszczenie zdjęć 29, 35 i 58 na hosting do rozstrzygnięcia przed wdrożeniem
- **Data:** 2026-12-05
- **Obszar:** fotografie / wdrożenie testowe
- **Opis:** (R3) Nie zaakceptowano docelowego pominięcia zdjęć 29, 35 i 58. Strona O mnie ma zachować kompletną galerię i zdjęcia zgodne z zatwierdzonym wyglądem (D-235, D-237). Dopuszczenie tych zdjęć do przesłania na hosting zostanie rozstrzygnięte przed wdrożeniem; ta decyzja nie jest zgodą na ich przesłanie. Warunek udokumentowanych zgód na wizerunek (D-201, D-236) bez zmian. Fotografie pozostają poza repozytorium.
- **Uzasadnienie:** Właściciel chce kompletnego, zatwierdzonego wyglądu strony.
- **Źródło:** rozmowa właściciela z 2026-12-05 (akceptacja wyników pakietu P1, decyzja R3)
- **Status:** Zatwierdzona

### D-253 – Środowisko testowe: tymczasowy przełącznik EN i szkic mapy
- **Data:** 2026-12-05
- **Obszar:** wygląd / środowisko testowe
- **Opis:** (R4) W środowisku testowym zaakceptowano tymczasowy przełącznik EN (komunikat o późniejszym etapie; na stronie 404 odnośnik kończy się błędem 404) oraz lokalny szkic zastępczy mapy bez połączenia z Google. Akceptacja nie obejmuje publikacji produkcyjnej; D-105, D-177 i D-220 bez zmian.
- **Uzasadnienie:** Wersja EN i integracja mapy nie są częścią wdrożenia testowego.
- **Źródło:** rozmowa właściciela z 2026-12-05 (akceptacja wyników pakietu P1, decyzja R4)
- **Status:** Zatwierdzona

### D-254 – Wersjonowanie generatorów: kierunek zaakceptowany, realizacja odłożona
- **Data:** 2026-12-05
- **Obszar:** narzędzia / repozytorium / proces
- **Opis:** (R5) Zaakceptowano kierunek: generatory, szablony oraz konfiguracja z blokadami (`uslugi.json`) w katalogu `narzedzia/` repozytorium (rejestr tras pozostaje w `content/docs/URL_MAP_PL_EN.md`); źródła stron wymagane przez generatory w drugim kroku; fotografie, kopie, wydania i wyniki testów poza repozytorium. Realizacja odłożona; wymaga osobnego planu z dokładnym wykazem plików i osobnej zgody.
- **Uzasadnienie:** Wersjonowanie nie może blokować wdrożenia testowego.
- **Źródło:** rozmowa właściciela z 2026-12-05 (akceptacja wyników pakietu P1, decyzja R5)
- **Status:** Zatwierdzona

### D-255 – Fotografie: potwierdzenie zgód i praw; dopuszczenie zdjęć 29, 35 i 58 do wdrożenia testowego
- **Data:** 2026-12-05
- **Obszar:** fotografie / prywatność / wdrożenie testowe
- **Opis:** (1) Właściciel zaakceptował wdrożenie testowe i potwierdził posiadanie zgód i praw do wykorzystania fotografii, w tym zdjęć 29, 35 i 58. (2) Rozstrzyga to otwartą kwestię D-252: komplet zatwierdzonych fotografii wraz z pochodnymi może zostać przesłany do zabezpieczonego środowiska `/test/`. (3) Potwierdzenie jest oświadczeniem właściciela w odniesieniu do warunków zgód i praw z D-201 pkt 2 i D-236 pkt 2; dokumentów zgód nie przekazano ani nie weryfikowano. Dokumenty zgód i dane pacjentów nie trafiają do repozytorium ani katalogu publicznego; fotografie pozostają poza repozytorium. Nie zmienia to zadań dotyczących fotografii RTG (D-161, D-167) ani weryfikacji prawnej (D-004).
- **Uzasadnienie:** Zlecenie pakietu P2 (wdrożenie kompletnej witryny na Hostido).
- **Źródło:** rozmowa właściciela z 2026-12-05 (zlecenie pakietu P2, pkt 2)
- **Status:** Zatwierdzona

### D-256 – Środowisko testowe: tymczasowo na domenie technicznej Hostido
- **Data:** 2026-12-05
- **Obszar:** hosting / wdrożenie testowe
- **Opis:** (1) Domena `kasiadent.pl` nie jest dodana na koncie hostingowym, a jej DNS wskazuje poza Hostido. Właściciel zdecydował o wdrożeniu witryny testowej na domenie technicznej: `https://host126812.xce.pl/test/`, z HTTP Basic Auth (jedno wspólne konto, hasło ustawia właściciel, plik haseł poza `public_html`), wymuszonym HTTPS i `noindex`. (2) Rozwiązanie jest tymczasowe i uzupełnia D-006 w zakresie adresu; docelowy adres z D-006 (`https://www.kasiadent.pl/test/`) pozostaje do uruchomienia po dodaniu domeny i konfiguracji DNS. (3) Bez zmian DNS, ustawień domeny i bez publikacji produkcyjnej.
- **Uzasadnienie:** Uruchomienie testów bez czekania na konfigurację domeny.
- **Źródło:** rozmowa właściciela z 2026-12-05 (pakiet P2, wybór „Domena techniczna teraz”)
- **Status:** Zatwierdzona

### D-257 – Strona główna PL: fotografia HERO 3 w rozdzielczości 4096 px
- **Data:** 2026-12-05
- **Obszar:** wygląd / materiały graficzne / strona główna
- **Opis:** (1) **Akceptacja końcowa właściciela:** fotografia hero `foto-start-hero3-4096.webp` – 4096 × 2304 px, WebP, 434 056 B (ok. 424 KB), SHA-256 `43da9976bce37363…`; twarz i uzębienie zweryfikowane i zaakceptowane przez właściciela. Przygotowana z `foto-start-hero3.png` (4096 × 2304) za pomocą Pillow 13.0.0: jakość 90, metoda 6, bez wyostrzania, retuszu, odszumiania i zmian kolorów. (2) Zastępuje `foto-start-hero2.png` wyłącznie w zakresie pliku fotografii (D-138: C1 i C4 specyfikacji D). Kadrowanie, wielkość i położenie twarzy, gradient, wysokość sekcji, teksty, typografia, przyciski, animacje i CSS bez zmian. (3) Jeden plik dla wszystkich szerokości – bez responsywnego wyboru rozdzielczości; mechanizm ładowania bez zmian (zmieniony wyłącznie `src`). (4) Zakres wdrożenia: strona główna PL (`kasiadent-prototypy/podstrony/index.html`, poza repozytorium). Prototyp D i prototyp EN bez zmian. (5) Fotografie pozostają poza repozytorium (D-140 pkt 3); poprzednia fotografia i niewybrane warianty nie są usuwane. (6) Instalacja Pillow 13.0.0 w osobnym środowisku `kasiadent-narzedzia/venv-pillow` za zgodą właściciela (wersja w `WERSJE.md`).
- **Uzasadnienie:** Poprzednia fotografia (2048 × 1152) była powiększana na ekranach 2560 i 3840 px; HERO 3 jest ostrzejsza i ma mniejszy plik.
- **Źródło:** rozmowa właściciela z 2026-12-05 (zadanie „korekta dwóch fotografii – HERO 3 i O mnie” i jego akceptacja)
- **Status:** Zatwierdzona

### D-258 – O mnie PL: kadrowanie B1 portretu (zdjęcie 48)
- **Data:** 2026-12-05
- **Obszar:** wygląd / materiały graficzne / O mnie
- **Opis:** (1) **Akceptacja końcowa właściciela:** wariant B1 portretu `Kasia_28.11.2026-48` – wycinek 4 : 5 z oryginału 4024 × 6048: pełna szerokość, w pionie od 940 do 5970 px (4024 × 5030), bez czerwonych szafek nad głową. (2) Zaakceptowane kopie WebP `Kasia_28.11.2026-48-b1-<szerokość>.webp` – 480, 720, 960 i 1280 px (Lanczos, jakość 90, metoda 6, profil ICC zachowany), bez AI, retuszu i zmian kolorów; użyte dokładnie pliki z zaakceptowanego prototypu. (3) Zmienia D-235 wyłącznie w zakresie zdjęcia 48 (kadr i kopie WebP; jakość 90 zamiast 80). Ramka, układ, teksty, tekst alternatywny, responsywne ładowanie, CSS i pozostałe fotografie bez zmian. (4) Technicznie: tabela kadrów w `narzedzia/buduj-o-mnie.py` (poza repozytorium); kontrolowana aktualizacja D-154 obu zablokowanych kopii `o-mnie.html` – nowa SHA-256 `1450071818c67288295df5ceeeb245584c2a1167106b33db0b361175de9a11d4`, poprzednie wersje z kopiami w `narzedzia/kopie-przed-hero3-b1/`. (5) Oryginał, poprzednie kopie WebP i niewybrane warianty B2 i B3 pozostają poza repozytorium i nie są usuwane.
- **Uzasadnienie:** Usunięcie czerwonych szafek nad głową przy zachowaniu przestrzeni nad głową i widoczności fotela.
- **Źródło:** rozmowa właściciela z 2026-12-05 (zadanie „korekta dwóch fotografii – HERO 3 i O mnie” i jego akceptacja)
- **Status:** Zatwierdzona

### D-259 – Trwałość zatwierdzonych materiałów: wycofanie historycznych skryptów, blokada strony głównej i kontrola blokad przed budową wydania
- **Data:** 2026-12-05
- **Obszar:** proces / technologia / narzędzia lokalne
- **Opis:** (1) **Wariant A:** wycofane jako NIEAKTUALNE: `generuj-p1.py`, `przenies-p2-5.py`, `przenies-k5.py`, `przenies-c3.py`, `przenies-bp2.py`, `przenies-o2.py` (lokalnie, `kasiadent-podstrony-raport/narzedzia/`). Każdy kończy działanie na pierwszej instrukcji komunikatem i niezerowym kodem wyjścia, przy każdej opcji (także `--wykonaj`, `--przywroc`, `--zakoncz`). Przyczyna: ich uruchomienie mogłoby cofnąć zatwierdzone zmiany, m.in. D-257 i D-258. Nazwy, dotychczasowy kod, kopie zapasowe i archiwa zachowane; w `generuj-p1.py` poprawiony nagłówek. (2) **Wariant B:** strona główna `kasiadent-prototypy/podstrony/index.html` objęta blokadą w `uslugi.json` (28. wpis aktywny; SHA-256 `0f172fc67197842404fd15d0f62190b065b8a80b4e556594f99ecee9cfbc3412`). (3) `buduj-witryne.py` przed budową wydania obowiązkowo sprawdza blokady plików z katalogu źródłowego `podstrony/` (obecnie: `index.html`, `o-mnie.html`, `assets/css/o-mnie.css`, `assets/js/galeria.js`) oraz istnienie blokady strony głównej; brak pliku, brak tej blokady lub niezgodna suma – odmowa (kod 3) ze wskazaniem pliku, bez zapisu. Blokad nie aktualizuje automatycznie; zmiana zatwierdzonego pliku wymaga kontrolowanej aktualizacji (D-154). (4) Zakres blokad nie jest rozszerzany na inne strony; pozostałe strony z `podstrony/`, fotografie i arkusze bez blokady w tym katalogu nie są objęte tą kontrolą. (5) Wygląd, treść, HTML, CSS, JavaScript, fotografie, prototyp D, pozostałe generatory i konfiguracja Hostido bez zmian.
- **Uzasadnienie:** Zabezpieczenie trwałości zatwierdzonych decyzji, w szczególności D-257 i D-258, przed przypadkowym uruchomieniem starych narzędzi i nadpisaniem źródeł wydania, bez przebudowy generatorów.
- **Źródło:** rozmowa właściciela z 2026-12-05 (analiza `generuj-p1.py` i akceptacja wariantów A i B)
- **Status:** Zatwierdzona

### D-260 – Formularz kontaktowy PL: brak obowiązkowego pola polityki prywatności, klauzula i rozmieszczenie tekstów
- **Data:** 2026-12-06
- **Obszar:** formularz / prywatność
- **Opis:** (1) Obowiązkowe pole „Zapoznałem się z polityką prywatności.” wraz z komunikatem „Potwierdź zapoznanie się z polityką prywatności.” zostaje usunięte z formularza (D-212 pkt 3, D-213 pkt 7, D-251). (2) Pozostaje zatwierdzona skrócona klauzula informacyjna z D-213 pkt 6; słowa „Polityce prywatności” są aktywnym odnośnikiem do `/polityka-prywatnosci`. (3) Podstawy przetwarzania przyjmuje się roboczo zgodnie z zatwierdzoną polityką prywatności (D-222, sekcja 3): art. 6 ust. 1 lit. b i f RODO, zależnie od charakteru zapytania. Akceptacja tego wariantu przez właściciela nie jest opinią prawną ani potwierdzeniem podstawy w rozumieniu D-212 pkt 4; potwierdzenie właściwej podstawy prawnej jest warunkiem uruchomienia formularza dla rzeczywistych pacjentów (nie blokuje prac wdrożeniowych ani testów na fikcyjnych danych). (4) Rozmieszczenie: ostrzeżenie z D-213 pkt 5 nad polem „Wiadomość”; klauzula z D-213 pkt 6 nad przyciskiem „Wyślij wiadomość”; dokładne brzmienie wg D-213; dotychczasowa stylistyka formularza bez zmian. (5) Realizuje D-251; D-212 i D-213 obowiązują. Polityka prywatności nie jest tą decyzją zmieniana; ewentualne korekty – osobno do akceptacji.
- **Uzasadnienie:** Usunięcie obowiązkowego pola, które D-212 dopuszcza przy innej właściwej podstawie, oraz wykonanie D-251, z zachowaniem warunku weryfikacji prawnej przed obsługą rzeczywistych pacjentów.
- **Źródło:** rozmowa właściciela z 2026-12-06 (raport P3.1; P3-R1-A, P3-R2-A)
- **Status:** Zatwierdzona

### D-261 – Poczta formularza: skrzynka kontakt@kasiadent.pl i przekierowanie na dotychczasowy Gmail (częściowo zastępuje D-214)
- **Data:** 2026-12-06
- **Obszar:** formularz / poczta / hosting
- **Opis:** (1) Docelowy adres odbiorcy wiadomości z formularza: kontakt@kasiadent.pl; poczta domenowa obsługiwana przez Hostido. Preferowane jest uruchomienie od razu docelowej skrzynki, bez tymczasowego adresu na domenie technicznej. (2) Zatwierdzony schemat: formularz wysyła wiadomości przez PHP, PHPMailer i uwierzytelniony, szyfrowany SMTP Hostido (D-214) na kontakt@kasiadent.pl; cała poczta przychodząca na ten adres jest automatycznie przekierowywana na dotychczasowy adres Gmail gabinetu (drkasiadent@gmail.com – adres kontaktowy z D-139 i D-214 pkt 5); właściciel czyta wiadomości wyłącznie w Gmailu (komputer i telefon) i odpowiada pacjentom z dotychczasowego adresu Gmail. (3) Nie konfiguruje się wysyłania z adresu domenowego przez Gmail ani pobierania poczty Hostido przez POP lub IMAP w Gmailu; na tym etapie nie planuje się zakupu Google Workspace. (4) Preferowane jest przekierowanie bez pozostawiania dodatkowej kopii na Hostido, jeżeli rozwiązanie jest technicznie niezawodne; do sprawdzenia: zachowanie Reply-To oraz doręczalność przekazywanych wiadomości. (5) Plan konfiguracji domeny i poczty (rekordy MX, SPF, DKIM i DMARC, przekierowanie) przygotowuje się niezależnie od publikacji witryny; zmiany DNS i konfiguracji Hostido wyłącznie po osobnej zgodzie właściciela. (6) **Częściowe zastąpienie D-214:** zastąpiony zostaje pkt 4 („Wiadomości z formularza nie są automatycznie przekazywane do Gmaila”) oraz, w zakresie przekierowania, zdanie z pkt 5, że drkasiadent@gmail.com nie jest odbiorcą wiadomości z formularza. Pozostałe postanowienia D-214 (pkt 1–3, 6, 7 oraz reszta pkt 5) pozostają w mocy; status D-214 bez zmian (D-204 pkt 4). (7) Korzystanie z bezpłatnego Gmaila wymaga weryfikacji prawnej i sprawdzenia warunków przetwarzania danych przed uruchomieniem formularza dla pacjentów; Gmail nie jest uznawany za zgodny z RODO automatycznie, a niepotwierdzenie warunków blokuje publikację formularza dla rzeczywistych pacjentów. Ewentualne korekty polityki prywatności (sekcje 4, 6 i 7) – osobno do akceptacji.
- **Uzasadnienie:** Odczyt poczty wyłącznie w dotychczasowym Gmailu, bez zmiany sposobu pracy właściciela i bez nowych płatnych usług (D-221), przy zachowaniu odbioru na domenie gabinetu.
- **Źródło:** rozmowa właściciela z 2026-12-06 (raport P3.1; P3-R3-B, P3-R4-B)
- **Status:** Zatwierdzona

### D-262 – Retencja korespondencji z formularza i miesięczny przegląd
- **Data:** 2026-12-06
- **Obszar:** prywatność / retencja
- **Opis:** (1) Okres przechowywania: 180 dni od zakończenia korespondencji, z uwzględnieniem uzasadnionych wyjątków (D-207 pkt 3–4). (2) Ręczny przegląd korespondencji raz w miesiącu. (3) Bez automatycznego usuwania wiadomości na podstawie daty ich otrzymania. (4) Zakres przeglądu: skrzynka odbiorcza, archiwum, wiadomości wysłane, kosz oraz ewentualne kopie na Hostido. (5) Sprawdzić zasady retencji kopii zapasowych dostawców. (6) Krótka procedura dla właściciela jest propozycją do osobnej akceptacji i nie wchodzi w skład tej decyzji.
- **Uzasadnienie:** Automatyczne kasowanie według daty otrzymania nie rozpozna końca korespondencji ani wyjątków prawnych.
- **Źródło:** rozmowa właściciela z 2026-12-06 (raport P3.1; P3-R5-A)
- **Status:** Zatwierdzona

### D-263 – Zabezpieczenia antyspamowe: parametry i wymagania techniczne (uzupełnia D-215)
- **Data:** 2026-12-06
- **Obszar:** formularz / bezpieczeństwo / prywatność
- **Opis:** (1) **Parametry (zastępują pierwotną propozycję raportu P3.1; uzupełniają D-215 pkt 4):** minimalny czas wypełnienia formularza 3 sekundy; najwyżej 3 wysyłki z jednego IP w ruchomym okresie 60 minut; najwyżej 5 wysyłek z jednego IP w ruchomym okresie 24 godzin; najwyżej 100 wysyłek globalnie w ruchomym okresie 24 godzin; retencja identyfikatorów IP i powiązanych danych limitów – najwyżej 24 godziny. (2) **Wymagania:** honeypot; minimalny czas kontrolowany przez serwer z użyciem podpisanego znacznika czasu; brak cookies na potrzeby mechanizmu antyspamowego; pseudonimizacja IP za pomocą HMAC z tajnym kluczem; klucz poza repozytorium i poza `public_html`; pseudonimizowane identyfikatory nie są traktowane jako dane anonimowe; atomowa kontrola i aktualizacja liczników oraz zabezpieczenie przed równoczesnymi żądaniami omijającymi limity; automatyczne usuwanie przeterminowanych danych również przy braku ruchu; dane limitów poza `public_html`; progi zmienialne w konfiguracji bez zmiany kodu; bez reCAPTCHA, bez Turnstile i bez dodatkowych usług zewnętrznych; walidacja po stronie serwera niezależna od JavaScriptu; ochrona przed wstrzykiwaniem nagłówków pocztowych; brak zaufania do dowolnych nagłówków X-Forwarded-For przekazanych przez klienta; ograniczenie wielkości żądania; bezpieczna obsługa błędów bez ujawniania szczegółów technicznych. (3) D-215 pkt 1–3 pozostają w mocy. (4) Przed implementacją backendu należy przedstawić do akceptacji dokładną semantykę liczników (nieudane próby, błędy SMTP, równoczesne żądania) oraz zachowanie limitów przy awarii mechanizmu; nie wchodzi ona w skład tej decyzji.
- **Uzasadnienie:** Ustalenie progów, których D-215 pkt 4 nie określał, oraz minimalizacja danych osobowych w mechanizmie ochrony przed nadużyciami.
- **Źródło:** rozmowa właściciela z 2026-12-06 (raport P3.1; P3-R6-A zmodyfikowany)
- **Status:** Zatwierdzona

### D-264 – Formularz: brak JavaScriptu i oznaczenie środowiska testowego
- **Data:** 2026-12-06
- **Obszar:** formularz / testy
- **Opis:** (1) **Brak JavaScriptu:** przy wyłączonym JavaScripcie formularz pozostaje nieaktywny, a użytkownik widzi czytelną informację o niedostępności formularza oraz alternatywny kontakt telefoniczny i e-mailowy. Nie implementuje się osobnego trybu wysyłki bez JavaScriptu. Dokładny tekst informacji wymaga osobnej akceptacji właściciela. (2) **Środowisko testowe `/test/`:** zachowane Basic Auth i `noindex` (D-056, D-087, D-256); przy formularzu testowym informacja, że jest to środowisko testowe; wiadomości testowe oznaczone prefiksem [TEST] w temacie; oznaczenie wynika z konfiguracji serwera, nie z parametru przekazanego przez przeglądarkę; testy wyłącznie na fikcyjnych danych; informacja testowa nie może znaleźć się w wydaniu produkcyjnym. Dokładny tekst informacji, temat i układ wiadomości e-mail wymagają osobnej akceptacji właściciela. (3) D-012 i D-182 pkt 5 pozostają w mocy.
- **Uzasadnienie:** Uczciwa informacja dla użytkowników bez JavaScriptu bez rozbudowy backendu oraz niedopuszczenie, by wiadomość testowa została uznana za zgłoszenie pacjenta.
- **Źródło:** rozmowa właściciela z 2026-12-06 (raport P3.1; P3-R7-A, P3-R10-A)
- **Status:** Zatwierdzona

### D-265 – Formularz: lokalne środowisko PHP i Composer, organizacja kodu i sekretów
- **Data:** 2026-12-06
- **Obszar:** formularz / technologia / bezpieczeństwo
- **Opis:** (1) **Środowisko:** lokalne środowisko PHP zgodne z wersją PHP obsługującą witrynę na Hostido; Composer lokalnie; zależności zarządzane przez `composer.json` i `composer.lock`; powtarzalna budowa wydania na podstawie zatwierdzonych wersji; zależności przygotowywane podczas budowania wydania, bez automatycznej aktualizacji bibliotek podczas wdrożenia; kontrola znanych podatności i licencji PHPMailer. (2) Przed instalacją PHP i Composera przedstawia się plan (wersje, źródła, wpływ na środowisko); instalacja wymaga osobnej zgody (CLAUDE.md pkt 5, D-140). (3) **Kod i sekrety:** kod PHP i konfiguracja zależności w repozytorium GitHub; przykładowe pliki konfiguracyjne wyłącznie z fikcyjnymi wartościami; rzeczywiste hasła SMTP, klucze HMAC, konfiguracja środowiskowa, logi i dane limitów poza repozytorium oraz poza `public_html`; oddzielna konfiguracja testowa i produkcyjna; hasła na serwerze wprowadza samodzielnie właściciel; sekrety nie trafiają do poleceń, raportów, zrzutów ekranu ani historii Git. Zaplanować reguły `.gitignore` (zmiany po uzgodnieniu) i kontrolę przypadkowego ujawnienia sekretów. (4) Uzupełnia D-214 pkt 1 i 7; D-254 (wersjonowanie generatorów) bez zmian.
- **Uzasadnienie:** Powtarzalna, testowalna budowa i przegląd kodu przy zachowaniu tajności danych uwierzytelniających w publicznym repozytorium.
- **Źródło:** rozmowa właściciela z 2026-12-06 (raport P3.1; P3-R8-C, P3-R9-A)
- **Status:** Zatwierdzona

### D-266 – Blokady podstrony Kontakt po implementacji formularza
- **Data:** 2026-12-06
- **Obszar:** narzędzia / blokady
- **Opis:** Po zatwierdzeniu i implementacji formularza: (1) zabezpieczyć aktywny plik `podstrony/kontakt.html`, dedykowany arkusz stylów formularza i dedykowany skrypt JavaScript formularza; (2) objąć te pliki kontrolą przed budowaniem wydania (D-259); (3) zachować dotychczasowe zasady archiwizacji i aktualizacji blokad (D-154), bez automatycznej aktualizacji blokad; (4) nie przywracać wycofanych generatorów ani skryptów przenoszących (D-259); (5) nie rozszerzać zakresu blokad na inne podstrony. Do czasu implementacji blokady aktywnych plików nie są zmieniane.
- **Uzasadnienie:** Plik `podstrony/kontakt.html`, z którego powstaje wydanie, jest identyczny z zablokowaną kopią w `podstrony-test/`, ale sam nie jest chroniony kontrolą z D-259.
- **Źródło:** rozmowa właściciela z 2026-12-06 (raport P3.1; P3-R11-A)
- **Status:** Zatwierdzona

### D-267 – Formularz kontaktowy: wymagania działania wysyłki w pakiecie P3
- **Data:** 2026-12-06
- **Obszar:** formularz / technologia / prywatność
- **Opis:** Poza wymaganiami zachowanymi z wcześniejszych decyzji (cztery obowiązkowe pola w dotychczasowej kolejności, walidacja telefonu i e-maila, brak załączników, bazy wiadomości, automatycznych odpowiedzi, zgody marketingowej, obietnicy czasu odpowiedzi i informacji o pilnych przypadkach – D-050, D-053, D-057, D-080, D-096, D-116–D-118, D-212, D-213): (1) Reply-To ustawione na zweryfikowany adres e-mail pacjenta (D-052); adres From zgodny z uwierzytelnionym nadawcą SMTP. (2) Komunikat sukcesu na tej samej stronie (D-039) wyłącznie po potwierdzonym przyjęciu wiadomości przez SMTP; przyjęcie przez SMTP nie jest utożsamiane z gwarancją doręczenia do Gmaila. (3) Komunikat błędu z alternatywnymi danymi kontaktowymi, zachowanie danych formularza przy błędzie, blokada przycisku podczas wysyłania i ochrona przed przypadkową wielokrotną wysyłką (D-054, D-082, D-098). (4) Limit wiadomości 2000 znaków (D-118) z czytelną informacją o jego osiągnięciu, bez niezauważalnej utraty wprowadzonego tekstu. (5) Logi techniczne bez treści wiadomości, imienia, numeru telefonu, adresu e-mail i jawnego adresu IP (D-058).
- **Uzasadnienie:** Doprecyzowanie zachowania wysyłki przed implementacją backendu, zgodnie z decyzjami D-214 i D-263.
- **Źródło:** rozmowa właściciela z 2026-12-06 (raport P3.1; wymagania P3.2)
- **Status:** Zatwierdzona
### D-268 – Formularz: zatwierdzone teksty – brak JavaScriptu i informacja testowa (P3-T1-A, P3-T2-A)
- **Data:** 2026-12-06
- **Obszar:** formularz / teksty / testy
- **Opis:** (1) **Komunikat przy wyłączonym JavaScripcie (P3-T1-A), dokładne brzmienie:** „Formularz jest obecnie niedostępny. Skontaktuj się z nami telefonicznie: 505 518 718 lub e-mailowo: drkasiadent@gmail.com.” Numer telefonu i adres e-mail są aktywnymi odnośnikami (`tel:` i `mailto:`). Brzmienia nie zmienia się i nie dodaje wyjaśnień technicznych. (2) **Informacja testowa (P3-T2-A), dokładne brzmienie:** „Formularz testowy. Prosimy nie wpisywać prawdziwych danych osobowych.” Zachowane dotychczasowe niebieskie tło i granatowa kreska po lewej stronie; wysokość wynika z długości tekstu i dotychczasowych odstępów. Informacja występuje wyłącznie w lokalnym prototypie i w środowisku testowym `/test/`; nie może występować w produkcji (D-264 pkt 2). (3) Pozostałe zatwierdzone teksty formularza bez zmian: ostrzeżenie dotyczące danych medycznych i klauzula informacyjna (D-213, D-260), etykiety pól, komunikaty walidacji, sukcesu, błędu wysyłki i limitu 2000 znaków. Checkbox polityki prywatności nie jest przywracany (D-260). (4) Wygląd lokalnego prototypu nie został jeszcze zatwierdzony; zatwierdzenie jest osobnym krokiem. (5) Realizuje wymóg „dokładny tekst wymaga osobnej akceptacji” z D-264 pkt 1–2; D-264 pozostaje bez zmian.
- **Uzasadnienie:** Zatwierdzenie dokładnych tekstów wymaganych przed wdrożeniem formularza, bez zmiany układu i kolorystyki.
- **Źródło:** rozmowa właściciela z 2026-12-06 (P3-T1-A, P3-T2-A)
- **Status:** Zatwierdzona

### D-269 – Wiadomość e-mail z formularza: temat, treść i nadawca (P3-T3-A, P3-T4-A)
- **Data:** 2026-12-06
- **Obszar:** formularz / poczta
- **Opis:** (1) **Temat (P3-T3-A):** środowisko testowe: `[TEST] Formularz kontaktowy – dr KASIA DENT`; środowisko produkcyjne: `Formularz kontaktowy – dr KASIA DENT`. Temat jest stały i nie zawiera imienia pacjenta ani innych danych osobowych. Oznaczenie TEST wynika z konfiguracji serwera, nie z parametru przeglądarki (D-264 pkt 2). (2) **Treść (P3-T4-A):** format plain text, bez HTML i załączników. Wzorzec: „Nowa wiadomość z formularza kontaktowego.” / „Imię: [imię]” / „E-mail: [adres e-mail]” / „Telefon: [numer telefonu]” / „Data: [DD.MM.RRRR, HH:MM]” / „Wiadomość:” / „[treść wiadomości]” / „Wiadomość wysłana z formularza na stronie kasiadent.pl.” – każdy blok oddzielony pustym wierszem. Data i godzina generowane przez serwer, strefa czasowa Europe/Warsaw. W środowisku testowym dodatkowe jednoznaczne oznaczenie TEST w treści; jego dokładne brzmienie zostanie przedstawione do akceptacji przed implementacją. (3) **From:** uwierzytelniony nadawca SMTP Hostido (zgodnie z D-267 pkt 1). **Reply-To:** adres e-mail podany przez użytkownika i poprawnie zwalidowany składniowo; walidacja składni nie oznacza potwierdzenia własności adresu. (4) Rzeczywista wysyłka nie jest implementowana na tym etapie. (5) Uzupełnia D-261, D-264 pkt 2 i D-267; D-058 (logi bez danych osobowych) bez zmian.
- **Uzasadnienie:** Ustalenie dokładnego brzmienia wiadomości, aby backend nie wymagał kolejnych decyzji tekstowych, oraz jednoznaczne odróżnienie wiadomości testowych od zgłoszeń pacjentów.
- **Źródło:** rozmowa właściciela z 2026-12-06 (P3-T3-A, P3-T4-A)
- **Status:** Zatwierdzona

### D-270 – Semantyka liczników antyspamowych (uzupełnia D-263)
- **Data:** 2026-12-06
- **Obszar:** formularz / bezpieczeństwo
- **Opis:** (1) Parametry D-263 pkt 1 bez zmian (3 s; 3 próby/60 min i 5 prób/24 h z jednego IP; 100 prób/24 h globalnie; retencja identyfikatorów IP i danych limitów do 24 godzin), przy czym limity dotyczą **prób przyjętych do wysyłki** w okresach ruchomych. (2) Błędy walidacji nie zużywają limitu wysyłek. (3) Poprawnie zwalidowana próba przyjęta do wysyłki zużywa limit. (4) Błąd SMTP po przyjęciu próby również zużywa limit. (5) Kontrola i rezerwacja limitu są atomowe i następują przed rozpoczęciem wysyłki SMTP. (6) Równoczesne żądania nie mogą przekroczyć zatwierdzonych limitów. (7) Nie utrzymuje się globalnej blokady pliku przez cały czas połączenia SMTP. (8) Awaria mechanizmu antyspamowego blokuje wysyłkę (fail closed); użytkownik otrzymuje zatwierdzony komunikat błędu wraz z alternatywnymi danymi kontaktowymi. (9) Zachowane wszystkie wymagania D-263 pkt 2. Identyfikatory pseudonimizowane nie są traktowane jako dane anonimowe. (10) **Przed implementacją backendu** należy przedstawić do akceptacji mechanizm automatycznego usuwania danych, zapewniający maksymalną retencję 24 godzin również przy braku ruchu (D-263 pkt 2); nie wchodzi on w skład tej decyzji.
- **Uzasadnienie:** Zamknięcie punktu D-263 pkt 4 (semantyka liczników i zachowanie przy awarii) przed implementacją.
- **Źródło:** rozmowa właściciela z 2026-12-06 (zatwierdzenie semantyki liczników antyspamowych)
- **Status:** Zatwierdzona

### D-271 – Dodatkowa ochrona endpointu formularza (zasada; progi do ustalenia)
- **Data:** 2026-12-06
- **Obszar:** formularz / bezpieczeństwo
- **Opis:** (1) Właściciel akceptuje **zasadę** dodatkowej ochrony endpointu przed nadużyciami, niezależnej od limitu poprawnych prób wysyłki (D-270). (2) Mechanizm powinien uwzględniać: żądania niepoprawne, błędy walidacji, nadmierną częstotliwość żądań, zbyt duże żądania i próby przeciążenia serwera. (3) **Architektura, konkretne progi i retencja danych tego mechanizmu nie są jeszcze zatwierdzone** – wymagają przedstawienia propozycji i osobnej akceptacji właściciela; progów nie ustala się samodzielnie. (4) Mechanizm nie jest implementowany na tym etapie. (5) Wymagania D-263 (minimalizacja danych, pseudonimizacja, retencja do 24 godzin) pozostają punktem odniesienia; ewentualna dłuższa retencja wymaga osobnej decyzji.
- **Uzasadnienie:** Limit prób poprawnych nie chroni przed niepoprawnymi lub masowymi żądaniami obciążającymi serwer.
- **Źródło:** rozmowa właściciela z 2026-12-06 (zatwierdzenie dodatkowej ochrony endpointu)
- **Status:** Zatwierdzona (zasada); progi i architektura – oczekują na akceptację

### D-272 – Zgoda na lokalną przenośną instalację PHP i Composer (realizuje D-265 pkt 2)
- **Data:** 2026-12-06
- **Obszar:** narzędzia / technologia
- **Opis:** (1) Właściciel zatwierdził plan lokalnej, przenośnej instalacji PHP i Composer na Windows na poniższych warunkach. (2) Wersja PHP obsługującego WWW na Hostido musi zostać zweryfikowana (nie tylko wersja PHP CLI); jeżeli nie da się jej potwierdzić odczytem, zgłasza się to przed instalacją PHP i nie tworzy plików na Hostido bez zgody. (3) PHP x64 NTS w wersji zgodnej z rzeczywistym środowiskiem Hostido; Composer w aktualnej wspieranej wersji zgodnej z PHP. (4) Wyłącznie oficjalne źródła (windows.php.net, php.net, getcomposer.org) i weryfikacja sum kontrolnych lub podpisów. (5) Katalog narzędziowy poza repozytorium (preferowane `C:\Kuguar\Strona\kasiadent-narzedzia\`); bez zmian systemowego PATH, globalnej konfiguracji Windows i usług systemowych; dodatkowe komponenty systemowe tylko za osobną zgodą. (6) Sprawdzenie rozszerzeń PHP (SMTP, szyfrowanie, dane) i działania narzędzi. (7) Przed instalacją PHPMailer: ustalenie aktualnej wspieranej wersji, zgodności z PHP, licencji, znanych podatności i zależności; wersji nie narzuca się z góry; instalacja PHPMailer należy do etapu implementacji backendu, na który nie ma jeszcze zgody. (8) Zgoda dotyczy bieżącego zadania P3 i nie obejmuje konfiguracji poczty, DNS ani wdrożenia na Hostido.
- **Uzasadnienie:** Umożliwienie lokalnego, powtarzalnego przygotowania i testów kodu PHP przy minimalnym wpływie na system (D-265).
- **Źródło:** rozmowa właściciela z 2026-12-06 (zatwierdzenie planu lokalnej instalacji PHP i Composer)
- **Status:** Zatwierdzona

### D-273 – Lokalna instalacja PHP 8.3 NTS x64 i Composer: odstępstwo od warunku D-272 (P3-R12-A)
- **Data:** 2026-12-06
- **Obszar:** narzędzia / technologia
- **Opis:** (1) Właściciel zatwierdził lokalną, przenośną instalację PHP 8.3 NTS x64 (najnowsza dostępna poprawka) i aktualnej wspieranej wersji Composer, z oficjalnych źródeł (windows.php.net / downloads.php.net, getcomposer.org), z weryfikacją sum kontrolnych, w katalogu `C:\Kuguar\Strona\kasiadent-narzedzia\`, bez zmian systemowego PATH i globalnej konfiguracji Windows oraz bez dodatkowych komponentów systemowych bez osobnej zgody. (2) **Odstępstwo od D-272:** zgoda na instalację PHP 8.3 przed potwierdzeniem wersji PHP obsługującego WWW na Hostido – wyjątek od warunku D-272 pkt 2 (weryfikacja przed instalacją) i dopuszczenie wersji 8.3 w rozumieniu D-272 pkt 3. (3) **Bez znoszenia obowiązku:** wersję PHP WWW na Hostido należy zweryfikować przed wdrożeniem; instalacja lokalna nie jest potwierdzeniem zgodności środowisk. Pozostałe postanowienia D-272 (pkt 1, 4–8) obowiązują. (4) Zakres: sprawdzenie działania PHP, Composer i rozszerzeń (w szczególności OpenSSL, mbstring, PDO, SQLite) oraz ustalenie rekomendowanej wersji PHPMailer, jej licencji, kompatybilności i znanych podatności. PHPMailer nie jest instalowany; instalacja należy do etapu implementacji backendu, na który nie ma zgody.
- **Uzasadnienie:** Umożliwienie lokalnych testów kodu PHP przed uzyskaniem dostępu do informacji o PHP WWW na Hostido, bez wpływu na hosting i bez uznania środowisk za zgodne.
- **Źródło:** rozmowa właściciela z 2026-12-06 (P3-R12-A)
- **Status:** Zatwierdzona

### D-274 – Dodatkowa ochrona endpointu: kierunek i korekty (P3-R13-A; uzupełnia D-271)
- **Data:** 2026-12-06
- **Obszar:** formularz / bezpieczeństwo
- **Opis:** (1) **Zatwierdzony kierunek:** SQLite poza `public_html`; krótkie, atomowe transakcje; niezależne limity żądań per IP; ograniczenie wielkości żądania; dodatkowa kontrola Origin. (2) **Korekty:** (A) retencja nie dłuższa niż 24 godziny – częstotliwość cron (rozważany co 5 minut) dobrana tak, aby dane nie pozostawały dłużej; uwzględnienie WAL, kopii zapasowych i logów; mechanizm wykrywania awarii czyszczenia; rotacja HMAC nie zastępuje usuwania danych i nie może resetować limitów w ruchomych okresach; (B) globalny limit dodatkowych żądań nie może blokować całego formularza na resztę doby i musi być odporny na celowe wyczerpanie; (C) Origin jest dodatkową kontrolą, nie jedynym zabezpieczeniem, i uwzględnia klientów niewysyłających tego nagłówka; (D) sprawdzenie dostępności sterownika SQLite, wymagań dla Hostido oraz obsługi równoczesnych żądań, blokad, awarii i czyszczenia. (3) Zatwierdzone limity wysyłek D-263/D-270 (minimum 3 s; 3 próby/60 min i 5 prób/24 h z jednego IP; 100 prób globalnie/24 h) i semantyka D-270 pozostają bez zmian. (4) **Konkretne progi, architektura i retencja poszczególnych zabezpieczeń nie są zatwierdzone** – propozycja do osobnej akceptacji (tabela w `docs/IMPLEMENTATION_GUIDE.md`); mechanizm nie jest implementowany.
- **Uzasadnienie:** Doprecyzowanie kierunku D-271 przed przedstawieniem ostatecznej tabeli progów.
- **Źródło:** rozmowa właściciela z 2026-12-06 (P3-R13-A)
- **Status:** Zatwierdzona (kierunek); progi i architektura – oczekują na akceptację

### D-275 – Wygląd prototypu formularza Kontakt oczekuje na akceptację (P3-R14-B)
- **Data:** 2026-12-06
- **Obszar:** formularz / wygląd
- **Opis:** (1) Wygląd lokalnego prototypu P3.3 nie jest zatwierdzony; oczekuje na ocenę i akceptację właściciela. (2) Do czasu akceptacji nie zmienia się wyglądu ani zatwierdzonych tekstów prototypu (D-268). (3) Prototyp pozostaje lokalny i poza repozytorium; aktywna strona Kontakt, jej zasoby i blokady bez zmian. (4) Akceptacja wyglądu jest warunkiem przejścia do wdrożenia formularza w aktywnych plikach (D-266).
- **Uzasadnienie:** Rozdzielenie akceptacji wyglądu od akceptacji tekstów i decyzji technicznych.
- **Źródło:** rozmowa właściciela z 2026-12-06 (P3-R14-B)
- **Status:** Zatwierdzona

### D-276 – Osobny pakiet CA z certyfikatem Nortona dla lokalnego PHP i Composer (P3-R15-A)
- **Data:** 2026-12-06
- **Obszar:** narzędzia / bezpieczeństwo
- **Opis:** (1) Program antywirusowy na komputerze właściciela (Norton 360) skanuje ruch TLS i podpisuje certyfikaty własnym urzędem „Norton Web/Mail Shield Root”; bez jego zaufania lokalny PHP i Composer nie mogą połączyć się z Packagist (błąd weryfikacji certyfikatu). (2) Właściciel zatwierdził **osobny pakiet CA** zawierający oryginalny `cacert.pem` (curl.se) oraz ten certyfikat, utworzony jako odrębny plik `cacert-norton.pem`; oryginalny `cacert.pem` pozostaje bez zmian. (3) Pakiet konfiguruje się **wyłącznie dla lokalnego PHP i Composer** (lokalny `php.ini` w katalogu narzędzi). Bez zmian ustawień Nortona, Windows i systemowego magazynu certyfikatów; weryfikacja TLS pozostaje włączona. (4) Przed utworzeniem pakietu zweryfikowano pochodzenie certyfikatu (zainstalowany przez produkt Norton w magazynie `LocalMachine\Root`; zgodny z wystawcą łańcucha prezentowanego przez serwer Packagist; liść podpisany jego kluczem). (5) **Skutek i ograniczenie:** ruch lokalnego PHP i Composer jest widoczny dla programu Norton. Pakietu nie używa się do ruchu zawierającego sekrety (hasła SMTP, klucze) ani do komunikacji z Hostido bez osobnej decyzji; certyfikat nie trafia do repozytorium, na serwer ani do środowiska produkcyjnego. (6) Nie jest to zgoda na instalację PHPMailer ani implementację backendu.
- **Uzasadnienie:** Umożliwienie pobierania zależności przez Composer przy zachowaniu weryfikacji TLS i bez zmian ustawień systemu.
- **Źródło:** rozmowa właściciela z 2026-12-06 (P3-R15-A)
- **Status:** Zatwierdzona

### D-277 – Oznaczenie TEST w treści wiadomości e-mail (uzupełnia D-269)
- **Data:** 2026-12-06
- **Obszar:** formularz / poczta / testy
- **Opis:** (1) Dokładne brzmienie oznaczenia w treści wiadomości testowej: „[TEST] Wiadomość z formularza testowego. To nie jest zgłoszenie pacjenta.” (2) Oznaczenie jest pierwszym wierszem treści, po nim pusty wiersz i dalej wzorzec z D-269 pkt 2. (3) W środowisku produkcyjnym wiersz nie występuje. (4) Oznaczenie wynika z konfiguracji serwera, nie z parametru przeglądarki (D-264 pkt 2, D-269 pkt 1). (5) Uzupełnia D-269 pkt 2 (ostatnie zdanie: „dokładne brzmienie zostanie przedstawione do akceptacji”); D-269 pozostaje bez zmian.
- **Uzasadnienie:** Jednoznaczne odróżnienie wiadomości testowych od zgłoszeń pacjentów również po przekierowaniu do Gmaila.
- **Źródło:** rozmowa właściciela z 2026-12-06 (P3-R15-A, oznaczenie TEST zgodnie z propozycją)
- **Status:** Zatwierdzona

### D-278 – Retencja danych limitów: pełne ruchome okno i tolerancja czyszczenia (częściowo zastępuje D-263 w zakresie maksymalnej retencji)
- **Data:** 2026-12-06
- **Obszar:** formularz / bezpieczeństwo / prywatność
- **Opis:** (1) Zatwierdzony wariant 1: **pełne ruchome okna limitów** – dla limitów 24-godzinnych dokładnie 24 godziny, dla 60-minutowych dokładnie 60 minut; zliczane są wyłącznie zdarzenia z czasem późniejszym niż „teraz minus okno”. (2) Wpisy usuwa się **dopiero po wygaśnięciu najdłuższego okna** (czas zdarzenia nie późniejszy niż „teraz minus 24 godziny”); wcześniejsze usuwanie, skracające okno, jest niedozwolone. (3) Czyszczenie: cron **co minutę** oraz dodatkowo **przy każdym żądaniu**. (4) **Projektowa retencja operacyjna: do 24 godzin + 90 sekund** (uwzględnia niewielkie opóźnienie crona); w tym zakresie zastępuje D-263 pkt 1 („retencja identyfikatorów IP i powiązanych danych limitów – najwyżej 24 godziny”). (5) Mierzalność: przy każdym czyszczeniu zapisywany jest największy wiek wpisu przed usunięciem i czas ostatniego czyszczenia (liczby, bez danych osobowych); miesięczny przegląd (D-262) sprawdza, czy wiek nie przekracza 24 h + 90 s. (6) **Awaria czyszczenia: fail closed** (formularz nie przyjmuje żądań; zatwierdzony komunikat błędu z alternatywnymi danymi kontaktowymi). **Nie deklaruje się**, że rozwiązanie gwarantuje usunięcie danych przy długotrwałej awarii crona; przy braku ruchu i awarii crona dane mogą pozostać do przywrócenia czyszczenia. Rozwiązanie nie obejmuje kopii zapasowych dostawcy ani warstwy nośnika. (7) **Warunki wdrożenia (niespełnione):** weryfikacja prawna retencji; potwierdzenie, że Hostido obsługuje uruchamianie crona co minutę. (8) D-263 nie jest edytowana; jej pozostałe postanowienia (parametry limitów, wymagania pkt 2 – w tym automatyczne usuwanie również przy braku ruchu) oraz D-270 obowiązują bez zmian.
- **Uzasadnienie:** Pełne okno limitów i bezwzględna retencja 24 h nie dają się pogodzić co do sekundy w mechanizmie cyklicznym; wybrano pełne okno z mierzalną, ograniczoną tolerancją czyszczenia.
- **Źródło:** rozmowa właściciela z 2026-12-06 (wybór wariantu 1)
- **Status:** Zatwierdzona (częściowo zastępuje D-263 – maksymalna retencja)

### D-279 – Dodatkowa ochrona endpointu: kierunek techniczny (uzupełnia D-271 i D-274)
- **Data:** 2026-12-06
- **Obszar:** formularz / bezpieczeństwo
- **Opis:** (1) Endpoint przyjmuje wyłącznie `application/x-www-form-urlencoded`; `multipart/form-data` nie jest obsługiwane (formularz nie ma załączników – D-267). (2) **Bez dodatkowego limitu IPv6 /48** bez osobnej akceptacji właściciela. (3) Zatwierdzone limity wysyłek D-263/D-270 i semantyka D-270 bez zmian. (4) Tabela zabezpieczeń w `docs/IMPLEMENTATION_GUIDE.md` pozostaje propozycją co do progów i szczegółów, z wyjątkiem pozycji oznaczonych w niej jako zatwierdzone; niezatwierdzone progi są w implementacji wyłącznie konfigurowalnymi propozycjami, nie ustawieniami produkcyjnymi. (5) Otwarte warunki hostingowe i prawne (niespełnione): wersja PHP WWW na Hostido, `pdo_sqlite` w PHP WWW, lokalny (nie sieciowy) system plików katalogu domowego, katalog poza `public_html`, cron co minutę, uprawnienia plików, logi dostępu Hostido, kopie zapasowe; weryfikacja prawna retencji; pozostałe warunki RODO z raportu P3.2.
- **Uzasadnienie:** Zamknięcie pytań technicznych z raportu przed implementacją backendu.
- **Źródło:** rozmowa właściciela z 2026-12-06 (zamknięcie decyzji P3, rozpoczęcie P3.4)
- **Status:** Zatwierdzona

### D-280 – Zbiorcze zatwierdzenie 17 parametrów zabezpieczeń endpointu formularza (uzupełnia D-263, D-271, D-274, D-278, D-279)
- **Data:** 2026-12-06
- **Obszar:** formularz / bezpieczeństwo
- **Opis:** (1) **Zatwierdzone ustawienia projektowe (17 parametrów):** `max_rozmiar_zadania_b` = **32768** (zamiast proponowanych 16384; 2000 znaków wiadomości zakodowanych procentowo może zająć ok. 24 KB); `zadania_ip_10min` = 20; `zadania_ip_24h` = 60; `niepoprawne_ip_60min` = 10; `presja_zadan_na_min` = 120; `tryb_obnizony_s` = 300; `tryb_obnizony_zadania_ip_10min` = 3; `tryb_obnizony_przerwa_s` = 300; `bez_origin_wspolczynnik` = 0,5; `znacznik_max_wiek_s` = 7200; `ipv6_prefiks` = 64; `imie_max_znakow` = 100; `email_max_znakow` = 254; `telefon_max_znakow` = 40; `logi_retencja_dni` = 30; `cron_max_cisza_s` = 180; `cron_start_tolerancja_s` = 300. (2) **Retencja logów technicznych 30 dni** jest ustawieniem projektowym; weryfikacja prawna pozostaje warunkiem uruchomienia produkcyjnego. (3) **`cron_max_cisza_s` = 180 i `cron_start_tolerancja_s` = 300 zatwierdzone warunkowo:** wymagają potwierdzenia możliwości uruchamiania crona co minutę na Hostido; bez potwierdzenia wartości (i wariant D-278) wymagają korekty w osobnej decyzji. (4) **Limity wysyłek D-263/D-270 bez zmian**, w tym 100 wysyłek globalnie na 24 godziny. Zatwierdzenie nie rozwiązuje ryzyka wyczerpania limitu globalnego przez rozproszonych nadawców – ryzyko pozostaje otwarte. (5) Zakres: decyzja rozstrzyga wyłącznie wartości wymienionych 17 parametrów (progi „propozycja” z D-271, D-274 i D-279 pkt 4). Pozostałe szczegóły architektury z tabeli w `docs/IMPLEMENTATION_GUIDE.md` (m.in. tryb SQLite, rotacja kluczy, kopie zapasowe, format dziennika) pozostają propozycjami. (6) **To są ustawienia projektowe, nie zgoda na uruchomienie produkcyjne.** Wszystkie blokady pozostają w mocy: RODO, Gmail, dane medyczne, umowy powierzenia, transfery danych, weryfikacja prawna retencji, konfiguracja SMTP, poczty i DNS, wdrożenie na Hostido (wersja PHP WWW, `pdo_sqlite`, lokalny system plików, katalog poza `public_html`, cron co minutę, uprawnienia, logi dostępu, kopie zapasowe), akceptacja wyglądu prototypu oraz podłączenie modułu JS. Historyczne wpisy (w tym D-263, D-271, D-274, D-278, D-279) nie zostały zmienione.
- **Uzasadnienie:** Zamknięcie progów po przeglądzie PR #38 i PR #39; produkcyjna konfiguracja backendu wymaga jawnych, zatwierdzonych wartości.
- **Źródło:** rozmowa właściciela z 2026-12-06 (zatwierdzenie parametrów i finalizacja dokumentacji P3)
- **Status:** Zatwierdzona (17 parametrów; `cron_max_cisza_s` i `cron_start_tolerancja_s` warunkowo – cron co minutę na Hostido)

### D-281 – Strona główna PL: meta description (kontrolowana aktualizacja D-154)
- **Data:** 2026-12-06
- **Obszar:** SEO / strona główna
- **Opis:** (1) Do zablokowanej strony głównej `kasiadent-prototypy/podstrony/index.html` dodano element `<meta name="description">` z zatwierdzonym tekstem `metaDescription` z `content/strona-glowna_pl.md` (bez zmiany tekstu), bezpośrednio po `<title>`. (2) Kontrolowana aktualizacja (D-154, D-259): wersja poprzednia (SHA-256 `0f172fc67197842404fd15d0f62190b065b8a80b4e556594f99ecee9cfbc3412`) zarchiwizowana w `kasiadent-podstrony-raport/narzedzia/zaakceptowane-wersje/strona-glowna-pl-d257.html` i wpisana na listę „poprzednie”; nowa suma w `narzedzia/uslugi.json`: `d7e33e6e8ee8b473b19d5c0624c5c43cb37e8eb76c5c2d005085e0b14bacb70a`. (3) Treść widoczna, wygląd, HTML poza tym jednym elementem, CSS i JavaScript bez zmian; kontrola blokad `buduj-witryne.py` zgodna.
- **Uzasadnienie:** Audyt SEO (PR #41, błąd B1) – brak meta description na stronie głównej przy istniejącym zatwierdzonym tekście.
- **Źródło:** rozmowa właściciela z 2026-12-06 (zatwierdzenie dalszych prac po audycie SEO)
- **Status:** Zatwierdzona

### D-282 – Przełącznik EN ukryty w wersji produkcyjnej (uzupełnia D-253)
- **Data:** 2026-12-06
- **Obszar:** nawigacja / wersje językowe / SEO
- **Opis:** (1) W wersji produkcyjnej przełącznik języka (PL / EN) w nagłówku i w menu mobilnym jest ukryty do czasu uruchomienia wersji angielskiej (D-169). (2) Ukrycie realizuje generator wariantu produkcyjnego (D-286) wyłącznie w katalogu wynikowym; zatwierdzone prototypy i środowisko testowe `/test/` bez zmian (tymczasowy przełącznik z D-253 pozostaje w teście). (3) Ponowne włączenie przełącznika następuje razem z publikacją wersji EN.
- **Uzasadnienie:** Brak odnośników do nieistniejących stron w produkcji (docs/SEO.md pkt 5.1; audyt SEO, błąd B2).
- **Źródło:** rozmowa właściciela z 2026-12-06
- **Status:** Zatwierdzona

### D-283 – Dane strukturalne Schema.org `Dentist`
- **Data:** 2026-12-06
- **Obszar:** SEO / dane strukturalne
- **Opis:** (1) Węzeł JSON-LD `Dentist` (`@id` `https://www.kasiadent.pl/#gabinet`) na stronie głównej (w `@graph` razem z `WebSite`, którego `publisher` wskazuje gabinet) i na stronie Kontakt. (2) Właściwości wyłącznie z zatwierdzonych danych `content/kontakt_pl.md`: `name` („dr KASIA DENT”), `url`, `address` (ulica, kod, miejscowość, kraj PL), `telephone` (+48505518718), `email`, `openingHoursSpecification` (poniedziałek 09:00–18:00, czwartek 13:00–19:00), `hasMap` (zatwierdzony odnośnik Google Maps), `paymentAccepted` (gotówka, karta, BLIK) oraz `logo` (zatwierdzony plik logo). (3) Bez ocen i opinii (`aggregateRating`, `review`), cen (`priceRange`, `offers`), współrzędnych, zdjęć (`image` – po akceptacji obrazu, D-285), `sameAs`, `areaServed`, `medicalSpecialty` i `availableService` (docs/SEO.md pkt 9.3). (4) Dane są odczytywane przez generator z pliku treści – zmiana danych kontaktowych w zatwierdzonym pliku zmienia JSON-LD bez ręcznej edycji. (5) `Person`, `WebPage` i `Service` pozostają propozycjami.
- **Uzasadnienie:** Najsilniejszy sygnał lokalny dla wyszukiwarek i asystentów AI przy już zatwierdzonych danych NAP.
- **Źródło:** rozmowa właściciela z 2026-12-06
- **Status:** Zatwierdzona

### D-284 – `robots.txt`: wariant B – pięć grup (docs/SEO.md pkt 5.2)
- **Data:** 2026-12-06
- **Obszar:** SEO / AEO / GEO / roboty
- **Opis:** (1) Produkcyjny `robots.txt` w wariancie z pięcioma grupami: `*` – `Allow: /` (m.in. Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, PerplexityBot, Meta-WebIndexer); `Google-Extended` – `Allow: /`; `GPTBot`, `ClaudeBot`, `meta-externalagent` – `Disallow: /`; linia `Sitemap: https://www.kasiadent.pl/sitemap.xml`. (2) Zasady dostawców zweryfikowano 2026-12-06 na oficjalnych stronach OpenAI, Anthropic, Perplexity, Meta i Google: blokada GPTBot nie wpływa na wyszukiwanie ChatGPT (OAI-SearchBot); Google-Extended jest tokenem kontrolnym bez własnego robota i nie wpływa na obecność ani pozycję w Wyszukiwarce Google; ClaudeBot – trening, Claude-SearchBot – wyszukiwanie; PerplexityBot – wyszukiwanie, nie trening; Meta-ExternalAgent – trening lub indeksowanie produktów, wyszukiwanie Meta AI obsługuje Meta-WebIndexer. (3) Roboty uruchamiane na żądanie użytkownika (ChatGPT-User, Claude-User, Perplexity-User, Meta-ExternalFetcher) mogą nie stosować `robots.txt`. (4) AIPREF (`__usage_ai-training`) nie jest dodawany (odroczenie wg SEO.md pkt 11.5; Google zapowiada obsługę na początek 2027 – do ponownej weryfikacji). (5) `robots.txt` nie gwarantuje niewykorzystania treści do treningu.
- **Uzasadnienie:** Zachowanie widoczności w wyszukiwarkach i odpowiedziach AI przy ograniczeniu treningu tam, gdzie dostawcy rozdzielają te funkcje.
- **Źródło:** rozmowa właściciela z 2026-12-06 (wariant B po weryfikacji aktualnych zasad crawlerów)
- **Status:** Zatwierdzona

### D-285 – Obraz Open Graph: przygotowanie jednego wspólnego obrazu do akceptacji
- **Data:** 2026-12-06
- **Obszar:** SEO / udostępnianie / materiały graficzne
- **Opis:** (1) Zlecono przygotowanie jednego wspólnego obrazu Open Graph dla wszystkich stron. (2) Kandydat: `kasiadent-witryna/og-kandydat-20261206/og-kasiadent.jpg` (1200 × 630 px, JPEG, 90 563 B, SHA-256 `be3d0f525cd662eb8d2c6154a56b4f1d3e63988ad2bdc6450325708408a34eb9`) – kompozycja z zatwierdzonej fotografii HERO 3 (D-257) i białego logo, z gradientem jak w sekcji hero; bez dodatkowych tekstów. (3) Obraz **nie jest zatwierdzony** – do czasu akceptacji strony nie mają `og:image`. Po akceptacji generator dołącza go opcją `--obraz-og` (`og:image`, wymiary, tekst alternatywny).
- **Uzasadnienie:** Brak obrazu w podglądach linków (audyt SEO pkt 4).
- **Źródło:** rozmowa właściciela z 2026-12-06
- **Status:** Zatwierdzona (zlecenie przygotowania); obraz oczekuje na akceptację właściciela

### D-286 – Generator wariantu produkcyjnego witryny PL z warstwą SEO
- **Data:** 2026-12-06
- **Obszar:** narzędzia / publikacja / SEO
- **Opis:** (1) Nowy skrypt `kasiadent-podstrony-raport/narzedzia/buduj-witryne-produkcja.py` (lokalny, biblioteka standardowa) buduje kandydata wydania produkcyjnego w nowym katalogu `kasiadent-witryna/produkcja-RRRRMMDD-GGMMSS/public_html/` (z `manifest.sha256` i `raport.json`), korzystając z `buduj-witryne.py` (ta sama kontrola blokad D-259, te same źródła) z prefiksem `/`. (2) Bez elementów testowych: `noindex` usunięty (poza stroną 404 i polityką prywatności – zatwierdzone `noindex, follow`), przełącznik EN ukryty (D-282), szkic zastępczy mapy Google usunięty (osadzenie mapy – D-105/D-177, po weryfikacji prawnej), `.htaccess` bez hasła i `X-Robots-Tag`, z przekierowaniem 301 na `https://www.kasiadent.pl` jednym skokiem; bezpośrednie wejście na `/404` i `/404.html` zwraca status 404 (bez miękkiego 404, D-228); reguły sprawdzone na lokalnym Apache 2.4. (3) Warstwa SEO: canonical absolutny bez `.html`, Open Graph z zatwierdzonymi tekstami, JSON-LD `WebSite`, `Dentist` (D-283) i `BreadcrumbList` zgodny z widocznymi okruszkami (D-205), `sitemap.xml` (17 adresów, bez `lastmod`), `robots.txt` (D-284). (4) Samokontrola przed zapisem: brak śladów środowiska testowego, zgodność title i description z zatwierdzonymi metadanymi, linki wewnętrzne, jeden canonical. (5) Opcje po akceptacji: `--obraz-og` (D-285), `--modul-formularza` (moduł wysyłki P3.5 – wymaga wdrożonego backendu). (6) Wynik jest kandydatem; publikacja na Hostido wymaga osobnej zgody.
- **Uzasadnienie:** Wymagane przed publikacją produkcyjną (audyt SEO, PR #41, pkt 6 poz. 6).
- **Źródło:** rozmowa właściciela z 2026-12-06
- **Status:** Zatwierdzona

### D-287 – Scalenie PR #41 (audyt SEO/AEO/GEO) i PR #42 (CLAUDE.md – samodzielność techniczna)
- **Data:** 2026-12-06
- **Obszar:** dokumentacja / zasady pracy
- **Opis:** (1) Scalono PR #41 (`docs/AUDYT_SEO_AEO_GEO.md`) i PR #42 (podsekcja „Samodzielność techniczna” w `CLAUDE.md` pkt 5). (2) Samodzielność dotyczy zadań zleconych do samodzielnej realizacji i nie obejmuje pozycji wymagających zawsze osobnej zgody (merge, wdrożenie, poczta i DNS, nowe zależności, zatwierdzone treści i wygląd, blokady, zasady bezpieczeństwa, operacje destrukcyjne, dane osobowe).
- **Uzasadnienie:** Zgoda właściciela na merge obu PR.
- **Źródło:** rozmowa właściciela z 2026-12-06
- **Status:** Zatwierdzona

### D-288 – Zatwierdzenie wyglądu formularza kontaktowego P3 (desktop i mobile, wszystkie stany)
- **Data:** 2026-12-06
- **Obszar:** wygląd / funkcjonalność / formularz
- **Opis:** (1) Zatwierdzono wygląd formularza P3 w wersji desktopowej (1440 px) i mobilnej (390 px) na podstawie wszystkich 14 zrzutów zestawu `kasiadent-witryna/zrzuty-formularz-p3-20261206-e/`, wraz ze wszystkimi przedstawionymi stanami: początek strony, formularz (góra i dół), błędy walidacji, sukces, błąd wysyłki, brak JavaScriptu. (2) Zatwierdzenie obejmuje brak dolnego paska „Umów wizytę” na mobilnej stronie Kontakt (polecenie właściciela z 2026-12-06; przyciski „Umów wizytę” w nagłówku i w treści strony pozostają). (3) Informacja „Formularz testowy…” (D-264, D-268) pozostaje wyłącznie w środowisku testowym i prototypie.
- **Uzasadnienie:** Akceptacja wyglądu była warunkiem wprowadzenia formularza P3 do źródła wydania.
- **Źródło:** rozmowa właściciela z 2026-12-06
- **Status:** Zatwierdzona

### D-289 – Zatwierdzenie obrazu Open Graph 1200 × 630 px i jego dołączenie do wydania
- **Data:** 2026-12-06
- **Obszar:** SEO / udostępnianie / materiały graficzne
- **Opis:** (1) Zatwierdzono wygląd obrazu `kasiadent-witryna/og-kandydat-20261206/og-kasiadent.jpg` (1200 × 630 px, JPEG, SHA-256 `be3d0f525cd662eb8d2c6154a56b4f1d3e63988ad2bdc6450325708408a34eb9`) bez zmian graficznych (uzupełnia D-285, który pozostaje bez zmian). (2) Obraz jest dołączany do wydania produkcyjnego jako `assets/img/og-kasiadent.jpg` z metadanymi `og:image`, `og:image:width`, `og:image:height` i `og:image:alt` na stronach indeksowanych (opcja `--obraz-og` generatora, D-286). (3) Tekst alternatywny przyjęty roboczo przez generator („Gabinet stomatologiczny dr KASIA DENT w Redzie”) – do potwierdzenia przez właściciela. (4) Potwierdzenie praw do wykorzystania fotografii (zgody, licencja) pozostaje warunkiem publikacji (D-255).
- **Uzasadnienie:** Podgląd linków w komunikatorach, mediach społecznościowych i wynikach AI.
- **Źródło:** rozmowa właściciela z 2026-12-06
- **Status:** Zatwierdzona (wygląd obrazu); publikacja warunkowana prawami do fotografii

### D-290 – Scalenie PR #39 (backend formularza, tryb ścisły bazy) i PR #40 (moduł JS formularza)
- **Data:** 2026-12-06
- **Obszar:** proces / backend / bezpieczeństwo
- **Opis:** (1) Zatwierdzono i scalono PR #39 (commit 5a8df42, merge c73d46e): w produkcji baza limitów nie jest tworzona automatycznie; tworzy ją wyłącznie świadoma inicjalizacja (`bin/czyszczenie.php --inicjuj`, po utracie `--inicjuj --po-utracie`); utrata, brak lub podmiana bazy blokuje wysyłkę (503, fail closed) do czasu interwencji; zatwierdzone limity (D-118, D-263, D-270, D-280) bez zmian. (2) Zatwierdzono i scalono PR #40 (merge 0492345): moduł JS wysyłki i test integracji. (3) Zgoda nie obejmuje wdrożenia na Hostido, uruchomienia prawdziwej wysyłki, zmian poczty ani DNS.
- **Uzasadnienie:** Zakończenie przeglądu bezpieczeństwa backendu #39 i przygotowanie kompletnego formularza P3.
- **Źródło:** rozmowa właściciela z 2026-12-06
- **Status:** Zatwierdzona

### D-291 – Formularz P3 w źródle wydania (kontrolowana aktualizacja D-154) i kandydat produkcyjny
- **Data:** 2026-12-06
- **Obszar:** proces / publikacja / formularz
- **Opis:** (1) Formularz P3 wprowadzono do źródła wydania `kasiadent-prototypy/podstrony/` (`kontakt.html`, `assets/css/kontakt.css`, `assets/js/kontakt-formularz.js`) zgodnie z procedurą D-154. Poprzednie zaakceptowane wersje zachowano w `kasiadent-podstrony-raport/narzedzia/zaakceptowane-wersje/` (`kontakt-pl-k-przed-p3.html`, `kontakt-css-k-przed-p3.css`, `kontakt-formularz-js-k-przed-p3.js`); w `uslugi.json` dodano trzy blokady (D-259) z odwołaniami do poprzednich wersji. (2) Wygenerowano lokalnego kandydata produkcyjnego z formularzem P3, modułem wysyłki, plikami PHP punktów wejścia i warstwą SEO/AEO/GEO (generator D-286, opcje `--modul-formularza` i `--obraz-og`), bez elementów testowych. (3) Zlecono kompleksowy audyt przedpublikacyjny P5. (4) Kandydat jest lokalny i niewdrożony.
- **Uzasadnienie:** Przygotowanie kompletnego wydania do oceny przed publikacją.
- **Źródło:** rozmowa właściciela z 2026-12-06
- **Status:** Zatwierdzona

### D-292 – Zatwierdzenie tekstu alternatywnego obrazu Open Graph (uzupełnia D-289 pkt 3)
- **Data:** 2026-12-07
- **Obszar:** SEO / treść
- **Opis:** Zatwierdzono tekst alternatywny obrazu OG: „Gabinet stomatologiczny dr KASIA DENT w Redzie”. Warunek dotyczący praw do fotografii (D-255, D-289 pkt 4) pozostaje bez zmian.
- **Uzasadnienie:** D-289 przyjmował ten tekst roboczo, do potwierdzenia.
- **Źródło:** rozmowa właściciela z 2026-12-07
- **Status:** Zatwierdzona

### D-293 – Optymalizacja przedpublikacyjna wydania – zakres i sposób
- **Data:** 2026-12-07
- **Obszar:** wydajność / bezpieczeństwo / narzędzia
- **Opis:** (1) Osobny krok `wydanie/optymalizuj.py` po generatorze produkcyjnym (D-286) zapisuje nowy katalog wydania; źródeł strony, zatwierdzonych treści i wyglądu ani blokad (D-154, D-259) nie zmienia. (2) Czcionki: pełne TTF zastąpione w wydaniu podzbiorami WOFF2 z kompletem polskich znaków, te same kroje, grubości i osie; nazwy wewnętrzne „KD Sans 3” i „KD Serif 4” (SIL OFL, zastrzeżona nazwa „Source”). (3) HERO: warianty 640–2560 px i oryginał 4096 px (`srcset`/`sizes`), bez zmiany zatwierdzonego kadru. (4) `.htaccess`: CSP, `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options`, cache i kompresja. HSTS odłożony do potwierdzenia HTTPS na Hostido. (5) Mobilny pasek CTA jako landmark `nav` z etykietą „Umów wizytę”, bez zmiany wyglądu i funkcji. (6) Komentarze wewnętrzne usuwane wyłącznie z generowanego wydania produkcyjnego (z plików publicznych).
- **Uzasadnienie:** Realizacja rekomendacji audytu przedpublikacyjnego P5 (`docs/AUDYT_P5.md`).
- **Źródło:** rozmowa właściciela z 2026-12-07
- **Status:** Zatwierdzona

### D-294 – Wyniki testów optymalizacji, poprawka cache i scalenie PR #45
- **Data:** 2026-12-07
- **Obszar:** testy / bezpieczeństwo / proces
- **Opis:** (1) Porównanie przed i po (lokalnie, `docs/AUDYT_P5_OPTYMALIZACJA.md`): Lighthouse strona główna mobile 75 → 93 (LCP 13,0 → 3,3 s), desktop 80 → 100; axe 0 naruszeń; zrzuty 36/38 identycznych (różnica tylko w przeskalowaniu HERO); blokady 31/31; formularz w środowisku testowym z atrapą poczty zaliczony. (2) Kontrola końcowa wykryła, że 41 skompresowanych plików wracało w całości zamiast odpowiedzi 304 (Apache dopisuje `-gzip` do ETag). Poprawka: reguła `RequestHeader edit "If-None-Match"` w generowanym `.htaccess` (commit 4942778); po niej 116/116 odpowiedzi 304, kontrole przez Apache 22/22, testy `wydanie/` 9/9. Po tej poprawce nie powtarzano zrzutów, axe i Lighthouse (zmienił się tylko `.htaccess`). (3) PR #45 w wersji 4942778 zatwierdzony i scalony do `main` (merge 4426d1b). (4) Nie sprawdzono: Hostido, HTTPS, Safari, Firefox, urządzeń fizycznych i prawdziwej poczty.
- **Uzasadnienie:** Zgoda właściciela na scalenie po kontroli wyniku działania skryptu.
- **Źródło:** rozmowa właściciela z 2026-12-07
- **Status:** Zatwierdzona

### D-295 – Zakończenie lokalnego etapu optymalizacji wydajności
- **Data:** 2026-12-07
- **Obszar:** proces / wydajność
- **Opis:** (1) Lokalny etap optymalizacji wydajności jest zakończony. Kolejne zmiany wydajnościowe wymagają wykazania istotnego problemu i zgody właściciela. (2) LCP około 3,3 s na emulowanym telefonie (strona główna, usługa) pozostaje znanym wynikiem i nie jest samo w sobie zleceniem dalszych zmian. (3) Wdrożenie na Hostido, konfiguracja prawdziwej poczty i zmiany DNS nadal wymagają osobnej zgody.
- **Uzasadnienie:** Osiągnięte wyniki są wystarczające na tym etapie.
- **Źródło:** rozmowa właściciela z 2026-12-07
- **Status:** Zatwierdzona

### D-296 – Kolejność prac do publikacji: publiczne uruchomienie dopiero z kompletną wersją PL i EN
- **Data:** 2026-12-07
- **Obszar:** proces / publikacja / wersje językowe
- **Opis:** (1) Kolejność: przygotowanie i przetestowanie infrastruktury Hostido; wstrzymanie publicznego uruchomienia strony; przygotowanie kompletnej wersji angielskiej; końcowe testy witryny PL + EN; jednoczesna publikacja obu wersji językowych po osobnej zgodzie właściciela. (2) Witryna nie zostanie udostępniona publicznie w samej wersji polskiej. (3) D-282 (przełącznik EN ukryty w wydaniu produkcyjnym) pozostaje zapisem dotychczasowym; widoczność przełącznika przy jednoczesnej publikacji zostanie ustalona w etapie wersji angielskiej.
- **Uzasadnienie:** Decyzja właściciela po zakończeniu etapu P5.
- **Źródło:** rozmowa właściciela z 2026-12-07
- **Status:** Zatwierdzona

### D-297 – Środowisko przedprodukcyjne /pre/ na Hostido – plan i zgody Z1–Z5
- **Data:** 2026-12-07
- **Obszar:** hosting / testy / bezpieczeństwo
- **Opis:** (1) Zatwierdzono plan `docs/PLAN_PREPRODUKCJA_HOSTIDO.md` i środowisko `https://host126812.xce.pl/pre/` (hasło Basic Auth, `noindex`, przekierowanie na HTTPS, backend poza `public_html` w trybie testowym z osobną bazą testową). (2) Zatwierdzono etapy: Z1 odczyt konfiguracji Hostido przez SSH; Z2 wariant `/pre/` i skrypty kontrolne; Z3 wdrożenie statycznej strony z hasłem i blokadą indeksowania; Z4 PHP i formularz z osobną testową bazą, bez wysyłania prawdziwych wiadomości; Z5 konfiguracja i testy crona; testy HTTPS, LiteSpeed, CSP, kompresji, cache i odpowiedzi 304. (3) Istniejące środowisko `/test/` pozostaje bez zmian; zatwierdzone treści, wygląd i blokady bez zmian. (4) Osobnej zgody nadal wymagają: scalenie PR, wdrożenie niescalonego kodu, prawdziwa poczta i SMTP, zmiany DNS, HSTS, inicjalizacja produkcyjnej bazy, rozstrzygnięcia prawne i publiczne udostępnienie witryny. (5) Praca samodzielna w zatwierdzonym zakresie; zatrzymanie przy istotnym problemie technicznym, ryzyku bezpieczeństwa lub konieczności zmiany zatwierdzonych decyzji.
- **Uzasadnienie:** Sprawdzenie infrastruktury na prawdziwym serwerze przed publikacją (D-296 pkt 1).
- **Źródło:** rozmowa właściciela z 2026-12-07
- **Status:** Zatwierdzona

### D-298 – Plik haseł środowiska /pre/: uprawnienia 644 i hash bcrypt (wariant A)
- **Data:** 2026-12-07
- **Obszar:** hosting / bezpieczeństwo / środowisko przedprodukcyjne
- **Opis:** (1) Plik `~/.htpasswd-kasiadent-pre` (poza `public_html`) ma uprawnienia 644; hasło użytkownika `kasiadent` zmienione przez właściciela i zapisane jako hash bcrypt (koszt 12). (2) Dotyczy wyłącznie tego pliku; konfiguracja, baza testowa, klucze i katalogi aplikacji zachowują uprawnienia 600/700. (3) Powód: LiteSpeed na Hostido odczytuje plik haseł tylko przy 644 – próba na jednorazowym pliku: 644 → 200, 640 → 401, 600 → 401; konto należy wyłącznie do własnej grupy, więc wariant 640 z grupą serwera jest niemożliwy. (4) Katalog domowy 710 i izolacja CageFS; plik niedostępny przez HTTP (403/400). (5) Uprawnienie 644 dla innych plików wymaga osobnej zgody.
- **Uzasadnienie:** Bez odczytu pliku haseł logowanie do `/pre/` było niemożliwe (D-297, testy Z3–Z5).
- **Źródło:** rozmowa właściciela z 2026-12-07 (zatwierdzenie wariantu A)
- **Status:** Zatwierdzona

### D-299 – Zakończenie Z4–Z5 na Hostido, poprawki kontroli i tymczasowe odstępstwo LiteSpeed dla `/404.html`
- **Data:** 2026-12-07
- **Obszar:** hosting / testy / SEO / środowisko przedprodukcyjne
- **Opis:**
  - (1) Scalono PR #50 (commit f99b5b7) z wynikami Z4–Z5 (`docs/AUDYT_PRE_BEZPIECZENSTWO.md`, pkt 11).
  - (2) Zaakceptowano poprawki kontroli `wydanie/pre/kontrola-pre.py`:
    - normalizacja wartości nagłówków (LiteSpeed przez HTTP/1.1 dopełnia `Cache-Control` spacjami);
    - brak wymogu kompresji plików mniejszych niż 200 B (LiteSpeed nie kompresuje `polityka.css`, 99 B).
  - (3) Tymczasowo zaakceptowano zachowanie LiteSpeed:
    - przez kilkanaście sekund po obsłużeniu błędu 404 bezpośrednie żądanie `/404.html` może zwrócić 200 ze stroną 404 zamiast 301 → `/404`;
    - poza tym oknem `/404.html` daje 301 → `/404` → 404;
    - pomiar na `/pre/`: 200 bezpośrednio po 404, 301 po 20 s i później.
  - (4) D-228 pozostaje bez zmian; jest to odstępstwo od jej pkt 5 wyłącznie dla adresu `/404.html` i wyłącznie w opisanym oknie czasowym.
  - (5) Warunki:
    - przed publiczną publikacją ponownie sprawdzić zachowanie na docelowej domenie, także pod kątem SEO i indeksowania;
    - jeżeli odstępstwo obejmie inne adresy albo zacznie wpływać na działanie strony, przedstawić rozwiązanie do akceptacji.
  - (6) Z6 (porządek po etapie) nie jest zatwierdzony.
- **Uzasadnienie:** Strona 404 ma `noindex, follow` i nie ujawnia danych. Usunięcie zjawiska wymagałoby zmiany adresu dokumentu błędu, czyli generatora i D-228, co jest nieproporcjonalne do skutku.
- **Źródło:** rozmowa właściciela z 2026-12-07 (zatwierdzenie merge PR #50)
- **Status:** Zatwierdzona

### D-300 – Wersja angielska: akceptacja planu E0–E6, samodzielność tłumaczeń, hreflang i organizacja prac
- **Data:** 2026-12-08
- **Obszar:** wersje językowe / treść / SEO / proces
- **Opis:**
  - (1) Scalono PR #51 (commit dc0f5bb). Zatwierdzono plan `docs/PLAN_WERSJA_EN.md` (E0–E6) ze zmianami organizacyjnymi z pkt 6.
  - (2) **D1 – tłumaczenia.**
    - Claude samodzielnie przygotowuje naturalne tłumaczenia na brytyjski angielski, zachowując sens, zakres usług i poprawność medyczną.
    - Brak akceptacji poszczególnych tekstów i brak zatrzymania po E1.
    - Teksty EN pozostają robocze do końcowej oceny właściciela w jednym zbiorczym pakiecie.
    - Zatwierdzone wcześniej teksty EN (D-141, `content/README.md`) pozostają; aktualizowane są tylko tam, gdzie PL zmieniło się później.
  - (3) **D2 – polityka prywatności EN.**
    - Tłumaczenie z dopiskiem „In case of any discrepancy, the Polish version prevails.”.
    - Bez nowych zobowiązań i informacji, których nie ma w PL.
    - Weryfikacja prawna przed publikacją.
  - (4) **D3 – hreflang i dane strukturalne.**
    - Wzajemne hreflang `pl`/`en` z odnośnikiem do siebie, bez `x-default`.
    - Każda wersja ma własny canonical.
    - Oznaczenie języka w danych strukturalnych.
    - Widoczny przełącznik języka prowadzi do odpowiednika aktualnej strony. Realizuje D-282 pkt 3 razem z publikacją EN.
  - (5) **D4.** D-169 otrzymuje status „Zastąpiona przez D-296” w zakresie kolejności publikacji; treść historyczna D-169 bez zmian.
  - (6) **Organizacja prac.**
    - Inwentaryzacja i uzupełnienie wszystkich brakujących i nieaktualnych tekstów EN; następnie bez przerw generatory, SEO, integracja formularza i testy.
    - Wykorzystanie istniejących szablonów, zdjęć, CSS, JS i zatwierdzonej mapy URL.
    - PL bez zmian, potwierdzone sumami kontrolnymi.
    - Testy responsywności, SEO, dostępności, formularza i przełącznika języka.
    - Jeden końcowy pakiet do oceny: teksty PL/EN, podgląd, wyniki testów, ryzyka, ewentualne decyzje.
  - (7) **Zasady.**
    - Claude samodzielnie tworzy gałęzie, commity, testy i PR-y (także zależne); merge wyłącznie za zgodą właściciela.
    - Na Hostido wdraża się tylko scalony kod; wdrożenie PL + EN na `/pre/` po scaleniu odpowiednich PR-ów.
    - Bez zmian zatwierdzonych treści PL, wyglądu i funkcjonalności. Dłuższe tłumaczenie, które nie mieści się w układzie, najpierw skraca się naturalnym sformułowaniem o tym samym znaczeniu; zmiany wizualne wymagają akceptacji.
    - Bez zmian `/test/`, DNS, prawdziwej poczty i produkcyjnej bazy; bez publicznej publikacji.
- **Uzasadnienie:** Maksymalna samodzielność przy wersji EN przy zachowaniu zatwierdzonej wersji PL (D-296).
- **Źródło:** rozmowa właściciela z 2026-12-08 (zatwierdzenie merge PR #51 i planu EN)
- **Status:** Zatwierdzona

### D-301 – Dokument błędu EN w `en/.htaccess` (wariant W3) i rozszerzenie odstępstwa D-299 na `/en/404.html`
- **Data:** 2026-12-08
- **Obszar:** hosting / wersje językowe / testy / SEO
- **Opis:**
  - (1) **Diagnoza.** Testy poziomu C na `/pre/` (LiteSpeed, Hostido) wykazały, że nieistniejące adresy pod `/en/` zwracały 404 z polską stroną błędu. LiteSpeed pomija `ErrorDocument` w bloku `<If>` w żadnej z badanych składni. Próba odbyła się w osobnym katalogu `/pre/kd-proba-404en/`, przeniesionym później do `~/wydania`.
  - (2) Zatwierdzono **wariant W3** i scalono PR #55 (commit d9e2118, merge c1b9a72):
    - główny `.htaccess` nie zawiera bloku `<If>`;
    - osobny plik `en/.htaccess` zawiera wyłącznie `ErrorDocument 404 /en/404.html`, bez dyrektyw `mod_rewrite`; reguły katalogu głównego obowiązują dalej;
    - `wydanie/przedprodukcja.py` odrzuca `<If>` i dodaje prefiks środowiska w `en/.htaccess`.
  - (3) Zatwierdzono zmianę generatorów poza repozytorium (`buduj-witryne.py`, `buduj-witryne-produkcja.py`), wykonaną z kopiami i sumami kontrolnymi sprzed zmian.
    - Wydanie PL + EN poza głównym `.htaccess` i nowym `en/.htaccess` pozostaje bajtowo identyczne z poprzednim kandydatem.
    - D-228, D-300 i zatwierdzone treści bez zmian.
  - (4) **Rozszerzenie D-299.** Tymczasowe odstępstwo LiteSpeed obejmuje także adres `/en/404.html`, na tych samych warunkach co `/404.html`:
    - przez krótki czas po obsłużeniu błędu 404 bezpośrednie żądanie `/en/404.html` może zwrócić 200 z angielską stroną błędu (`noindex, follow`) zamiast 301 → `/en/404`;
    - poza tym oknem obowiązuje 301 → `/en/404` → 404.
  - (5) Rozszerzenie dotyczy wyłącznie `/en/404.html` i nie obejmuje innych adresów. Warunki D-299 pkt 5 obowiązują także dla tego adresu:
    - ponowne sprawdzenie na docelowej domenie, także pod kątem SEO i indeksowania;
    - rozwiązanie do akceptacji, jeżeli odstępstwo obejmie inne adresy albo zacznie wpływać na działanie strony.
  - (6) Historyczny wpis D-299 pozostaje bez zmian. Z6 nadal nie jest zatwierdzony.
- **Uzasadnienie:** Jedyny sprawdzony na LiteSpeed sposób na angielską stronę błędu bez zmiany adresów, treści i architektury. Odstępstwo dla `/en/404.html` ma ten sam charakter i skutek co zaakceptowane dla `/404.html`.
- **Źródło:** rozmowa właściciela z 2026-12-08 (zatwierdzenie wariantu W3, merge PR #55 i rozszerzenia D-299)
- **Status:** Zatwierdzona

### D-302 – Polityka prywatności: wersje robocze do weryfikacji prawnej, kopie zapasowe (warunkowo) i zapytanie do Hostido
- **Data:** 2026-12-12
- **Obszar:** treść / RODO / hosting
- **Opis:**
  - (1) **PP-1 – zaakceptowana.** Teksty PL i EN oraz poprawki Z1–Z9 mogą zostać przygotowane do weryfikacji prawnej jako wersje robocze. Nie jest to zgoda na publikację ani na zmianę zatwierdzonych plików `content/`.
  - (2) **PP-2 – zaakceptowana warunkowo; warunek otwarty.** Preferowane są standardowe kopie zapasowe Hostido, bez wyłączania bazy limitów i bez dodatkowej rotacji klucza HMAC. Decyzja końcowa zależy od potwierdzenia rzeczywistej retencji, zakresu danych, zabezpieczeń i oceny prawnej.
  - (3) **PP-3 – zaakceptowana.** Zapytanie do Hostido rozszerza się o pięć pytań. Wiadomość ma być gotowa do wysłania, bez wysyłania i bez wymyślania danych konta.
- **Uzasadnienie:** Polityka musi opisywać rzeczywiste przetwarzanie danych, a okresy przechowywania i model poczty wymagają potwierdzenia przez hosting i prawnika.
- **Źródło:** rozmowa właściciela z 2026-12-12 (decyzje do PR #57)
- **Status:** Zatwierdzona; częściowo zastąpiona przez D-308 w zakresie warunku PP-2 i zapytania do Hostido (PP-3)

### D-303 – Tryb wydania „Wykluczenie nazwiska”
- **Data:** 2026-12-12
- **Obszar:** treść / SEO / proces wdrażania
- **Opis:**
  - (1) `/o-mnie` i `/en/about` do odwołania wyświetlają informację o przygotowywaniu strony zamiast pełnych biogramów. Docelowe treści i fotografie pozostają zachowane poza publicznym wydaniem.
  - (2) Tryb nie ma daty wygaśnięcia. Przywrócenie pełnych stron wymaga wyraźnego polecenia właściciela.
  - (3) **WN-1.** Zaakceptowano teksty i założenia stron tymczasowych PL i EN z `docs/WYKLUCZENIE_NAZWISKA.md` (pkt 5).
  - (4) **WN-2.** Repozytorium pozostaje publiczne. Wykluczenie dotyczy witryny, nie repozytorium ani historii Git.
  - (5) Proces wdrażania ma automatyczną blokadę publikacji pełnych stron O mnie w czasie obowiązywania trybu. Kontrola ręczna nie wystarcza.
  - (6) Wszystkie prawnie wymagane dane administratora pozostają zachowane do czasu rozstrzygnięcia prawnego.
  - (7) Decyzja nie jest zgodą na merge ani wdrożenie. Pozostałe zatwierdzone treści i wygląd bez zmian.
- **Uzasadnienie:** Czasowe ograniczenie podawania nazwiska w treściach prezentacyjnych witryny, odwracalne i zabezpieczone przed przypadkową publikacją.
- **Źródło:** rozmowa właściciela z 2026-12-12 (decyzje do PR #57 i #58)
- **Status:** Zatwierdzona

### D-304 – Mapa Google na Kontakcie: wariant A i współrzędne gabinetu
- **Data:** 2026-12-12
- **Obszar:** mapa / Kontakt / wygląd
- **Opis:**
  - (1) Zatwierdzono wygląd wariantu A: interaktywna mapa Google widoczna automatycznie po wejściu na Kontakt PL i EN, bez przycisku „Pokaż mapę”; pełna szerokość okna, bezpośrednio nad stopką bez odstępów, 500 / 420 / 360 px (D-177), skala i wygląd jak w prototypie, identyczny układ PL i EN.
  - (2) Wariant B (mapa po kliknięciu) nie jest przeznaczony do wdrożenia; jego dokumentacja zostaje jako rozwiązanie alternatywne.
  - (3) Obowiązujące współrzędne gabinetu: **54.595130, 18.361061**. Pinezka i odnośniki nawigacyjne wskazują ten punkt. „Wyznacz trasę” / „Get directions”: `https://www.google.com/maps/dir/?api=1&destination=54.595130%2C18.361061`. Adres tekstowy gabinetu bez zmian.
  - (4) Akceptacja dotyczy wyglądu i funkcjonalności. Nie rozstrzyga kwestii prawnych (D-177 pkt 2–3, D-217, D-220); polityki prywatności i mechanizm cookies bez zmian. Decyzja nie jest zgodą na merge ani wdrożenie.
- **Uzasadnienie:** Mapa jak w referencji, z jednym, jednoznacznym punktem docelowym.
- **Źródło:** rozmowa właściciela z 2026-12-12
- **Status:** Zatwierdzona

### D-305 – Mapa Google: kod plus w osadzonej ramce (natywna wizytówka)
- **Data:** 2026-12-13
- **Obszar:** mapa / Kontakt
- **Opis:**
  - (1) Osadzona mapa na Kontakcie PL i EN wskazuje kod plus `H9W6+3C3 Reda`, aby Google pokazywał natywną wizytówkę z przyciskami.
  - (2) Świadomie zaakceptowane odstępstwo od D-304 pkt 3, **wyłącznie dla pinezki osadzonej mapy**: stoi ok. 1,2 m od punktu 54.595130, 18.361061.
  - (3) „Wyznacz trasę” / „Get directions” nadal prowadzi do dokładnych współrzędnych 54.595130, 18.361061. Adres tekstowy gabinetu, wygląd, skala i wymiary mapy bez zmian.
  - (4) W przyszłości kod plus może zostać zastąpiony zweryfikowanym Profilem Firmy Google; wymaga to osobnej decyzji.
- **Uzasadnienie:** Dla samych współrzędnych Google nie tworzy wizytówki.
- **Źródło:** rozmowa właściciela z 2026-12-13
- **Status:** Zatwierdzona

### D-306 – Cennik PL i EN od 01.12.2026: zatwierdzone ceny, znieczulenie i naprawa aktualizacji
- **Data:** 2026-12-13
- **Obszar:** treść / cennik / narzędzia
- **Opis:**
  - (1) Zatwierdzone ceny: wypełnienie kompozytowe 380–430 zł; korona porcelanowa na metalu 2 200 zł; korona pełnoceramiczna 2 600 zł i korona cyrkonowa 2 600 zł (dwie osobne pozycje); inlay/onlay porcelanowy 2 600 zł (podwyżka o 62,5% świadomie zaakceptowana); bonding – za punkt 900–1 000 zł (w EN „per point”).
  - (2) Pozostałe jednoznaczne aktualizacje cen zaakceptowane.
  - (3) Nowa pozycja w obu wersjach: znieczulenie miejscowe 50 zł (stomatologia zachowawcza). Cennik ma 42 pozycje.
  - (4) Nie dodaje się korony tymczasowej, protezy hybrydowej, implantologii ani innych niezatwierdzonych usług.
  - (5) Generator cennika naprawiony; zatwierdzone strony cennika aktualizuje się narzędziem `aktualizuj-cennik.py` (próba → wykonanie po akceptacji → wycofanie), bez ręcznej edycji HTML.
  - (6) Wdrożenie na `/pre/`, merge i publikacja wymagają osobnych zgód.
- **Uzasadnienie:** Nowy cennik gabinetu obowiązujący od 01.12.2026.
- **Źródło:** rozmowa właściciela z 2026-12-13
- **Status:** Zatwierdzona

### D-307 – Hosting: pakiet NVME 2 i umowa powierzenia z Hostido
- **Data:** 2026-12-14
- **Obszar:** hosting / RODO
- **Opis:**
  - (1) Konto Hostido host126812, pakiet NVME 2 (10 GB).
  - (2) Umowa powierzenia przetwarzania danych osobowych nr 407/2026 z 14.12.2026. Podmiot przetwarzający: Hostido.pl Gałązka Spółka jawna, ul. Kartuska 5, 80-103 Gdańsk. Umowa obejmuje standardowe kategorie osób, dane kontaktowe, techniczne i dane szczególnej kategorii.
  - (3) § 2 ust. 3 umowy odwołuje się do art. 9 ust. 2 lit. b RODO, niedostosowanego do działalności stomatologicznej. Umowa zostaje; nie żąda się od Hostido indywidualnej korekty. Rozbieżność pozostaje do wąskiej oceny prawnej.
  - (4) Egzemplarz umowy przechowuje właściciel; nie trafia do repozytorium.
- **Uzasadnienie:** Uregulowanie powierzenia przetwarzania z dostawcą hostingu i poczty.
- **Źródło:** rozmowa właściciela z 2026-12-14
- **Status:** Zatwierdzona

### D-308 – Standardowe kopie zapasowe Hostido i rezygnacja z zapytania do Hostido
- **Data:** 2026-12-14
- **Obszar:** hosting / RODO / proces
- **Opis:**
  - (1) Zostają standardowe kopie zapasowe pakietu NVME 2. Nie wyłącza się katalogów z kopii i nie wprowadza dodatkowej rotacji klucza HMAC.
  - (2) Nie wysyła się dziewięciu pytań ani żadnego nowego zapytania do Hostido; odpowiedź Hostido nie jest warunkiem dalszych prac ani publikacji. Przygotowany tekst zostaje jako archiwalny.
  - (3) Politykę prywatności opisuje się na podstawie umowy i publicznej dokumentacji Hostido, ostrożnie i bez wymyślania okresów. Ocena prawna tekstu pozostaje.
- **Uzasadnienie:** Wystarczające są standardowe warunki usługi; czekanie na odpowiedź blokowałoby publikację.
- **Źródło:** rozmowa właściciela z 2026-12-14
- **Status:** Zatwierdzona

### D-309 – ModSecurity włączone i ostrożne założenie co do logów
- **Data:** 2026-12-14
- **Obszar:** hosting / bezpieczeństwo / RODO
- **Opis:**
  - (1) ModSecurity pozostaje włączone. Nie zamawia się indywidualnej zmiany konfiguracji logów.
  - (2) Przyjmuje się ostrożnie, że logi bezpieczeństwa mogą zawierać dane techniczne, fragmenty żądań albo pełne dane przesyłane przez formularz.
  - (3) Nie twierdzi się, że Hostido rzeczywiście zapisuje treść wiadomości – nie ma takiego potwierdzenia.
- **Uzasadnienie:** Ochrona serwera jest ważniejsza niż indywidualna konfiguracja; polityka ma obejmować możliwe sytuacje.
- **Źródło:** rozmowa właściciela z 2026-12-14
- **Status:** Zatwierdzona

### D-310 – Obecne zdjęcie Diagnostyki RTG zostaje do publikacji (częściowo zastępuje D-161 i D-167)
- **Data:** 2026-12-14
- **Obszar:** materiały graficzne / proces
- **Opis:**
  - (1) Zostają obecne zdjęcia hero i kafelka „Diagnostyka RTG” w wersjach PL i EN. Nie wymienia się ich przed uruchomieniem.
  - (2) Obowiązek wymiany przed publikacją i związane z nią czynności (D-161 pkt 3–4, D-167) przestają być warunkiem publikacji; wymiana nie blokuje publikacji.
  - (3) Nadal wymagane są prawa do publicznego wykorzystania obecnego zdjęcia.
  - (4) Poprawność anatomiczna pozostaje niepotwierdzona (D-161); zdjęcia nie oznacza się jako poprawnego anatomicznie.
- **Uzasadnienie:** Wymiana fotografii nie może opóźniać uruchomienia strony.
- **Źródło:** rozmowa właściciela z 2026-12-14
- **Status:** Zatwierdzona

### D-311 – Hostido produkcja: odczyt
- **Data:** 2026-12-14
- **Obszar:** proces / hosting
- **Opis:**
  - (1) Jednorazowa zgoda na jedną sesję odczytu konta Hostido (zakres „odczyt”): `wdroz-prod.sh rozpoznanie` i `wdroz-prod.sh lista`, z zapisem wyników lokalnie, poza repozytorium.
  - (2) Bez zapisu na serwerze. Zgoda nie obejmuje zakresów `serwer`, `wiadomosci`, `publikacja`, panelu, DNS ani poczty.
  - (3) Wiersz `odczyt D-311` w `wydanie/prod/autoryzacja.txt` istnieje tylko na czas sesji; kolejna sesja wymaga nowej zgody.
- **Uzasadnienie:** Ustalenie stanu początkowego przed konfiguracją produkcyjną.
- **Źródło:** rozmowa właściciela z 2026-12-14
- **Status:** Zatwierdzona

### D-312 – Bezpłatny Gmail: pozytywna odpowiedź prawna przekazana przez właściciela
- **Data:** 2026-12-14
- **Obszar:** RODO / poczta
- **Opis:**
  - (1) Właściciel potwierdza pozytywną odpowiedź prawną w sprawie korzystania z bezpłatnego konta Gmail w przyjętym modelu obsługi korespondencji.
  - (2) Bez zmian: Gmail pozostaje bezpłatny, model Hostido → przekierowanie → Gmail (D-261) pozostaje.
  - (3) Zamyka to oczekiwanie na ocenę prawną w tym zakresie.
- **Uzasadnienie:** Podstawą jest informacja właściciela o otrzymanej pozytywnej odpowiedzi prawnej. Treść opinii nie została przekazana ani zweryfikowana przy tym wpisie; nie przypisuje się prawnikowi dalszych ustaleń ani warunków. Ocena dotyczy wyłącznie tej kwestii.
- **Źródło:** rozmowa właściciela z 2026-12-14
- **Status:** Zatwierdzona

### D-313 – Automatycznie ładowana mapa Google: pozytywna odpowiedź prawna przekazana przez właściciela
- **Data:** 2026-12-14
- **Obszar:** RODO / mapa
- **Opis:**
  - (1) Właściciel potwierdza pozytywną odpowiedź prawną w sprawie automatycznego ładowania osadzonej mapy Google na stronie Kontakt.
  - (2) Bez zmian: mapa ładuje się automatycznie, bez aktywowania kliknięciem (D-304, D-305).
  - (3) Zamyka to oczekiwanie na ocenę prawną w tym zakresie.
- **Uzasadnienie:** Podstawą jest informacja właściciela o otrzymanej pozytywnej odpowiedzi prawnej. Treść opinii nie została przekazana ani zweryfikowana przy tym wpisie; nie przypisuje się prawnikowi dalszych ustaleń ani warunków. Ocena dotyczy wyłącznie tej kwestii.
- **Źródło:** rozmowa właściciela z 2026-12-14
- **Status:** Zatwierdzona

### D-314 – Dane identyfikacyjne praktyki: pozytywna odpowiedź prawna przekazana przez właściciela
- **Data:** 2026-12-14
- **Obszar:** treść / prawo
- **Opis:**
  - (1) Właściciel potwierdza pozytywną odpowiedź prawną w sprawie obecnego sposobu prezentowania danych identyfikacyjnych indywidualnej praktyki dentystycznej.
  - (2) Bez zmian; tryb „Wykluczenie nazwiska” (D-303) trwa.
  - (3) Zamyka to oczekiwanie na ocenę prawną w tym zakresie.
- **Uzasadnienie:** Podstawą jest informacja właściciela o otrzymanej pozytywnej odpowiedzi prawnej. Treść opinii nie została przekazana ani zweryfikowana przy tym wpisie; nie przypisuje się prawnikowi dalszych ustaleń ani warunków. Ocena dotyczy wyłącznie tej kwestii.
- **Źródło:** rozmowa właściciela z 2026-12-14
- **Status:** Zatwierdzona

### D-315 – Model formularza i polityki prywatności: pozytywna odpowiedź prawna przekazana przez właściciela
- **Data:** 2026-12-14
- **Obszar:** RODO / formularz / hosting
- **Opis:**
  - (1) Właściciel potwierdza pozytywną odpowiedź prawną w sprawie przyjętego modelu formularza i polityki prywatności, w tym retencji danych, przetwarzania ewentualnych danych o zdrowiu oraz rozbieżności § 2 ust. 3 standardowej umowy powierzenia Hostido.
  - (2) Bez zmian: zasady formularza i okresy przechowywania, umowa nr 407/2026 (D-307), ModSecurity bez indywidualnej konfiguracji (D-309), standardowe kopie NVME 2 (D-308).
  - (3) Zamyka to oczekiwanie na ocenę prawną w tym zakresie. Nie zastępuje akceptacji ostatecznych tekstów PL i EN, kontroli technicznej domeny i poczty ani zgód na wdrożenie i publikację.
  - (4) Ocena nie obejmuje cennika (D-188).
- **Uzasadnienie:** Podstawą jest informacja właściciela o otrzymanej pozytywnej odpowiedzi prawnej. Treść opinii nie została przekazana ani zweryfikowana przy tym wpisie; nie przypisuje się prawnikowi dalszych ustaleń ani warunków. Ocena dotyczy wyłącznie tej kwestii.
- **Źródło:** rozmowa właściciela z 2026-12-14
- **Status:** Zatwierdzona

### D-316 – Hostido produkcja: serwer
- **Data:** 2026-12-14
- **Obszar:** proces / hosting
- **Opis:**
  - (1) Jednorazowa sesja konfiguracji zaplecza produkcyjnego w zakresie „serwer”: utworzenie wymaganej kopii, przygotowanie i wgranie kodu aplikacji formularza poza `public_html`, ustawienie niezbędnych uprawnień, kontrola kompletności plików, sprawdzenie odseparowania od `/pre/` i `/test/`, przygotowanie mechanizmu przywrócenia aplikacji.
  - (2) Bez zmiany zawartości `public_html` i działającej konfiguracji innych domen. Zgoda nie obejmuje DNS, wyłączenia DNSSEC, publikacji ani wycofania witryny.
  - (3) Wiersz `serwer D-316` w `wydanie/prod/autoryzacja.txt` istnieje tylko na czas sesji i jest usuwany także po błędzie.
- **Uzasadnienie:** Przygotowanie zaplecza przed migracją DNS i publikacją.
- **Źródło:** rozmowa właściciela z 2026-12-14
- **Status:** Zatwierdzona

### D-317 – Hostido produkcja: wiadomosci
- **Data:** 2026-12-14
- **Obszar:** proces / hosting / formularz
- **Opis:**
  - (1) Zaplecze wiadomości w zakresie „wiadomosci”: konfiguracja SMTP, jednorazowa inicjalizacja bazy SQLite, włączenie crona produkcyjnego i sprawdzenie jego działania, kontrola uprawnień i logów technicznych.
  - (2) Hasło SMTP wpisuje wyłącznie właściciel we własnym terminalu; nie trafia do repozytorium, logów ani raportów.
  - (3) Wyłącznie model D-261: osobna skrzynka techniczna nadawcy (propozycja `formularz@kasiadent.pl`), przekierowanie do bezpłatnego Gmaila, odpowiedzi z Gmaila, bez aliasu do wysyłania z Gmaila, bez załączników i bazy wiadomości, standardowe zabezpieczenia antyspamowe.
  - (4) Próby wyłącznie z fikcyjną treścią, po uprzedzeniu właściciela. Do publikacji formularz pozostaje niedostępny publicznie. Istniejące zadania crona bez zmian.
  - (5) Wiersz `wiadomosci D-317` istnieje tylko na czas sesji. Zgoda nie obejmuje DNS, DNSSEC ani publikacji.
- **Uzasadnienie:** Przygotowanie przekazywania wiadomości przed publikacją.
- **Źródło:** rozmowa właściciela z 2026-12-14
- **Status:** Zatwierdzona

### D-318 – Hostido produkcja: sonda
- **Data:** 2026-12-16
- **Obszar:** proces / hosting / formularz
- **Opis:**
  - (1) Jedna sesja sondy PHP (`wdroz-prod.sh sonda-php`) przed publikacją: chwilowy plik o losowej nazwie w `public_html` domeny `kasiadent.pl` i chwilowy katalog próbny obok `public_html`; jedno żądanie diagnostyczne (open_basedir, wczytanie kodu formularza, odczyt pliku konfiguracji próbnej, zapis SQLite poza `public_html`, połączenie TLS z serwerem SMTP).
  - (2) Plik odpowiada wyłącznie na żądanie z jednorazowym kluczem i najdłużej 2 minuty, w pozostałych przypadkach 404. Odpowiedź bez haseł, ścieżek prywatnych i treści konfiguracji. Nic nie jest wysyłane.
  - (3) Pozostałe pliki `public_html`, `.htaccess`, DNS, `/pre/` i `/test/` bez zmian. Po sesji plik sondy i katalog próbny są bezwarunkowo wynoszone do `~/wydania`, a zawartość `public_html` jest porównywana bajtowo ze stanem sprzed sondy. Osierocone pliki sondy są wynoszone przed próbą.
  - (4) Wiersz `sonda D-318` istnieje w `autoryzacja.txt` tylko na czas sesji. Zgoda nie obejmuje wyłączenia izolacji PHP; przy blokadzie zaplecza Claude przedstawia najmniejszą zmianę tylko dla `kasiadent.pl`.
- **Uzasadnienie:** Sprawdzenie, czy izolacja PHP włączona dla domeny pozwala formularzowi korzystać z zaplecza poza `public_html`.
- **Źródło:** rozmowa właściciela z 2026-12-16
- **Status:** Zatwierdzona

### D-319 – Polityki prywatności PL i EN: akceptacja pełnych tekstów
- **Data:** 2026-12-16
- **Obszar:** prywatność / treści
- **Opis:** Zatwierdzono pełne teksty z załączników A (PL) i B (EN) `docs/POLITYKA_PRYWATNOSCI_PROPOZYCJA.md`; przeniesione do `content/polityka-prywatnosci_pl.md` i `content/polityka-prywatnosci_en.md` (metadane bez zmian). Model bez zmian: bezpłatny Gmail, przekierowanie Hostido → Gmail (D-261), automatycznie ładowana mapa Google (D-313), standardowe kopie zapasowe Hostido, ModSecurity włączony (D-309), bez Google Analytics (D-217), tryb D-303. Kontrole T1 (brak własnych cookies na domenie) i T2 (przekierowanie do Gmaila) pozostają warunkami technicznymi przed publikacją.
- **Uzasadnienie:** Teksty zgodne ze stanem faktycznym po pozytywnych odpowiedziach prawnych (D-312–D-315).
- **Źródło:** rozmowa właściciela z 2026-12-16 (zamknięcie PR #77 i finalne wydanie, pkt 2)
- **Status:** Zatwierdzona

### D-320 – Wersja angielska: końcowa akceptacja tekstów i etykiet
- **Data:** 2026-12-16
- **Obszar:** wersje językowe / treści
- **Opis:** Zatwierdzono teksty EN strony i etykiety (`docs/EN_PAKIET_AKCEPTACJI.md`, `docs/UI_LABELS_PL_EN.md`, cennik EN wg D-306) – końcowa ocena przewidziana w D-300 D1. Bez ponownego tłumaczenia.
- **Uzasadnienie:** Zamknięcie pakietu EN przed wspólną publikacją PL + EN.
- **Źródło:** rozmowa właściciela z 2026-12-16 (zamknięcie PR #77 i finalne wydanie, pkt 2)
- **Status:** Zatwierdzona

### D-321 – Weryfikacja medyczna artykułów i tłumaczeń
- **Data:** 2026-12-16
- **Obszar:** treści / medycyna
- **Opis:** Właściciel potwierdza weryfikację medyczną artykułów bloga i ich tłumaczeń EN (warunek D-195).
- **Uzasadnienie:** Warunek publikacji treści medycznych.
- **Źródło:** rozmowa właściciela z 2026-12-16 (zamknięcie PR #77 i finalne wydanie, pkt 2)
- **Status:** Zatwierdzona

### D-322 – Prawa do zdjęć w finalnym wydaniu
- **Data:** 2026-12-16
- **Obszar:** fotografie / prawa
- **Opis:** Właściciel potwierdza prawa do publicznego wykorzystania wszystkich zdjęć w finalnym wydaniu, w tym zdjęcia RTG (D-310) i obrazu udostępniania (D-289). Dokumenty pozostają poza repozytorium.
- **Uzasadnienie:** Warunek publikacji fotografii (D-255, D-289).
- **Źródło:** rozmowa właściciela z 2026-12-16 (zamknięcie PR #77 i finalne wydanie, pkt 2)
- **Status:** Zatwierdzona

### D-323 – Publikacja bez FAQ
- **Data:** 2026-12-16
- **Obszar:** treści / SEO
- **Opis:** Witryna zostaje opublikowana bez FAQ; FAQ (D-086) może zostać dodane później osobnym zadaniem.
- **Uzasadnienie:** FAQ nie blokuje publikacji.
- **Źródło:** rozmowa właściciela z 2026-12-16 (zamknięcie PR #77 i finalne wydanie, pkt 2)
- **Status:** Zatwierdzona

### D-324 – CEIDG: adres gabinetu w Redzie
- **Data:** 2026-12-16
- **Obszar:** prywatność / dane identyfikacyjne
- **Opis:** Właściciel potwierdza dodanie adresu gabinetu w Redzie do wpisu w CEIDG (warunek D-222).
- **Uzasadnienie:** Spójność danych identyfikacyjnych w polityce prywatności i w rejestrze.
- **Źródło:** rozmowa właściciela z 2026-12-16 (zamknięcie PR #77 i finalne wydanie, pkt 2)
- **Status:** Zatwierdzona

### D-325 – Cennik: bez dodatkowej konsultacji prawnej jako warunku publikacji
- **Data:** 2026-12-16
- **Obszar:** cennik / proces
- **Opis:** Właściciel rezygnuje z dodatkowej konsultacji prawnej cennika jako warunku publikacji wynikającego z D-188. Decyzja nie oznacza, że cennik uzyskał opinię prawną.
- **Uzasadnienie:** Decyzja właściciela.
- **Źródło:** rozmowa właściciela z 2026-12-16 (zamknięcie PR #77 i finalne wydanie, pkt 2)
- **Status:** Zatwierdzona

### D-326 – Znieczulenie przy usunięciu zęba mlecznego płatne dodatkowo
- **Data:** 2026-12-16
- **Obszar:** cennik
- **Opis:** Przy usunięciu zęba mlecznego (220 zł i 260 zł) znieczulenie miejscowe jest płatne dodatkowo: 50 zł. Ceny 50, 220 i 260 zł bez zmian. Brzmienie objaśnienia na stronie PL i EN wymaga osobnej akceptacji (propozycja w PR).
- **Uzasadnienie:** Rozstrzygnięcie kwestii otwartej w `docs/CENNIK_2026-12.md`.
- **Źródło:** rozmowa właściciela z 2026-12-16 (zamknięcie PR #77 i finalne wydanie, pkt 2)
- **Status:** Zatwierdzona

### D-327 – Cennik: brzmienie objaśnienia o dodatkowo płatnym znieczuleniu
- **Data:** 2026-12-16
- **Obszar:** cennik / treści
- **Opis:** Zatwierdzono brzmienie dopisku w informacjach końcowych cennika (uzupełnia D-326). PL: „Przy usunięciu zęba mlecznego (220 zł i 260 zł) znieczulenie miejscowe jest płatne dodatkowo: 50 zł.” EN: “For the extraction of a baby tooth (PLN 220 and PLN 260), local anaesthesia is charged additionally: PLN 50.” Ceny bazowe 220 zł i 260 zł bez zmian. Nazwy pozycji bez zmian.
- **Uzasadnienie:** Jednoznaczna informacja o dopłacie.
- **Źródło:** rozmowa właściciela z 2026-12-16 (zatwierdzenie cennika i zamknięcie PR #79)
- **Status:** Zatwierdzona

### D-328 – Cennik: dopłata za znieczulenie w nazwach pozycji usunięcia zęba mlecznego
- **Data:** 2026-12-16
- **Obszar:** cennik / treści
- **Opis:**
  - (1) Nazwy PL: „Usunięcie zęba mlecznego w znieczuleniu powierzchniowym (+ 50 zł za znieczulenie)”, „Usunięcie zęba mlecznego w znieczuleniu nasiękowym (+ 50 zł za znieczulenie)”.
  - (2) Nazwy EN: “Extraction of a baby tooth with topical anaesthesia (+ PLN 50 for anaesthesia)”, “Extraction of a baby tooth with local infiltration (+ PLN 50 for anaesthesia)”.
  - (3) Ceny podstawowe 220 zł i 260 zł bez zmian; akapit objaśniający z D-327 zostaje; w tekście polskim twarde spacje między liczbą a „zł”. Inne usługi i ceny bez zmian.
- **Uzasadnienie:** Dopłata widoczna przy samej pozycji, także na telefonie.
- **Źródło:** rozmowa właściciela z 2026-12-16 (zatwierdzenie korekty cennika)
- **Status:** Zatwierdzona

### D-329 – Formularz: globalny limit 8 wiadomości na 24 godziny (częściowo zastępuje D-263)
- **Data:** 2026-12-16
- **Obszar:** formularz / bezpieczeństwo
- **Opis:**
  - (1) Globalny limit wysyłek z formularza: 8 na 24 godziny (zastępuje wyłącznie wartość 100 / 24 h z D-263).
  - (2) Pozostałe limity antyspamowe bez zmian (D-263, D-270, D-280).
  - (3) Po próbie poczty i sprawdzeniu, jak Hostido liczy wiadomości, wysokość limitu globalnego może zostać ponownie przeanalizowana.
- **Uzasadnienie:** Hostido ogranicza wysyłkę do 20 wiadomości dziennie dla całego konta.
- **Źródło:** rozmowa właściciela z 2026-12-16 (kolejny etap – przygotowanie i publikacja)
- **Status:** Zatwierdzona

### D-330 – Hostido produkcja: serwer
- **Data:** 2026-12-16
- **Obszar:** proces / hosting / formularz
- **Opis:**
  - (1) Jedno ponowne wdrożenie wyłącznie aplikacji formularza (`wdroz-prod.sh aplikacja`) z limitem z D-329; istniejąca konfiguracja SMTP, klucze, baza SQLite i cron bez zmian.
  - (2) Po wdrożeniu kontrola i raport. Bez zmian w `public_html`, DNS, `/pre/` i `/test/`; bez wysyłania wiadomości.
  - (3) Wiersz `serwer D-330` istnieje w `autoryzacja.txt` tylko na czas sesji.
- **Uzasadnienie:** Wprowadzenie D-329 na serwerze.
- **Źródło:** rozmowa właściciela z 2026-12-16 (kolejny etap – przygotowanie i publikacja)
- **Status:** Zatwierdzona

### D-331 – Termin publikacji i data artykułów
- **Data:** 2026-12-16
- **Obszar:** proces / treści
- **Opis:**
  - (1) Publikacja PL + EN możliwie szybko, gdy strona będzie technicznie gotowa; bez sztywnej daty 21.12.2026.
  - (2) `datePublished` sześciu artykułów = rzeczywista data uruchomienia strony.
  - (3) Sama publikacja, zmiany DNS, wyłączenie DNSSEC i próbna wysyłka nadal wymagają osobnych zgód.
- **Uzasadnienie:** Skrócenie czasu do uruchomienia bez obniżania bezpieczeństwa i jakości.
- **Źródło:** rozmowa właściciela z 2026-12-16 (kolejny etap – przygotowanie i publikacja)
- **Status:** Zatwierdzona

### D-332 – DNS obu domen zostaje w AfterMarket
- **Data:** 2026-12-16
- **Obszar:** hosting / domeny / poczta
- **Opis:**
  - (1) Obsługa DNS `kasiadent.pl` i `drkasiadent.pl` zostaje w AfterMarket; serwerów nazw nie zmieniamy na Hostido.
  - (2) DNSSEC nie jest teraz ponownie włączany.
  - (3) Rekordy pocztowe w AfterMarket wg `docs/INSTRUKCJA_WLASCICIELA.md`; najpierw sprawdzenie istniejących rekordów i możliwości ich edycji.
  - (4) Zmiana rekordów A witryny, próbna wysyłka i publikacja wymagają osobnych zgód.
- **Uzasadnienie:** Szybsza i łatwiej odwracalna droga do publikacji.
- **Źródło:** rozmowa właściciela z 2026-12-16 (zatwierdzenie wariantu A)
- **Status:** Zatwierdzona

### D-333 – Wynik próby poczty; limit formularza 8 zostaje
- **Data:** 2026-12-18
- **Obszar:** poczta / formularz
- **Opis:**
  - (1) Jedna fikcyjna wiadomość z formularza (PL): HTTP 200, doręczona na Gmail gabinetu; pięć testów zabezpieczeń poprawnych; autoryzacja usunięta.
  - (2) Licznik Hostido 0/20 → 2/20: jedna wiadomość formularza z przekierowaniem zużywa dwie jednostki limitu.
  - (3) Limit formularza 8 wiadomości na dobę zostaje (D-329): do 16/20 jednostek, 4 w rezerwie przy braku innych wysyłek.
  - (4) Gmail: SPF PASS (185.110.48.173), DKIM FAIL (`d=kasiadent.pl`, `s=x`), DMARC PASS (p=reject). SPF i DMARC nie są osłabiane; celem jest PASS wszystkich trzech.
  - (5) Diagnostyka DKIM trwa; klucza nie zmieniamy ani nie generujemy, kolejnej wysyłki nie ma bez zgody.
  - (6) Zgoda na scalenie PR #82 po kontroli scalalności, aktualności i testów.
- **Uzasadnienie:** Zapis wyników przed dalszymi krokami.
- **Źródło:** rozmowa właściciela z 2026-12-18 (wyniki próby poczty)
- **Status:** Zatwierdzona

### D-334 – DNS `drkasiadent.pl` ustawiony; przyczyna DKIM FAIL ustalona
- **Data:** 2026-12-18
- **Obszar:** DNS / poczta
- **Opis:**
  - (1) Właściciel zastosował w AfterMarket szablon „DRKASIADENT – alias Hostido” (sześć rekordów, TTL 300): A `*`, `@`, `www` = 185.253.212.22, MX `10 blackhole.aftermarket.pl`, SPF `v=spf1 -all`, DMARC `p=reject`. Kontrola publiczna 18.12: zgodne.
  - (2) DKIM: podpis wiadomości próbnej pasuje do klucza z serwerów NS Hostido (`…MOQIDAQAB`), nie do klucza z DirectAdmin (`…cq1wIDAQAB`); treść i nagłówki są nienaruszone.
  - (3) Naprawa (zmiana rekordu `x._domainkey` w AfterMarket na klucz `…MOQIDAQAB`) wymaga osobnej zgody. Kluczy na serwerze nie zmieniamy.
- **Uzasadnienie:** Zapis wykonanej konfiguracji i dowodu przed naprawą.
- **Źródło:** rozmowa właściciela z 2026-12-18 (aktualizacja DNS drugiej domeny i diagnostyka DKIM)
- **Status:** Zatwierdzona

### D-335 – Hostido produkcja: publikacja
- **Data:** 2026-12-18
- **Obszar:** publikacja
- **Opis:**
  - (1) Zgoda na publikację wydania PL + EN w `public_html` domeny `kasiadent.pl` na Hostido, w trybie „Wykluczenie nazwiska” (D-303), z kopią poprzedniej zawartości i możliwością wycofania.
  - (2) Rekordy A obu domen przełącza ręcznie właściciel po potwierdzeniu gotowości serwera.
  - (3) `datePublished` sześciu artykułów = dzień uruchomienia (18.12.2026); przy przesunięciu dostosowanie daty bez kolejnej zgody.
  - (4) Bez zmian treści, wyglądu, cen i funkcji. Końcowa próbna wysyłka wymaga osobnej zgody.
- **Uzasadnienie:** Publikacja możliwie szybko (D-331).
- **Źródło:** rozmowa właściciela z 2026-12-18 (zakończenie przygotowań i publikacja produkcyjna)
- **Status:** Zatwierdzona

### D-336 – DKIM naprawiony w DNS; plik z hasłem usunięty; scalenie PR #83
- **Data:** 2026-12-18
- **Obszar:** poczta / bezpieczeństwo
- **Opis:**
  - (1) Właściciel zmienił w AfterMarket i w szablonie rekord `x._domainkey` na klucz, którym serwer podpisuje (`…MOQIDAQAB`). Kontrola: oba serwery AfterMarket i trzy resolvery zgodne (TTL 300).
  - (2) Weryfikacja lokalna zapisanej wiadomości próbnej: podpis pasuje do publikowanego klucza, treść i nagłówki zgodne. Wynik DKIM = PASS w Gmailu potwierdzi dopiero końcowa próba.
  - (3) Właściciel usunął wycofaną konfigurację SMTP; hasło zostało tylko w działającej konfiguracji (odczyt 18.12).
  - (4) PR #83 scalony za zgodą właściciela. Zgłoszenie do Hostido o rozbieżności kluczy przygotowane, wysyła właściciel; nie blokuje publikacji.
- **Uzasadnienie:** Zapis wykonanych poprawek.
- **Źródło:** rozmowa właściciela z 2026-12-18 (zakończenie przygotowań i publikacja produkcyjna)
- **Status:** Zatwierdzona

### D-337 – Incydent przy pierwszym wgraniu (18.12): fałszywy alarm kontroli, wydanie zostaje
- **Data:** 2026-12-18
- **Obszar:** publikacja / narzędzia
- **Opis:**
  - (1) Wgranie 18.12 ok. 18:46 zamieniło `public_html`, po czym kontrola zgłosiła „/o-mnie nie odpowiada 200” (kod 4). Odmowa wycofania: kopią była strona zastępcza hostingu bez `.htaccess`.
  - (2) Odczyt po incydencie (ok. 18:48): 115 plików zgodnych z manifestem, prawa 755/644, `/o-mnie` i pozostałe adresy odpowiadają 200, przekierowania 16/16, strony i pliki prywatne 51/51, kopia `prod-poprzednie-20261218-184654-1487655` kompletna (1 plik), konfiguracja, baza, cron i SMTP bez zmian.
  - (3) Przyczyna `/o-mnie`: błąd przejściowy tuż po zamianie katalogu. Najbardziej prawdopodobne: serwer przez chwilę nie stosował nowego `.htaccess` (strona główna działa bez reguł, `/o-mnie` ich wymaga). Nie udowodnione – bieżący dziennik serwera WWW jest niedostępny dla konta.
  - (4) Poprawki: kontrola po podmianie ponawia do 6 razy co 10 s i podaje kod odpowiedzi (wymagania bez zmian); strony zastępczej nadal nie przywracamy, komunikat mówi dlaczego i jak wrócić (rekordy A).
  - (5) Wgrane wydanie zostaje; ponownej publikacji nie wykonujemy. Zmiana rekordów A i certyfikat – po decyzji właściciela.
- **Uzasadnienie:** Zapis incydentu i poprawek przed przełączeniem DNS.
- **Źródło:** rozmowa właściciela z 2026-12-18 (awaria pierwszego wdrożenia – diagnostyka i naprawa)
- **Status:** Zatwierdzona

### D-338 – Zamknięcie publikacji: wynik próby końcowej i data uruchomienia
- **Data:** 2026-12-19
- **Obszar:** publikacja / utrzymanie
- **Opis:**
  - (1) Próba formularza ze strony (19.12, 08:43 według Gmaila): doręczona w 7 s z `formularz@kasiadent.pl` na `kontakt@kasiadent.pl`; SPF PASS (185.110.48.173), DKIM PASS (`kasiadent.pl`), DMARC PASS.
  - (2) Data uruchomienia: **2026-12-18** (wgranie ok. 18:46, rekordy A ok. 19:15, certyfikat `www` ok. 19:30; nazwy bez `www` dodane automatycznie, potwierdzone 19.12).
  - (3) `datePublished` sześciu artykułów na stronie = 2026-12-18, zgodnie z D-331 i D-335; źródła w `content/` bez zmian.
  - (4) Zgoda na scalenie PR #84. Etap budowy i publikacji zamknięty; dalej utrzymanie i aktualizacje według `docs/UTRZYMANIE.md`.
  - (5) Zmiany, wysyłki, usuwanie i kolejne publikacje nadal wymagają zgody właściciela.
- **Uzasadnienie:** Formalne zamknięcie etapu.
- **Źródło:** rozmowa właściciela z 2026-12-19 (zakończenie publikacji produkcyjnej)
- **Status:** Zatwierdzona

### D-339 – Kopie zapasowe bez szyfrowania i porządkowanie źródeł witryny
- **Data:** 2026-12-19
- **Obszar:** utrzymanie / architektura
- **Opis:**
  - (1) Druga kopia projektu na dysku zewnętrznym uznana za poprawną; pierwsza na razie zostaje.
  - (2) Rezygnacja z szyfrowania kopii i instalacji VeraCrypt.
  - (3) Zatwierdzone: obraz udostępniania w źródłach witryny; zmiana nazwy `kasiadent-prototypy` na `kasiadent-zrodla-witryny`; wcześniejsze wpisy zachowują starą nazwę.
  - (4) Generator i źródła mają zostać przygotowane do osobnego **prywatnego** repozytorium, po kontroli poufności, sekretów, zbędnych plików i licencji; utworzenie i wysłanie dopiero po akceptacji.
  - (5) Bez usuwania `_do-usuniecia-*`, bez zmian w Nortonie, produkcji, DNS, SSL i poczcie.
- **Uzasadnienie:** Odtwarzalność i porządek w źródłach.
- **Źródło:** rozmowa właściciela z 2026-12-19 (P4.1)
- **Status:** Zatwierdzona

### D-340 – Zakres dostępu, prywatne repozytorium źródeł i zamknięcie porządkowania (P4.1)
- **Data:** 2026-12-19
- **Obszar:** bezpieczeństwo / utrzymanie
- **Opis:**
  - (1) Uprawnienia Claude dotyczą wyłącznie projektu strony; na dysku zewnętrznym tylko zatwierdzone katalogi kopii projektu. Ograniczenie zapisane w `CLAUDE.md` (punkt 12).
  - (2) Zgoda na scalenie PR #88.
  - (3) Zatwierdzone utworzenie prywatnego repozytorium `jdostatni/kasiadent-zrodla` ze ścisłą listą dozwolonych plików; pierwsze wysłanie dopiero po akceptacji listy i kontroli.
  - (4) Po akceptacji: nowa kopia projektu do nowego katalogu, z kryterium zero różnic.
  - (5) Trwałe usuwanie plików wymaga osobnej zgody.
- **Uzasadnienie:** Uporządkowany i odtwarzalny projekt.
- **Źródło:** rozmowa właściciela z 2026-12-19 (P4.1 – zakończenie porządkowania)
- **Status:** Zatwierdzona

### D-341 – Pierwsze wysłanie źródeł i trzecia kopia projektu
- **Data:** 2026-12-20
- **Obszar:** utrzymanie
- **Opis:**
  - (1) Zatwierdzone pierwsze wysłanie 375 przygotowanych plików do prywatnego `jdostatni/kasiadent-zrodla`, po potwierdzeniu prywatności i kontroli listy.
  - (2) Zatwierdzona trzecia kopia projektu w nowym katalogu, sprawdzana spisem źródła sprzed kopiowania; zero różnic.
  - (3) Wyniki dopisać do PR #89; scalenie po końcowej kontroli właściciela. Bez usuwania `_do-usuniecia-*` i wcześniejszych kopii.
- **Uzasadnienie:** Zamknięcie P4.1.
- **Źródło:** rozmowa właściciela z 2026-12-20
- **Status:** Zatwierdzona

### D-342 – Uzupełnienie trzeciej kopii i rytm kolejnych kopii
- **Data:** 2026-12-20
- **Obszar:** utrzymanie
- **Opis:**
  - (1) Zatwierdzone dogranie dokładnie 8 brakujących plików metadanych Git do trzeciej kopii, bez nadpisywania, po porównaniu ze spisem, i ponowna kontrola całej kopii.
  - (2) Poprawka wykluczania folderów roboczych (tylko najwyższy poziom) z testem regresyjnym.
  - (3) Kolejnych plików nie kopiuje się na bieżąco; następna kopia za ok. tydzień (ok. 2026-12-27).
  - (4) PR #89 bez scalenia do kontroli właściciela; bez usuwania plików.
- **Uzasadnienie:** Kompletna kopia i ograniczenie częstotliwości zapisów na dysk zewnętrzny.
- **Źródło:** rozmowa właściciela z 2026-12-20
- **Status:** Zatwierdzona

### D-343 – Metadane SEO (P4.3, pakiet A) i uzupełnienia strony Kontakt (pakiet B)
- **Data:** 2026-12-20
- **Obszar:** treści / SEO
- **Opis:**
  - (1) Zatwierdzone nowe metadane (`metaTitle`/`metaDescription`) w `content/`: strona główna PL (opis) i EN (tytuł, opis), stomatologia dziecięca PL (opis), profilaktyka PL i EN (tytuł, opis), protetyka EN (tytuł), Kontakt PL i EN (opis). Zastępują dotychczasowe wartości zatwierdzone w trybie D-154 tylko dla tych pól.
  - (2) Zatwierdzone określenie gabinetu jako prywatnego w metadanych.
  - (3) Strona Kontakt PL i EN: blok „Rejestracja telefoniczna: Poniedziałek–piątek: 9:00–19:00” / „Phone bookings: Monday–Friday: 9:00 am–7:00 pm” oraz wiersz „Języki: polski, angielski” / „Languages: Polish, English”, istniejącymi stylami karty kontaktowej. Godziny przyjęć i dane strukturalne `Dentist` bez zmian; rejestracja telefoniczna jest informacją odrębną od godzin przyjęć.
  - (4) Zatwierdzona kontrolowana aktualizacja zablokowanych źródeł strony głównej PL (D-259) i Kontaktu PL (D-154): kopie archiwalne, testy, nowe sumy kontrolne po pozytywnych testach.
  - (5) Wstrzymane: informacja o dojeździe z Rumi i Wejherowa (K7). Bez zmian treści medycznych, cennika, formularza i zabezpieczeń; D-303 bez zmian.
  - (6) Dwa PR: publiczne `jdostatni/kasiadent` i prywatne `jdostatni/kasiadent-zrodla`. Scalenie i publikacja wymagają osobnej zgody.
- **Uzasadnienie:** Audyt P4.3 (lokalne SEO, pacjenci anglojęzyczni), plan wykonania `09-plan-wykonania-A-B.md`.
- **Źródło:** rozmowa właściciela z 2026-12-20 (akceptacja planu wykonania pakietów A i B)
- **Status:** Zatwierdzona

### D-344 – Niezależny monitoring strony (P4.2)
- **Data:** 2026-12-20
- **Obszar:** monitoring / utrzymanie
- **Opis:**
  - (1) Monitoring działa w GitHub Actions w osobnym **prywatnym** repozytorium `jdostatni/kasiadent-monitoring`; nadzór nad nim: Healthchecks.io (plan darmowy). Koszt 0 zł; bez płatnych usług.
  - (2) Codziennie: strona główna PL, `sitemap.xml`, `robots.txt`. Co 7 dni: pozostałe publiczne strony PL i EN, certyfikaty, przekierowania, DNS, zgodność sitemapy. Co 14 dni: formularz w wariancie A, bez wysyłania wiadomości.
  - (3) Błąd potwierdzają dwie dodatkowe próby co 5 minut. Powiadomienia i raport miesięczny: GitHub Issues e-mailem na Gmail, bez powtórek dla trwającej awarii. Bez SMTP Hostido i formularza.
  - (4) Bez zmian na stronie, w DNS, SSL, poczcie, cronie i konfiguracji Hostido. Zapory hostingu nie obchodzimy.
  - (5) Po wdrożeniu 14 dni obserwacji (21.12.2026 – 3.01.2027).
- **Uzasadnienie:** realizacja D-019; monitoring niezależny od komputera właściciela i sesji AI.
- **Źródło:** rozmowa właściciela z 2026-12-20 (akceptacja architektury P4.2 z warunkami).
- **Status:** Zatwierdzona

### D-345 – Pełna etykieta rejestracji telefonicznej na stronie Kontakt PL (poprawka CSS)
- **Data:** 2026-12-27
- **Obszar:** wygląd / treści (Kontakt PL)
- **Opis:**
  - (1) Zachowujemy pełną etykietę „Poniedziałek–piątek:” w bloku rejestracji telefonicznej.
  - (2) Dopuszczamy klasę `kd-godziny-rejestracja` i regułę CSS zwiększającą szerokość kolumny dnia wyłącznie w bloku rejestracji Kontakt PL z 9,5 rem do 10,5 rem.
  - (3) Akceptujemy wynikające z tego przesunięcie godziny rejestracji o 16 px względem godzin przyjęć.
  - (4) Wersja EN, pozostałe elementy strony, metadane i dane strukturalne pozostają bez zmian.
  - (5) Zachowujemy archiwalne kopie plików i aktualne sumy kontrolne blokad (kontrolowana aktualizacja D-154 `podstrony/kontakt.html` i `podstrony/assets/css/kontakt.css`, kasiadent-zrodla#2).
  - (6) D-343 pozostaje bez zmian jako decyzja historyczna.
- **Uzasadnienie:** Etykieta łamała się w dwie linie przy kolumnie 9,5 rem; wybrany wariant 2 (poprawka CSS) zamiast skrócenia tekstu.
- **Źródło:** rozmowa właściciela z 2026-12-27
- **Status:** Zatwierdzona

### D-346 – Profile Facebook i Instagram na stronie
- **Data:** 2026-12-27
- **Obszar:** funkcjonalność / SEO / prywatność
- **Opis:**
  - (1) Zatwierdzone adresy profili: `https://www.facebook.com/drkasiadent` i `https://www.instagram.com/drkasiadent/`.
  - (2) Ikony obu profili w stopce wszystkich stron PL i EN, w istniejącej stylistyce, dostępne i z czytelnymi etykietami. Ostateczny wygląd wymaga osobnej akceptacji po podglądzie desktop i mobile.
  - (3) Właściwość `sameAs` z tymi adresami w danych strukturalnych `Dentist` (uzupełnia D-283).
  - (4) Bez Meta Pixel, zewnętrznych skryptów Meta, osadzonych postów i dodatkowych mechanizmów śledzących.
  - (5) Zmiany polityki prywatności PL i EN dopiero po akceptacji brzmienia przez właściciela.
  - (6) Scalenie i publikacja wymagają osobnej zgody.
- **Uzasadnienie:** Połączenie strony z profilami firmowymi gabinetu bez śledzenia użytkowników.
- **Źródło:** zlecenie właściciela z 2026-12-27; opis: `docs/PROFILE_SPOLECZNOSCIOWE.md`
- **Status:** Zatwierdzona

### D-347 – Wariant stopki, wizytówka Google, kierunek polityki prywatności i poprawka przy 320 px
- **Data:** 2026-12-28
- **Obszar:** wygląd / SEO / prywatność / utrzymanie
- **Opis:**
  - (1) Zaakceptowany wariant A stopki (ikony pod opisem gabinetu), ikony Facebooka i Instagrama, `sameAs` oraz brak skryptów i mechanizmów śledzących Meta (D-346).
  - (2) Zlecona trzecia ikona: wizytówka Google (`https://maps.app.goo.gl/Csd8QziQhVbjAZY76`). Kolejność: Facebook, Instagram, Google; identyczne rozmiary, odstępy, obramowanie i monochromatyczna kolorystyka; etykiety „Wizytówka Google” i „Google Business Profile”. Adres także w `sameAs`, jeżeli weryfikacja to potwierdzi; `hasMap` bez zmian. Bez skryptów i zasobów Google na potrzeby ikony. Podgląd wymaga akceptacji.
  - (3) Zaakceptowany kierunek zmian polityki prywatności PL i EN oraz okres 180 dni z comiesięcznym przeglądem dla korespondencji organizacyjnej, także w mediach społecznościowych. Końcowe brzmienie wymaga osobnej akceptacji.
  - (4) Zaakceptowana naprawa poziomego przewijania polityki PL i EN przy 320 px.
  - (5) Comiesięczny przegląd Messengera i Instagrama w `docs/UTRZYMANIE.md`.
  - (6) Bez scalania i publikacji do osobnej zgody.
- **Uzasadnienie:** Odbiór propozycji z `docs/PROFILE_SPOLECZNOSCIOWE.md` z uzupełnieniami.
- **Źródło:** rozmowa właściciela z 2026-12-28
- **Status:** Zatwierdzona

### D-348 – Akceptacja stopki z trzema ikonami i końcowej treści polityki prywatności
- **Data:** 2026-12-28
- **Obszar:** wygląd / SEO / prywatność
- **Opis:**
  - (1) Zaakceptowany końcowy wygląd wariantu A z ikonami Facebook, Instagram i Google, zmiany `sameAs` (także adres wizytówki Google) oraz poprawka przewijania polityki prywatności przy 320 px.
  - (2) Z polityki PL i EN usunięto terminy 90 + 90 dni dotyczące usuwania treści przez Meta. Pozostaje informacja, że usunięcie rozmowy ze skrzynki gabinetu nie oznacza trwałego usunięcia danych z systemów Meta, a okresy dalszego przechowywania określa Meta zgodnie ze swoją polityką prywatności.
  - (3) Pozostałe brzmienie zaakceptowane, z zastrzeżeniem potwierdzenia praktycznej możliwości usuwania rozmów z Messengera i Instagrama.
  - (4) Bez automatycznego scalenia i publikacji.
- **Uzasadnienie:** Zamknięcie odbioru zakresu D-346 i D-347.
- **Źródło:** rozmowa właściciela z 2026-12-28
- **Status:** Zatwierdzona

### D-349 – Potwierdzenie usuwania wiadomości i spełnienie warunku akceptacji polityki prywatności
- **Data:** 2026-12-28
- **Obszar:** prywatność / utrzymanie
- **Opis:**
  - (1) Właściciel potwierdził praktyczną możliwość trwałego usuwania wiadomości ze skrzynki gabinetu na Facebooku i Instagramie. Warunek z D-348 pkt 3 dotyczący retencji 180 dni jest spełniony.
  - (2) Comiesięczny przegląd korespondencji pozostaje.
  - (3) PR kasiadent #93 i kasiadent-zrodla #3 przygotowane do końcowego odbioru i scalenia. Publikacja produkcyjna wymaga osobnej zgody.
- **Uzasadnienie:** Zamknięcie zastrzeżenia do końcowej treści polityki.
- **Źródło:** rozmowa właściciela z 2026-12-28
- **Status:** Zatwierdzona

### D-350 – Oficjalna wizytówka Google jako cel lokalizacji gabinetu
- **Data:** 2026-12-28
- **Obszar:** funkcjonalność / mapa / dane strukturalne
- **Opis:**
  - (1) Oficjalna wizytówka Google „dr KASIA DENT” (`https://maps.app.goo.gl/Csd8QziQhVbjAZY76`) jest celem osadzonej mapy, odnośników „Google Maps” (Kontakt i Pierwsza wizyta), przycisków „Wyznacz trasę” / „Get directions” i `hasMap`, w wersjach PL i EN.
  - (2) Właściciel poprawił pinezkę wizytówki na wejście do gabinetu (Osadnicza 3/B33) i uznał położenie 54.595177, 18.360979 za prawidłowe.
  - (3) Karta wizytówki na mapie może pokazywać nazwę, adres, a w przyszłości oceny i opinie; o jej treści decyduje Google.
  - (4) Wygląd, wymiary (500 / 420 / 360 px) i sposób ładowania mapy bez zmian; zmiany pakietu 1 zachowane.
  - (5) Zastępuje D-305 w całości oraz D-304 pkt 3 w zakresie punktu, celu trasy i odnośnika. Zmienia D-283 w zakresie adresu `hasMap` i D-347 pkt 2 w zakresie „`hasMap` bez zmian”.
  - (6) Bez scalania i publikacji produkcyjnej. Zakończenie D-303 (pakiet 3) jest osobnym zadaniem.
- **Uzasadnienie:** Dotychczasowy cel trasy (same współrzędne) Google opisywał adresem „Osadnicza 5/L21”; wizytówka daje nazwę i właściwy adres.
- **Źródło:** rozmowa właściciela z 2026-12-28
- **Status:** Zatwierdzona; wstrzymanie z D-353 zakończone przez D-356, która zastępuje adres odnośnika z pkt 1

### D-351 – Zakończenie trybu „Wykluczenie nazwiska”
- **Data:** 2026-12-28
- **Obszar:** treści / SEO / prywatność / utrzymanie
- **Opis:**
  - (1) Tryb z D-303 zostaje zakończony na stałe. Przywracane są pełne podstrony O mnie PL i EN (biogramy, fotografie, galeria, metadane), indeksowanie, canonical, hreflang, Open Graph i obie pozycje w sitemapie, z zachowaniem pakietów 1 i 2.
  - (2) Właściciel potwierdził zgody wszystkich osób widocznych na zdjęciach na publiczne udostępnienie, również pacjentów na zdjęciach 29 i 35.
  - (3) Kontakt PL i EN podaje imię i nazwisko lekarza oraz nazwę praktyki z dotychczas zatwierdzonych danych. NIP i REGON pozostają w polityce prywatności.
  - (4) Bez numeru PWZ, izby lekarskiej, numeru księgi RPWDL i organu rejestrowego oraz bez rozbudowanego bloku danych rejestrowych. Ewentualny obowiązek ich publikacji podlega odrębnej weryfikacji prawnej.
  - (5) Dane strukturalne lekarza: imię i nazwisko, zawód, języki, portret, powiązanie z gabinetem; NIP przy gabinecie (podmiot prowadzący praktykę).
  - (6) Akapit polityki o opiniach Google wymaga odrębnej akceptacji brzmienia i nie jest częścią tego wpisu.
  - (7) Budowa i publikacja odrzucają wydanie bez pełnych stron O mnie; wycofanie do wcześniej zapisanej wersji pozostaje możliwe.
  - (8) Jedno wspólne wydanie produkcyjne pakietów 1–3; po testach i akceptacji bez czekania do 2027-01-03. Merge i publikacja wymagają osobnej zgody.
  - (9) Zastępuje D-303 w całości; zamyka warunek zgód z D-201, D-236, D-252 i rozszerza D-255 na publiczną witrynę. Zmienia D-283 w zakresie `Person`, `taxID` i powiązania z lekarzem. Wzmianki o trybie w D-314, D-319, D-335 i D-343 są historyczne.
- **Uzasadnienie:** Decyzje właściciela R3–R7 i zakres pakietu 3.
- **Źródło:** rozmowa właściciela z 2026-12-28
- **Status:** Zatwierdzona; punkty 3, 5 i 9 (w części o `Person` i `taxID`) oraz punkt 6 zastąpione przez D-352

### D-352 – Zawężenie zakresu zakończenia trybu „Wykluczenie nazwiska”
- **Data:** 2026-12-28
- **Obszar:** treści / SEO / prywatność / utrzymanie
- **Opis:**
  - (1) Pakiet 3 obejmuje wyłącznie zakończenie trybu D-303 i przywrócenie wcześniej zaakceptowanych treści ukrytych przez ten tryb. Imię i nazwisko lekarza wraca tylko tam, gdzie było wcześniej zatwierdzone.
  - (2) Zastępuje D-351 pkt 3: Kontakt PL i EN bez dodatkowych wierszy z nazwą praktyki i lekarzem; treść i wygląd jak w pakiecie 2.
  - (3) Zastępuje D-351 pkt 5 i pkt 9 w części o D-283: bez `Person`, `founder` i `taxID`; dane strukturalne jak w pakiecie 2.
  - (4) Bez NIP, REGON, PWZ i innych danych rejestrowych w nowych miejscach. Polityka prywatności PL i EN bez zmian względem pakietu 1.
  - (5) Zastępuje D-351 pkt 6: akapit o opiniach Google (R7) nie jest dodawany; pozostaje do odrębnej weryfikacji prawnej.
  - (6) Zakończenie D-303 i strażnik kompletności stron O mnie pozostają; strażnik odrzuca także wydanie bez całego katalogu `en`. Wycofanie pozostaje możliwe.
  - (7) Odpowiadając na opinie Google, nie ujawnia się danych medycznych i nie potwierdza publicznie, że dana osoba była leczona.
  - (8) PR monitoringu pozostaje niescalony do udanej publikacji i potwierdzenia sitemapy z 34 adresami. Scalanie, publikacja i zmiany w `/test/` wymagają osobnej zgody.
- **Uzasadnienie:** Końcowa korekta zakresu pakietu 3 przez właściciela.
- **Źródło:** rozmowa właściciela z 2026-12-28
- **Status:** Zatwierdzona

### D-353 – Publikacja pakietów 1 i 3, czasowe wstrzymanie pakietu 2
- **Data:** 2026-12-28
- **Obszar:** publikacja / mapa / zakres wydania
- **Opis:**
  - (1) Publikowane mają być pakiety 1 (D-346–D-349) i 3 (D-351, D-352), dzisiaj, po testach i końcowej akceptacji właściciela, bez czekania do 2027-01-03.
  - (2) Pakiet 2 (D-350) jest czasowo wyłączony z wydania z powodu synchronizacji wizytówki Google. Osadzona mapa, cel „Wyznacz trasę”, odnośniki Google Maps w Kontakcie i Pierwszej wizycie PL i EN oraz `hasMap` pozostają dokładnie jak na obecnej produkcji. Przybliżenie mapy nie jest zwiększane.
  - (3) Ikona Google w stopce i odnośnik wizytówki w `sameAs` z pakietu 1 pozostają.
  - (4) Zmiany pakietu 2 są wycofane nowymi commitami, bez przepisywania historii; praca pozostaje w historii i gałęziach do przywrócenia.
  - (5) Pakiet 2, w tym przybliżenie i ewentualny nowy link do wizytówki, wróci jako osobne zadanie po potwierdzeniu synchronizacji.
  - (6) Scalenie i publikacja wymagają końcowej zgody właściciela. Bez zmian formularza, poczty, DNS i `/test/`.
- **Uzasadnienie:** Synchronizacja po stronie Google nie ma wstrzymywać pozostałych zmian.
- **Źródło:** rozmowa właściciela z 2026-12-28
- **Status:** Zatwierdzona

### D-354 – Hostido produkcja: publikacja
- **Data:** 2026-12-28
- **Obszar:** publikacja
- **Opis:**
  - (1) Zgoda na publikację końcowego wydania pakietów 1 i 3 (D-352, D-353) w `public_html` domeny `kasiadent.pl` na Hostido, z kopią poprzedniej zawartości i możliwością wycofania. Manifest SHA-256 `e263403d798da4fbb7dfdf03e4935b0868e4e14b4fca3ca4c115854f80f9d454`.
  - (2) Zgoda na scalenie `kasiadent-zrodla` PR #5, potem `kasiadent` PR #95.
  - (3) PR monitoringu #3 pozostaje niescalony do potwierdzenia poprawnej publikacji. Pakiet 2 pozostaje wstrzymany.
  - (4) Po publikacji: kontrola produkcyjna, raport i aktualizacja dokumentacji.
- **Uzasadnienie:** Końcowa akceptacja wydania.
- **Źródło:** rozmowa właściciela z 2026-12-28
- **Status:** Zatwierdzona

### D-355 – Publikacja pakietów 1 i 3: odbiór i zamknięcie
- **Data:** 2026-12-28
- **Obszar:** publikacja / utrzymanie
- **Opis:**
  - (1) Właściciel opublikował wydanie z D-354 2026-12-28 ok. 19:42 (manifest `e263403d798da4fbb7dfdf03e4935b0868e4e14b4fca3ca4c115854f80f9d454`; `kasiadent` 37602ec, `kasiadent-zrodla` 5c01bb7).
  - (2) Kopia poprzedniego wydania: `prod-poprzednie-20261228-194227-1221339` w `~/wydania`. Autoryzacja publikacji usunięta.
  - (3) Kontrole: pliki na serwerze zgodne z wydaniem; 135 plików zgodnych przez HTTPS; 40 kontroli adresów i 16 przekierowań bez różnic; 7 stron w przeglądarce przy 1440 i 390 px bez uwag; sitemapa 34 adresy.
  - (4) Właściciel zaakceptował publikację i wynik kontroli. Monitoring (`kasiadent-monitoring` PR #3, ffb2b8a) scalony; pełne uruchomienie 28.12 zakończone powodzeniem, sitemapa zgodna (34 adresy).
  - (5) Lokalny plan pakietów 2 i 3 i sześć obrazów trafiły przez pomyłkę na gałąź `docs/publikacja-20261228` (PR #96, niescalony). Gałąź usunięta; przegląd nie wykazał haseł, kluczy, danych pacjentów ani metadanych w obrazach. Historii nie przepisywano: commit 7d34cea pozostaje dostępny przez PR #96. Pliki zachowane lokalnie.
  - (6) Pakiety 1 i 3 zamknięte. Otwarte: pakiet 2 wstrzymany do potwierdzenia synchronizacji wizytówki Google (D-353).
- **Uzasadnienie:** Zamknięcie pakietów 1 i 3.
- **Źródło:** rozmowa właściciela z 2026-12-28; dziennik sesja-publikacja-20261228-194213.txt
- **Status:** Zatwierdzona

### D-356 – Wznowienie pakietu 2: nowy odnośnik, przybliżenie i sterowanie mapą
- **Data:** 2026-12-29
- **Obszar:** funkcjonalność / mapa / dane strukturalne
- **Opis:**
  - (1) Właściciel potwierdził aktualizację wizytówki Google: 54.5951767, 18.3609789 (przy wschodniej ścianie budynku), Place ID `ChIJ18oj5Jq7_UYRNTClejzzyik`. Wznawia D-350 i kończy wstrzymanie pakietu 2 z D-353 pkt 2 i 5.
  - (2) Odnośnik wizytówki: `https://maps.app.goo.gl/8yiQ3aqN8kJ4ZjHu9` – w odnośnikach „Google Maps” (Kontakt, Pierwsza wizyta, PL i EN), ikonie Google w stopce, `sameAs` i `hasMap`. Zastępuje `…Csd8QziQhVbjAZY76` z D-347 i D-350.
  - (3) Przybliżenie: komputer i tablet 17, telefon w pionie 16; jedna ramka, bez dodatkowego JavaScriptu.
  - (4) Właściciel chce widocznych przycisków „+” i „−”, preferując natywne przyciski Google; zmiana rozwiązania wymaga wcześniejszej informacji.
  - (5) Rozmiary mapy, układ, sposób ładowania i zmiany pakietów 1 i 3 bez zmian.
  - (6) Bez scalania i publikacji przed końcową akceptacją właściciela.
- **Uzasadnienie:** Wizytówka została zsynchronizowana.
- **Źródło:** rozmowa właściciela z 2026-12-29
- **Status:** Zatwierdzona

### D-357 – Hostido produkcja: publikacja
- **Data:** 2026-12-29
- **Obszar:** publikacja
- **Opis:**
  - (1) Właściciel zaakceptował rozwiązanie pakietu 2 i wyniki testów; wycofał wymaganie stale widocznych przycisków „+” i „−” z D-356 pkt 4 – zostają natywne kontrolki Google.
  - (2) Zgoda na scalenie `kasiadent-zrodla` PR #6, potem `kasiadent` PR #99, budowę z `main` i publikację wydania w `public_html` domeny `kasiadent.pl`, z kopią poprzedniej zawartości. Publikację uruchamia właściciel. Manifest SHA-256 `8d8fe44e8d69889ee805148f5156d1d20b54ffabe91cb8b062809efe890664fb`.
- **Uzasadnienie:** Publikacja pakietu 2.
- **Źródło:** rozmowa właściciela z 2026-12-29
- **Status:** Zatwierdzona

### D-358 – Publikacja pakietu 2: wynik kontroli
- **Data:** 2026-12-29
- **Obszar:** publikacja / utrzymanie
- **Opis:**
  - (1) Właściciel opublikował wydanie z D-357 (manifest `8d8fe44e8d69889ee805148f5156d1d20b54ffabe91cb8b062809efe890664fb`; `kasiadent` 1083ca8, `kasiadent-zrodla` a394692).
  - (2) Kopia poprzedniego wydania: `prod-poprzednie-20261229-205704-2076941` w `~/wydania`. Autoryzacja publikacji usunięta.
  - (3) Kontrole zmienionych elementów: pliki na serwerze zgodne z wydaniem; 135 plików zgodnych przez HTTPS; Kontakt, Pierwsza wizyta (PL, EN) i strona główna przy 1440 i 390 px bez uwag; przybliżenie 17 i 16; sitemapa 34 adresy.
  - (4) Właściciel zaakceptował publikację i wynik kontroli 29.12.2026. Pakiet 2 zamknięty.
- **Uzasadnienie:** Udokumentowanie publikacji.
- **Źródło:** dziennik sesja-publikacja-20261229-205651.txt
- **Status:** Zatwierdzona

### D-359 – Hostido produkcja: publikacja
- **Data:** 2026-12-29
- **Obszar:** treści / publikacja
- **Opis:**
  - (0) Publikacja biogramu O mnie PL i EN.
  - (1) Właściciel zaakceptował treść polską, tłumaczenie angielskie, pozostawienie meta description bez zmian oraz wyniki testów. Zmienia się wyłącznie pierwsza część biogramu (trzy akapity) na stronach O mnie PL i EN.
  - (2) Zgoda na publikację wydania z manifestem SHA-256 `668f021fcd903ba5aff2e1d803ee97919e53eec746b2b154166b7aec5f369454`, po scaleniu `kasiadent-zrodla` #7 i `kasiadent` #101.
  - (3) Publikację uruchamia właściciel. Po publikacji: kontrola zgodności plików i obu stron O mnie (komputer i telefon), bez pełnej regresji.
- **Uzasadnienie:** Aktualizacja informacji o doświadczeniu zawodowym.
- **Źródło:** polecenia właściciela z 29.12.2026
- **Status:** Zatwierdzona

### D-360 – Publikacja biogramu O mnie: wynik kontroli
- **Data:** 2026-12-29
- **Obszar:** treści / publikacja
- **Opis:**
  - (1) Właściciel opublikował wydanie z D-359 (manifest `668f021fcd903ba5aff2e1d803ee97919e53eec746b2b154166b7aec5f369454`; `kasiadent` b9bdc6d, `kasiadent-zrodla` 3cf4f69).
  - (2) Kopia poprzedniego wydania: `prod-poprzednie-20261229-213747-2166747` w `~/wydania`. Autoryzacja publikacji usunięta.
  - (3) Kontrole: pliki na serwerze zgodne z wydaniem; 135 plików zgodnych przez HTTPS; O mnie PL i EN przy 1440 i 390 px bez uwag (trzy akapity, sześć odnośników, galeria, obrazy, brak błędów).
  - (4) W dzienniku tej publikacji autoryzacja korzystała z wpisu D-357, ponieważ nagłówek D-359 miał dopisek nierozpoznawany przez skrypt; nagłówek poprawiono bez zmiany treści decyzji.
- **Uzasadnienie:** Udokumentowanie publikacji i zamknięcie zadania.
- **Źródło:** dziennik sesja-publikacja-20261229-213734.txt; polecenie właściciela z 29.12.2026
- **Status:** Zatwierdzona

### D-361 – Hostido produkcja: publikacja
- **Data:** 2026-12-29
- **Obszar:** cennik / publikacja
- **Opis:**
  - (1) Właściciel zaakceptował końcową wersję cennika PL i EN (37 pozycji, w tym usunięcie zęba mlecznego 270 i 300 zł bez dopisków i przypisu o znieczuleniu; pozycja „Znieczulenie miejscowe” ukryta).
  - (2) Zgoda na publikację wydania z manifestem SHA-256 `6925edf947e7ff49ffce2e6a1d74a0b4903d0f6260a74fbde76d59fac781d744`, po scaleniu `kasiadent-zrodla` #8 i `kasiadent` #104.
  - (3) Publikację uruchamia właściciel. Po publikacji: kontrola obu cenników i zgodności plików, bez pełnej regresji.
- **Uzasadnienie:** Aktualizacja cen.
- **Źródło:** polecenia właściciela z 29.12.2026
- **Status:** Zatwierdzona

### D-362 – Publikacja cennika: wynik kontroli
- **Data:** 2026-12-29
- **Obszar:** cennik / publikacja
- **Opis:**
  - (1) Właściciel opublikował wydanie z D-361 (manifest `6925edf947e7ff49ffce2e6a1d74a0b4903d0f6260a74fbde76d59fac781d744`; `kasiadent` 5765be3, `kasiadent-zrodla` 3fab2dd).
  - (2) Kopia poprzedniego wydania: `prod-poprzednie-20261229-221703-2321648` w `~/wydania`. Autoryzacja publikacji usunięta.
  - (3) Kontrole: pliki na serwerze zgodne z wydaniem; 135 plików zgodnych przez HTTPS; Cennik i Pricing przy 1440 i 390 px: 37 pozycji zgodnych z zaakceptowanymi, bez przypisu o znieczuleniu, bez przewijania poziomego i błędów.
  - (4) Zadanie aktualizacji cennika zamknięte. Otwarte jako osobne zadanie: nieaktualne generatory stron EN i O mnie.
- **Uzasadnienie:** Udokumentowanie publikacji i zamknięcie zadania.
- **Źródło:** dziennik sesja-publikacja-20261229-221647.txt; polecenie właściciela z 29.12.2026
- **Status:** Zatwierdzona

### D-363 – Generatory i blokady stron źródłowych: wdrożenie i zamknięcie zadania
- **Data:** 2026-12-30
- **Obszar:** generatory / źródła / budowa wydania
- **Opis:**
  - (1) Właściciel zaakceptował oba etapy naprawy. Etap 1: `kasiadent-zrodla` #9 i `kasiadent` #106; etap 2: `kasiadent-zrodla` #10 i `kasiadent` #107.
  - (2) Generatory odtwarzają 33 strony źródłowe bajt w bajt. Strona główna PL i Kontakt PL są utrzymywane ręcznie; stary generator Kontaktu PL jest wycofany.
  - (3) Wszystkie 35 stron źródłowych ma blokadę SHA-256; budowa odrzuca wydanie przy niezgodnej sumie lub braku blokady. Blokadę zmienia się po akceptacji właściciela narzędziem `aktualizuj-blokady.py` (`docs/SRODOWISKO_BUDOWY.md`).
  - (4) Kontrola po scaleniu (`kasiadent` 0d562c0, `kasiadent-zrodla` 4f3f2fe): 33 z 33 stron zgodnych, 35 blokad aktywnych, wydanie z obu gałęzi `main` o sumie `6925edf947e7ff49ffce2e6a1d74a0b4903d0f6260a74fbde76d59fac781d744`, 135 plików zgodnych z produkcją przez HTTPS. Bez ponownej publikacji.
  - (5) Poza zakresem blokad: strony 404, polityka prywatności PL tworzona przy budowie oraz część arkuszy, skryptów i obrazów. Zadanie zamknięte.
- **Uzasadnienie:** Powtarzalna budowa witryny i ochrona zatwierdzonych stron przed przypadkową zmianą.
- **Źródło:** polecenia właściciela z 30.12.2026
- **Status:** Zatwierdzona
