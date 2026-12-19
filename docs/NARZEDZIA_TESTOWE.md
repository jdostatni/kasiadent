# Narzędzia testowe – ponowna instalacja

**Zostały na miejscu** `node`, `npm`, `venv` – potrzebuje ich także budowa strony (parser skryptów, kompresja i podzbiory czcionek). 19.12.2026 odłożone do `_do-usuniecia-2026-12-19`: Apache, vnu, przeglądarki Playwright i archiwa instalacyjne. Dopóki folder istnieje: `python wydanie/porzadki.py przywroc C:\Kuguar\Strona\_do-usuniecia-2026-12-19 kasiadent-narzedzia/apache`.

Instalacja nowych narzędzi wymaga zgody właściciela (`CLAUDE.md`).

| Narzędzie | Wersja | Skąd | Dokąd (`kasiadent-narzedzia\`) |
|---|---|---|---|
| Node.js (ZIP x64) | 22.23.5 | nodejs.org/dist/v22.23.5 (sumy: `SHASUMS256.txt`) | `node\node-v22.23.5-win-x64` |
| playwright-core, axe-core, Lighthouse | 1.64.1, 4.14.1, 13.6.0 | npm | `npm` |
| Apache (testy `.htaccess`) | 2.4.71 Win64 VS18 | apachelounge.com | `apache\Apache24` |
| Nu Html Checker, pakiet Windows | 26.11.20 | github.com/validator/validator | `vnu-windows` |
| fonttools, brotli (podzbiory czcionek) | 4.65.0, 1.2.1 | PyPI | `venv` |

Testy formularza w przeglądarce (używają Edge z systemu). Po utracie `npm` skopiuj `wydanie\narzedzia-testowe\package.json` i `package-lock.json` do `kasiadent-narzedzia\npm`, potem:

```powershell
C:\Kuguar\Strona\kasiadent-narzedzia\node\node-v22.23.5-win-x64\npm.cmd ci --prefix C:\Kuguar\Strona\kasiadent-narzedzia\npm
```
```powershell
C:\Kuguar\Strona\kasiadent-narzedzia\node\node-v22.23.5-win-x64\node.exe C:\Kuguar\Strona\kasiadent\backend\tests\e2e\integracja-js.cjs
```

Drugi test: `integracja-js-en.cjs`. WebKit i Firefox (Playwright): `playwright-core install webkit firefox` ze zmienną `PLAYWRIGHT_BROWSERS_PATH`.
