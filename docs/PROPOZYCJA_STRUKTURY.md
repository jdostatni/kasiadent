# Struktura projektu – propozycja (19.12.2026, do akceptacji)

Nic z tego dokumentu nie zostało wykonane.

## Od czego zależy budowa poza repozytorium
| Zależność | Do czego |
|---|---|
| `kasiadent-podstrony-raport\narzedzia` (+ `index.html`, `assets`) | generator |
| `kasiadent-prototypy\{assets,d,hero,o-mnie-zdjecia,podstrony,shared}` | układ, style, czcionki, zdjęcia |
| `kasiadent-witryna\cennik-main-a0f008b\…\og-kasiadent.jpg` | **jedyna zależność od dawnego wydania** – obraz udostępniania |
| `kasiadent-narzedzia`: `venv-pillow`, `venv` (fontTools), `node`, `npm` (oxc-parser), `php-8.3.37…` | obrazy, czcionki, skrypty |

## Kroki
**A. Obraz udostępniania (mały, zalecany).** Skopiować do `kasiadent-prototypy\assets\img\og-kasiadent.jpg`, zmienić jedną linię `OG=` w `wydanie/prod/buduj-kandydata.sh`, sprawdzić sumę wydania. Wtedy `cennik-main-a0f008b` można odłożyć.

**B. Zmiana nazwy `kasiadent-prototypy` → `kasiadent-zrodla-witryny` (zalecana, razem z C).** Nazwa „prototypy” sugeruje dziś coś do usunięcia, a to źródła strony. Zakres: ok. 20 linii w 7 skryptach generatora oraz w `buduj-kandydata.sh` i dwóch testach formularza. Wzmianek w komentarzach CSS nie ruszać (zmieniłyby sumę wydania). Sprawdzian: identyczna suma i testy.

**C. Generator i źródła do prywatnego repozytorium GitHub (największy zysk).** Dziś istnieją tylko na jednym komputerze i nie mają historii zmian. Repozytorium strony jest publiczne, a źródła stron „O mnie” zawierają nazwisko ukryte trybem D-303 – dlatego osobne, prywatne. Wymaga decyzji właściciela i przeglądu, co do niego trafia.

Kolejność: kopia zewnętrzna → A → B i C razem.
