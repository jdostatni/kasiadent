// Test integracji: zatwierdzony kontakt-formularz.js + moduł backend/klient/kontakt-wysylka.js + backend PHP (lokalny serwer, środowisko TEST)
// + atrapa SMTP na 127.0.0.1. Żadne żądanie nie wychodzi poza 127.0.0.1, nic nie jest wysyłane. Dane wyłącznie fikcyjne.
// Uruchomienie:  node backend/tests/e2e/integracja-js.cjs   (zmienne: KD_NARZEDZIA, KD_PROTOTYP, KD_PHP, KD_WYNIK)
// Pliki tymczasowe (konfiguracja testowa, baza, zrzuty) – katalog KD_WYNIK (domyślnie tests/tmp/e2e-<czas>), poza Git.
const fs = require("fs"), path = require("path"), net = require("net"), cp = require("child_process"), crypto = require("crypto");
const NARZ = process.env.KD_NARZEDZIA || "C:/Kuguar/Strona/kasiadent-narzedzia";
const PROTO = process.env.KD_PROTOTYP || "C:/Kuguar/Strona/kasiadent-prototypy";
const PHP = process.env.KD_PHP || NARZ + "/php-8.3.37-nts-x64/php.exe";
const BACKEND = path.resolve(__dirname, "../..");
const STRONA = "/podstrony-test-p3-kontakt/kontakt.html";
const WYNIK = process.env.KD_WYNIK || path.join(BACKEND, "tests/tmp", "e2e-" + new Date().toISOString().replace(/[:.]/g, "-"));
fs.mkdirSync(WYNIK, { recursive: true });
const { chromium } = require(NARZ + "/npm/node_modules/playwright-core");

const wyniki = [];
const ok = (nazwa, warunek, szczegol) => { wyniki.push([nazwa, !!warunek, warunek ? "" : (szczegol || "")]); console.log((warunek ? "  ok   " : "  BŁĄD ") + nazwa + (warunek ? "" : "  → " + (szczegol || ""))); };
const czekaj = ms => new Promise(r => setTimeout(r, ms));
const wolnyPort = () => new Promise(r => { const s = net.createServer(); s.listen(0, "127.0.0.1", () => { const p = s.address().port; s.close(() => r(p)); }); });

async function stos(nazwa) {
  const kat = path.join(WYNIK, nazwa);
  fs.mkdirSync(kat + "/korzen/config", { recursive: true });
  fs.mkdirSync(kat + "/korzen/vendor", { recursive: true });
  fs.writeFileSync(kat + "/korzen/vendor/autoload.php", "<?php require " + JSON.stringify(path.join(BACKEND, "vendor/autoload.php").replace(/\\/g, "/")) + ";\n");
  const smtpPlik = kat + "/smtp.jsonl";
  const smtp = cp.spawn(PHP, [path.join(BACKEND, "tests/serwer-testowy-poczty.php"), smtpPlik, "50", "180"], { stdio: ["ignore", "pipe", "pipe"] });
  const smtpPort = await new Promise((res, rej) => { smtp.stdout.once("data", d => res(parseInt(String(d).trim(), 10))); smtp.once("error", rej); setTimeout(() => rej(new Error("atrapa SMTP")), 8000); });
  const klucz = () => crypto.randomBytes(48).toString("base64");
  const konf = { srodowisko: "test", tajne_klucze: [klucz()], baza: kat + "/korzen/limity.sqlite", dziennik_katalog: kat + "/korzen",
    dozwolone_hosty: ["127.0.0.1"], smtp: { host: "127.0.0.1", port: smtpPort, secure: "none", od: "nadawca@example.invalid", do: "odbiorca@example.invalid", limit_czasu: 5 } };
  fs.writeFileSync(kat + "/korzen/config/konfiguracja.php", "<?php return json_decode(" + JSON.stringify(JSON.stringify(konf)) + ", true);\n");
  const port = await wolnyPort();
  const srv = cp.spawn(PHP, ["-S", "127.0.0.1:" + port, "-t", PROTO, path.join(BACKEND, "dev/router.php")], {
    env: Object.assign({}, process.env, { KD_KORZEN: kat + "/korzen", KD_WSTRZYKNIJ: STRONA }), stdio: ["ignore", "pipe", "pipe"] });
  await czekaj(1200);
  const odebrane = () => fs.existsSync(smtpPlik) ? fs.readFileSync(smtpPlik, "utf8").split("\n").filter(Boolean).map(l => JSON.parse(l)) : [];
  const dziennik = () => { const p = fs.readdirSync(kat + "/korzen").filter(f => f.startsWith("kontakt-") && f.endsWith(".log")); return p.map(f => fs.readFileSync(kat + "/korzen/" + f, "utf8")).join(""); };
  const stop = () => { for (const p of [srv, smtp]) { try { p.kill(); } catch (e) { } } };
  return { base: "http://127.0.0.1:" + port, odebrane, dziennik, stop, kat };
}

const DANE = { imie: "Jan Testowy", email: "jan.testowy@example.invalid", telefon: "+48 123 456 789", wiadomosc: "Dzień dobry, to jest wiadomość próbna (dane fikcyjne).\nDruga linia." };
const SRODOWISKO = { powtorzenia: 0 };   /* ponowne wczytania strony z powodu jednowątkowego php -S (Windows), raportowane osobno */
async function otworz(b, S, opcje, moduł = true) {
  for (let proba = 1; ; proba++) {
    const k = await b.newContext(opcje), p = await k.newPage();
    const diag = { obce: [], posty: [], konsola: [], zadania: [], zerwane: [] };
    p.on("console", m => { if (m.type() === "error" || m.type() === "warning") diag.konsola.push(m.type() + ": " + m.text()); });
    p.on("pageerror", e => diag.konsola.push("pageerror: " + e.message));
    p.on("request", r => { const u = new URL(r.url()); if (u.hostname !== "127.0.0.1" && !r.url().startsWith("data:")) diag.obce.push(r.url()); if (r.method() !== "GET") diag.posty.push({ url: r.url(), met: r.method(), typ: r.headers()["content-type"], cialo: r.postData() }); if (u.pathname.startsWith("/kontakt-")) diag.zadania.push(r.method() + " " + u.pathname + u.search); });
    /* zerwane połączenie do pliku statycznego (nie do backendu i nie celowo zablokowany moduł) = awaria serwera testowego, nie aplikacji */
    p.on("requestfailed", r => { const u = new URL(r.url()); if (!u.pathname.startsWith("/kontakt-") && /RESET|EMPTY_RESPONSE|CONNECTION_(CLOSED|ABORTED)/.test(r.failure()?.errorText || "")) diag.zerwane.push(u.pathname); });
    if (!moduł) await p.route("**/kontakt-wysylka.js", r => r.abort());
    await p.goto(S.base + STRONA, { waitUntil: "networkidle" });
    /* wymuszenie załadowania wszystkich czcionek – bez tego zrzut bywa wykonany czcionką zastępczą */
    const czcionki = await p.evaluate(() => Promise.all([...document.fonts].map(f => f.load().catch(() => null))).then(() => [...document.fonts].every(f => f.status === "loaded")));
    if ((diag.zerwane.length === 0 && czcionki) || proba >= 4) return { k, p, diag };
    SRODOWISKO.powtorzenia++;
    await k.close();
  }
}
async function wypelnij(p, dane = DANE) { for (const n of Object.keys(dane)) await p.fill("#kf-" + n, dane[n]); }
const status = p => p.evaluate(() => ({ tekst: document.querySelector(".kf-status").textContent.trim(), klasa: document.querySelector(".kf-status").className, przycisk: document.querySelector(".kf-wyslij").textContent.trim(), wyl: document.querySelector(".kf-wyslij").disabled,
  imie: document.querySelector("#kf-imie").value, wiad: document.querySelector("#kf-wiadomosc").value }));
const SUKCES = "Dziękujemy! Wiadomość została wysłana.";
const BLAD = "Nie udało się wysłać wiadomości. Spróbuj ponownie albo skontaktuj się z nami telefonicznie: 505 518 718 lub e-mailowo: drkasiadent@gmail.com.";
async function wyslij(p) { await p.evaluate(() => document.querySelector(".kf-wyslij").click());   /* klik programowy: na telefonie przycisk może zasłaniać pasek CTA – to nie jest przedmiotem tego testu */ await p.waitForFunction(() => { const s = document.querySelector(".kf-status").textContent.trim(); return s && !/Wysyłanie/.test(s); }, null, { timeout: 15000 }); return status(p); }

(async () => {
  const b = await chromium.launch({ channel: "msedge", headless: true });
  const S = await stos("a");
  try {
    // 1. Sukces na desktopie – wiadomość trafia do atrapy SMTP
    let o = await otworz(b, S, { viewport: { width: 1440, height: 900 } });
    ok("moduł doładowany i formularz aktywny", await o.p.$eval(".kf-wyslij", e => !e.disabled));
    ok("pole pułapka dodane (ukryte, bez wpływu na układ)", await o.p.$eval("input[name=adres_www]", e => e.value === "" && e.tabIndex === -1 && e.closest("[hidden]") !== null));
    await wypelnij(o.p);
    let s = await wyslij(o.p);
    ok("desktop: komunikat sukcesu (zatwierdzony tekst)", s.tekst === SUKCES, s.tekst);
    ok("desktop: pola wyczyszczone po sukcesie", s.imie === "" && s.wiad === "");
    let m = S.odebrane();
    ok("SMTP: odebrano dokładnie jedną wiadomość", m.length === 1, String(m.length));
    const d = m[0].dane;
    ok("SMTP: nadawca i odbiorca z konfiguracji testowej", m[0].mail.includes("<nadawca@example.invalid>") && m[0].rcpt[0].includes("<odbiorca@example.invalid>"));
    ok("SMTP: Reply-To = adres z formularza", /Reply-To: <?jan\.testowy@example\.invalid>?/i.test(d));
    ok("SMTP: temat z oznaczeniem TEST (zakodowany UTF-8)", /^Subject: =\?utf-8\?Q\?\[TEST\]_Formularz_kontaktowy/im.test(d), (d.match(/^Subject:.*$/im) || [""])[0]);
    ok("SMTP: brak X-Mailer i Bcc", !/^X-Mailer:/im.test(d) && !/^Bcc:/im.test(d));
    const tekst = Buffer.from(d.slice(d.indexOf("\r\n\r\n") + 4).replace(/=\r\n/g, "").replace(/=([0-9A-F]{2})/g, (_, h) => String.fromCharCode(parseInt(h, 16))), "latin1").toString("utf8");
    ok("SMTP: treść zawiera dane z formularza i oznaczenie TEST", tekst.includes("[TEST] Wiadomość z formularza testowego") && tekst.includes("Imię: Jan Testowy") && tekst.includes("+48 123 456 789") && tekst.includes("Druga linia"), tekst.slice(0, 200));
    const post = o.diag.posty[0];
    ok("żądanie: jeden POST, application/x-www-form-urlencoded, bez danych w adresie", o.diag.posty.length === 1 && /^application\/x-www-form-urlencoded/.test(post.typ) && !post.url.includes("?") && !o.diag.zadania.some(z => z.includes("jan.testowy")), JSON.stringify(o.diag.zadania));
    ok("żądania wyłącznie do 127.0.0.1, bez błędów konsoli", o.diag.obce.length === 0 && o.diag.konsola.length === 0, JSON.stringify([o.diag.obce, o.diag.konsola]));
    ok("bez cookies i bez localStorage/sessionStorage", (await o.k.cookies()).length === 0 && await o.p.evaluate(() => localStorage.length + sessionStorage.length) === 0);
    await o.k.close();

    // 2. Mobile 390: natychmiastowe wysłanie po wejściu (moduł czeka na minimalny wiek znacznika)
    o = await otworz(b, S, { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
    await wypelnij(o.p);
    s = await wyslij(o.p);
    ok("mobile: szybkie wysłanie – sukces (moduł odczekał ≥ 3 s od pobrania znacznika)", s.tekst === SUKCES, s.tekst);
    await o.k.close();

    // 3. Błąd sieci: dane zostają, zatwierdzony komunikat błędu
    o = await otworz(b, S, { viewport: { width: 1440, height: 900 } });
    await o.p.route("**/kontakt-wyslij.php", r => r.abort());
    await wypelnij(o.p);
    s = await wyslij(o.p);
    ok("błąd sieci: zatwierdzony komunikat błędu, nie sukces", s.klasa.includes("is-blad") && s.tekst.startsWith(BLAD.slice(0, 60)), s.tekst);
    ok("błąd sieci: dane pozostają w formularzu, przycisk odblokowany", s.imie === DANE.imie && s.wiad === DANE.wiadomosc && !s.wyl && s.przycisk === "Wyślij wiadomość");
    await o.k.close();

    // 4. Pułapka (honeypot) wypełniona → odrzucone, bez wiadomości
    o = await otworz(b, S, { viewport: { width: 1440, height: 900 } });
    await o.p.evaluate(() => { document.querySelector("input[name=adres_www]").value = "http://spam.example.invalid"; });
    await wypelnij(o.p);
    const przed = S.odebrane().length;
    s = await wyslij(o.p);
    ok("honeypot: błąd, brak nowej wiadomości w SMTP", s.klasa.includes("is-blad") && S.odebrane().length === przed, s.tekst);
    await o.k.close();

    // 5. Limit 3 wysyłek / 60 min z IP: po trzech przyjętych (1. i 2. powyżej + trzecia) czwarta odrzucona
    o = await otworz(b, S, { viewport: { width: 1440, height: 900 } });
    await wypelnij(o.p);
    s = await wyslij(o.p);
    ok("trzecia wysyłka z IP przyjęta", s.tekst === SUKCES, s.tekst);
    await wypelnij(o.p);
    s = await wyslij(o.p);
    ok("czwarta wysyłka (limit 3 / 60 min): zatwierdzony komunikat błędu, dane zachowane", s.klasa.includes("is-blad") && s.imie === DANE.imie, s.tekst);
    ok("SMTP: łącznie 3 wiadomości (limit zadziałał, błędne próby niczego nie wysłały)", S.odebrane().length === 3, String(S.odebrane().length));
    await o.k.close();

    // 6. Walidacja po stronie klienta nie wysyła żądań
    o = await otworz(b, S, { viewport: { width: 390, height: 844 } });
    await o.p.evaluate(() => document.querySelector(".kf-wyslij").click());
    await czekaj(500);
    ok("pusty formularz: komunikaty walidacji, brak POST", o.diag.posty.length === 0 && (await o.p.$$(".kf-blad:not([hidden])")).length === 4);
    await o.k.close();

    // 7. Brak JavaScriptu: noscript, nieaktywny przycisk, brak żądań do backendu
    const k7 = await b.newContext({ javaScriptEnabled: false, viewport: { width: 390, height: 844 } }), p7 = await k7.newPage(); const z7 = [];
    p7.on("request", r => { if (new URL(r.url()).pathname.startsWith("/kontakt-")) z7.push(r.url()); });
    await p7.goto(S.base + STRONA, { waitUntil: "networkidle" });
    ok("bez JS: informacja zatwierdzona (D-264), przycisk nieaktywny, zero żądań do backendu", (await p7.$eval(".kf-bezjs", e => e.textContent)).includes("Formularz jest obecnie niedostępny") && await p7.$eval(".kf-wyslij", e => e.disabled) && z7.length === 0);
    await k7.close();

    // 8. Bez modułu (zablokowany) – nigdy sukces; wygląd identyczny z modułem i bez niego
    const o8 = await otworz(b, S, { viewport: { width: 1440, height: 900 } }, false);
    await wypelnij(o8.p);
    s = await wyslij(o8.p);
    ok("bez modułu wysyłki: zawsze komunikat błędu, nigdy sukces (D-179)", s.klasa.includes("is-blad"), s.tekst);
    await o8.k.close();
    const migawka = async moduł => {          /* zrzut samego formularza + struktura DOM; zrzut całej strony zawiera animowane tło (niepowtarzalne) */
      const q = await otworz(b, S, { viewport: { width: 1440, height: 900 }, reducedMotion: "reduce" }, moduł);
      await q.p.addStyleTag({ content: "*{animation:none!important;transition:none!important;caret-color:transparent!important}" });
      /* wymuszenie załadowania WSZYSTKICH zadeklarowanych czcionek – sam document.fonts.ready bywał spełniony przed użyciem
         czcionki (zrzut czcionką zastępczą, wyścig ładowania) */
      await q.p.evaluate(() => Promise.all([...document.fonts].map(f => f.load().catch(() => null))).then(() => document.fonts.ready));
      await czekaj(1500);
      const el = q.p.locator("form[data-kontakt-formularz]");
      await el.scrollIntoViewIfNeeded();
      const img = await el.screenshot();
      const dom = await q.p.evaluate(() => {
        const f = document.querySelector("form[data-kontakt-formularz]");
        const kopia = f.cloneNode(true);
        kopia.querySelectorAll("input[name=adres_www]").forEach(n => n.parentElement.remove());
        return { html: kopia.outerHTML, dodane: [...f.querySelectorAll("input[name=adres_www]")].map(n => n.parentElement.hidden && n.tabIndex === -1) };
      });
      await q.k.close();
      return { img, dom };
    };
    const bez = await migawka(false), z = await migawka(true);
    fs.writeFileSync(WYNIK + "/formularz-bez-modulu.png", bez.img); fs.writeFileSync(WYNIK + "/formularz-z-modulem.png", z.img);
    ok("wygląd formularza identyczny z modułem i bez niego (zrzut elementu, bajt w bajt)", Buffer.compare(bez.img, z.img) === 0, "różnica zrzutów formularza");
    ok("moduł dodaje wyłącznie ukryte pole pułapkę (struktura formularza bez zmian)", bez.dom.html === z.dom.html && z.dom.dodane.length === 1 && z.dom.dodane[0] === true && bez.dom.dodane.length === 0, "różnica DOM");

    // 9. Dziennik backendu bez danych osobowych
    const log = S.dziennik();
    ok("dziennik backendu: tylko czas i kody, bez danych osobowych i IP", log.length > 0 && !/jan\.testowy|Jan Testowy|123 456|127\.0\.0\.1|spam/.test(log) && /^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ [a-z0-9_]+\n)+$/.test(log), log.slice(0, 200));
  } catch (e) {
    ok("wyjątek testu", false, String(e && e.stack || e));
  } finally {
    S.stop();
    await b.close();
  }
  const zle = wyniki.filter(w => !w[1]);
  console.log("\nZaliczone: " + (wyniki.length - zle.length) + ", niezaliczone: " + zle.length + "  (wynik: " + WYNIK + ")" +
    (SRODOWISKO.powtorzenia ? "  [ponowne wczytania strony z powodu serwera testowego php -S: " + SRODOWISKO.powtorzenia + "]" : ""));
  process.exit(zle.length ? 1 : 0);
})();
