/* KONTAKT PL – moduł wysyłki formularza do backendu PHP (P3.5; backend: backend/public/kontakt-wyslij.php, kontakt-znacznik.php).
   STATUS: lokalna integracja, NIEWDROŻONY; nie jest podłączony do aktywnej witryny ani do /test/.
   Rejestruje na formularzu funkcję form.kontaktWysylka(FormData) → Promise, której oczekuje zatwierdzony kontakt-formularz.js
   (spełniona = wiadomość przyjęta przez SMTP; odrzucona = każda inna sytuacja → zatwierdzony komunikat błędu). Moduł nie ma własnych
   tekstów dla użytkownika i nie zmienia wyglądu. Bez zmiennych globalnych, bez bibliotek, bez cookies i bez localStorage.
   Adresy endpointów podaje element <script> (atrybuty data-endpoint i data-znacznik) – bez zmian w kodzie przy zmianie hostingu.
   Znacznik czasu (D-263): pobierany przy ładowaniu strony, wysyłka nie wcześniej niż 3,2 s po jego pobraniu, odświeżany po 55 min
   (ważność 2 h – D-280) i po każdym niepowodzeniu. Pole pułapka „adres_www” (honeypot) jest dodawane do formularza przez moduł.
   Awaria modułu nie blokuje strony: bez modułu zatwierdzony skrypt formularza zawsze pokazuje komunikat błędu, nigdy sukces. */
(function () {
  "use strict";
  try {
    var skrypt = document.currentScript;
    var f = document.querySelector("form[data-kontakt-formularz]");
    if (!skrypt || !f || typeof fetch !== "function" || typeof URLSearchParams !== "function") return;
    var ENDPOINT = skrypt.getAttribute("data-endpoint");
    var ZNACZNIK = skrypt.getAttribute("data-znacznik");
    if (!ENDPOINT || !ZNACZNIK) return;

    var MIN_WIEK_MS = 3200;            /* serwer wymaga ≥ 3 s od wystawienia znacznika (D-263) */
    var MAX_WIEK_MS = 55 * 60 * 1000;  /* ważność znacznika 2 h (D-280) – odświeżamy z zapasem */
    var LIMIT_CZASU_MS = 20000;
    var POLA = ["imie", "email", "telefon", "wiadomosc"];
    var znacznik = null;
    var pobrano = 0;
    var trwa = null;

    var pulapka = document.createElement("div");
    pulapka.hidden = true;
    pulapka.setAttribute("aria-hidden", "true");
    var pole = document.createElement("input");
    pole.type = "text";
    pole.name = "adres_www";
    pole.tabIndex = -1;
    pole.autocomplete = "off";
    pulapka.appendChild(pole);
    f.appendChild(pulapka);

    function zadanie(url, opcje) {
      var ctrl = typeof AbortController === "function" ? new AbortController() : null;
      var czas = ctrl ? setTimeout(function () { ctrl.abort(); }, LIMIT_CZASU_MS) : null;
      opcje.credentials = "same-origin";
      opcje.cache = "no-store";
      opcje.redirect = "error";
      if (ctrl) opcje.signal = ctrl.signal;
      return fetch(url, opcje).then(function (r) { if (czas) clearTimeout(czas); return r; }, function (e) { if (czas) clearTimeout(czas); throw e; });
    }

    function pobierzZnacznik() {
      if (trwa) return trwa;
      trwa = zadanie(ZNACZNIK, { method: "GET", headers: { Accept: "application/json" } })
        .then(function (r) { if (!r.ok) throw new Error("znacznik"); return r.json(); })
        .then(function (j) {
          if (!j || j.ok !== true || typeof j.znacznik !== "string") throw new Error("znacznik");
          znacznik = j.znacznik;
          pobrano = Date.now();
          trwa = null;
        }, function (e) { trwa = null; znacznik = null; throw e; });
      return trwa;
    }

    function gotowyZnacznik() {
      var wiek = Date.now() - pobrano;
      var swiezy = znacznik !== null && wiek < MAX_WIEK_MS;
      var etap = swiezy ? Promise.resolve() : pobierzZnacznik();
      return etap.then(function () {
        var czekaj = MIN_WIEK_MS - (Date.now() - pobrano);
        return czekaj > 0 ? new Promise(function (ok) { setTimeout(ok, czekaj); }) : null;
      });
    }

    f.kontaktWysylka = function (dane) {
      return gotowyZnacznik().then(function () {
        var tresc = new URLSearchParams();
        POLA.forEach(function (n) { tresc.set(n, String(dane.get(n) == null ? "" : dane.get(n))); });
        tresc.set("adres_www", String(dane.get("adres_www") == null ? "" : dane.get("adres_www")));
        tresc.set("znacznik", znacznik);
        if (document.documentElement.lang === "en") tresc.set("jezyk", "en");   // wersja EN (D-300): oznaczenie w wiadomości do gabinetu
        return zadanie(ENDPOINT, {
          method: "POST",
          headers: { "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", Accept: "application/json" },
          body: tresc.toString()
        });
      }).then(function (r) {
        return r.json().then(function (j) { return { status: r.status, json: j }; }, function () { return { status: r.status, json: null }; });
      }).then(function (w) {
        if (w.status === 200 && w.json && w.json.ok === true) return;
        throw new Error("odrzucone");
      }).catch(function (e) {
        znacznik = null;                                   /* kolejna próba pobierze nowy znacznik */
        pobierzZnacznik().catch(function () { });
        throw e;
      });
    };

    pobierzZnacznik().catch(function () { });              /* wczesne pobranie: zapewnia wiek znacznika ≥ 3 s przy wysyłce */
  } catch (err) { /* awaria modułu nie blokuje strony – brak funkcji wysyłki = komunikat błędu */ }
})();
