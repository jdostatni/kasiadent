// Test integracji wersji EN (D-300): kontakt-formularz-en.js + moduł backend/klient/kontakt-wysylka.js + backend PHP (środowisko TEST)
// + atrapa SMTP na 127.0.0.1. Sprawdza oznaczenie języka w wiadomości do gabinetu (EN) i brak zmian dla strony PL.
// Żadne żądanie nie wychodzi poza 127.0.0.1, nic nie jest wysyłane. Dane wyłącznie fikcyjne.
// Uruchomienie:  node backend/tests/e2e/integracja-js-en.cjs   (zmienne: KD_NARZEDZIA, KD_PROTOTYP, KD_PHP, KD_WYNIK)
const fs = require("fs"), path = require("path"), net = require("net"), cp = require("child_process"), crypto = require("crypto");
const NARZ = process.env.KD_NARZEDZIA || "C:/Kuguar/Strona/kasiadent-narzedzia";
const PROTO = process.env.KD_PROTOTYP || "C:/Kuguar/Strona/kasiadent-zrodla-witryny";
const PHP = process.env.KD_PHP || NARZ + "/php-8.3.37-nts-x64/php.exe";
const BACKEND = path.resolve(__dirname, "../..");
const EN = "/podstrony/en/contact.html", PL = "/podstrony/kontakt.html";
const WYNIK = process.env.KD_WYNIK || path.join(BACKEND, "tests/tmp", "e2e-en-" + new Date().toISOString().replace(/[:.]/g, "-"));
fs.mkdirSync(WYNIK, { recursive: true });
const { chromium } = require(NARZ + "/npm/node_modules/playwright-core");

const wyniki = [];
const ok = (nazwa, warunek, szczegol) => { wyniki.push([nazwa, !!warunek]); console.log((warunek ? "  ok   " : "  BŁĄD ") + nazwa + (warunek ? "" : "  → " + (szczegol || ""))); };
const czekaj = ms => new Promise(r => setTimeout(r, ms));
const wolnyPort = () => new Promise(r => { const s = net.createServer(); s.listen(0, "127.0.0.1", () => { const p = s.address().port; s.close(() => r(p)); }); });

async function stos(nazwa, strona, smtpDodatki = {}) {
  const kat = path.join(WYNIK, nazwa);
  fs.mkdirSync(kat + "/korzen/config", { recursive: true });
  fs.mkdirSync(kat + "/korzen/vendor", { recursive: true });
  fs.writeFileSync(kat + "/korzen/vendor/autoload.php", "<?php require " + JSON.stringify(path.join(BACKEND, "vendor/autoload.php").replace(/\\/g, "/")) + ";\n");
  const smtpPlik = kat + "/smtp.jsonl";
  const smtp = cp.spawn(PHP, [path.join(BACKEND, "tests/serwer-testowy-poczty.php"), smtpPlik, "10", "120"], { stdio: ["ignore", "pipe", "pipe"] });
  const smtpPort = await new Promise((res, rej) => { smtp.stdout.once("data", d => res(parseInt(String(d).trim(), 10))); smtp.once("error", rej); setTimeout(() => rej(new Error("atrapa SMTP")), 8000); });
  const konf = { srodowisko: "test", tajne_klucze: [crypto.randomBytes(48).toString("base64")], baza: kat + "/korzen/limity.sqlite", dziennik_katalog: kat + "/korzen",
    dozwolone_hosty: ["127.0.0.1"], smtp: Object.assign({ host: "127.0.0.1", port: smtpPort, secure: "none", od: "nadawca@example.invalid", do: "odbiorca@example.invalid", limit_czasu: 5 }, smtpDodatki) };
  fs.writeFileSync(kat + "/korzen/config/konfiguracja.php", "<?php return json_decode(" + JSON.stringify(JSON.stringify(konf)) + ", true);\n");
  const port = await wolnyPort();
  const srv = cp.spawn(PHP, ["-S", "127.0.0.1:" + port, "-t", PROTO, path.join(BACKEND, "dev/router.php")], {
    env: Object.assign({}, process.env, { KD_KORZEN: kat + "/korzen", KD_WSTRZYKNIJ: strona }), stdio: ["ignore", "pipe", "pipe"] });
  await czekaj(1200);
  const odebrane = () => fs.existsSync(smtpPlik) ? fs.readFileSync(smtpPlik, "utf8").split("\n").filter(Boolean).map(l => JSON.parse(l)) : [];
  const stop = () => { for (const p of [srv, smtp]) { try { p.kill(); } catch (e) { } } };
  return { base: "http://127.0.0.1:" + port, odebrane, stop };
}

const tresc = d => Buffer.from(d.slice(d.indexOf("\r\n\r\n") + 4).replace(/=\r\n/g, "").replace(/=([0-9A-F]{2})/g, (_, h) => String.fromCharCode(parseInt(h, 16))), "latin1").toString("utf8");
const DANE = { imie: "John Test", email: "john.test@example.invalid", telefon: "+44 20 7946 0000", wiadomosc: "Hello, this is a test message (fictitious data)." };

async function wyslij(b, S, strona) {
  const k = await b.newContext({ viewport: { width: 1440, height: 900 } }), p = await k.newPage();
  const posty = [], konsola = [];
  p.on("request", r => { if (r.method() === "POST") posty.push(r.postData() || ""); });
  p.on("console", m => { if (m.type() === "error") konsola.push(m.text()); });
  p.on("pageerror", e => konsola.push(e.message));
  await p.goto(S.base + strona, { waitUntil: "networkidle" });
  for (const n of Object.keys(DANE)) await p.fill("#kf-" + n, DANE[n]);
  await p.evaluate(() => document.querySelector(".kf-wyslij").click());
  await p.waitForFunction(() => { const s = document.querySelector(".kf-status").textContent.trim(); return s && !/Sending|Wysyłanie/.test(s); }, null, { timeout: 20000 });
  const status = (await p.textContent(".kf-status")).trim();
  await k.close();
  return { status, posty, konsola };
}

(async () => {
  const b = await chromium.launch({ channel: "msedge" });
  let S;
  try {
    // 1. EN: sukces, pole jezyk=en, wiadomość po polsku z oznaczeniem EN
    S = await stos("en", EN);
    let w = await wyslij(b, S, EN);
    ok("EN: zatwierdzony (roboczy) komunikat sukcesu EN", w.status === "Thank you! Your message has been sent.", w.status);
    ok("EN: żądanie zawiera jezyk=en", w.posty.length === 1 && new URLSearchParams(w.posty[0]).get("jezyk") === "en", w.posty.join(" | "));
    let m = S.odebrane();
    ok("EN: SMTP odebrał jedną wiadomość", m.length === 1, String(m.length));
    let t = m.length ? tresc(m[0].dane) : "";
    ok("EN: treść po polsku z oznaczeniem wersji EN i TEST", t.includes("Wersja językowa formularza: angielska (EN).") && t.includes("[TEST] Wiadomość z formularza testowego") && t.includes("Imię: John Test"), t.slice(0, 300));
    ok("EN: temat bez zmian (stały, z TEST)", m.length && /^Subject: =\?utf-8\?Q\?\[TEST\]_Formularz_kontaktowy/im.test(m[0].dane));
    ok("EN: bez błędów konsoli", w.konsola.length === 0, w.konsola.join(" | "));
    S.stop();

    // 2. PL: brak pola jezyk i brak oznaczenia EN (zachowanie PL bez zmian)
    S = await stos("pl", PL);
    w = await wyslij(b, S, PL);
    ok("PL: komunikat sukcesu PL", w.status.startsWith("Dziękujemy"), w.status);
    ok("PL: żądanie bez pola jezyk", w.posty.length === 1 && !new URLSearchParams(w.posty[0]).has("jezyk"), w.posty.join(" | "));
    m = S.odebrane();
    t = m.length ? tresc(m[0].dane) : "";
    ok("PL: wiadomość bez oznaczenia EN", m.length === 1 && !t.includes("(EN)") && t.includes("Imię: John Test"), t.slice(0, 300));
    S.stop();

    // 3. EN: wysyłka zablokowana (D-297) → 503 „wysylka” → komunikat błędu EN
    S = await stos("en-blokada", EN, { zablokowana: true });
    w = await wyslij(b, S, EN);
    ok("EN: błąd wysyłki → komunikat błędu EN z telefonem i e-mailem", w.status.startsWith("Your message could not be sent.") && w.status.includes("+48 505 518 718"), w.status);
    ok("EN: przy blokadzie nic nie trafiło do SMTP", S.odebrane().length === 0);
  } catch (e) {
    ok("wyjątek testu", false, String(e && e.stack || e));
  } finally {
    if (S) S.stop();
    await b.close();
  }
  const zle = wyniki.filter(w => !w[1]);
  console.log("\nZaliczone: " + (wyniki.length - zle.length) + ", niezaliczone: " + zle.length + "  (wynik: " + WYNIK + ")");
  process.exit(zle.length ? 1 : 0);
})();
