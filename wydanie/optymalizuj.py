#!/usr/bin/env python
"""Optymalizacja przedpublikacyjna kandydata wydania produkcyjnego (krok po generatorze buduj-witryne-produkcja.py).

Czyta gotowy katalog public_html i zapisuje NOWY, zoptymalizowany katalog. Wejścia, źródeł i blokad nie zmienia.
  1. czcionki TTF -> WOFF2 (podzbiór łaciński z kompletem polskich znaków, osie zmienne i funkcje OpenType zachowane);
  2. responsywne warianty zdjęcia HERO strony głównej (srcset/sizes) – ten sam kadr i proporcje;
  3. dolny pasek CTA jako landmark <nav> (bez zmiany wyglądu i działania);
  4. usunięcie komentarzy z HTML, CSS, JS, SVG, PHP, robots.txt i .htaccess (licencje OFL bez zmian);
  5. nagłówki bezpieczeństwa, kompresja i cache w .htaccess (bez HSTS – do potwierdzenia HTTPS na hostingu);
  6. reguły strony 404 i przebiegu wewnętrznego zgodne z LiteSpeed (REGULY_404).

Narzędzia (już zainstalowane w kasiadent-narzedzia, bez nowych instalacji): Pillow (venv-pillow – tym interpreterem
uruchamiać skrypt), biblioteka fontTools z venv/Lib/site-packages, Node (Brotli i parser oxc-parser), PHP (tokenizer).

Użycie:  <narzedzia>/venv-pillow/Scripts/python.exe wydanie/optymalizuj.py <wejscie/public_html> <nowy-katalog-wyniku>
"""
import argparse, hashlib, io, json, os, re, shutil, subprocess, sys, types

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapa   # noqa: E402  (D-304: wyjątek CSP dla stron Kontakt)

sys.dont_write_bytecode = True
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NARZ = os.environ.get("KD_NARZEDZIA") or os.path.join(os.path.dirname(REPO), "kasiadent-narzedzia")
NODE = os.path.join(NARZ, "node", "node-v22.23.5-win-x64", "node.exe")
PHP = os.path.join(NARZ, "php-8.3.37-nts-x64", "php.exe")

CZCIONKI = {"SourceSerif4-opsz-wght.ttf": ("kd-serif", "KD Serif 4", "KDSerif4"),
            "SourceSans3-wght.ttf": ("kd-sans", "KD Sans 3", "KDSans3")}
# Łaciński podstawowy i rozszerzony (A, B) – komplet polskich znaków i nazw europejskich; modyfikatory, znaki łączące,
# interpunkcja, waluty, symbole literopodobne, strzałki, operatory, figury geometryczne, ligatury łacińskie.
UNICODE = ("U+0020-007E,U+00A0-024F,U+02B0-036F,U+1E00-1EFF,U+2000-206F,U+20A0-20C0,U+2100-214F,U+2150-218B,"
           "U+2190-21FF,U+2200-22FF,U+25A0-25FF,U+2713-2717,U+FB00-FB04,U+FEFF,U+FFFD")
POLSKIE = "ąćęłńóśźżĄĆĘŁŃÓŚŹŻ„”–—…§°×"

HERO = "assets/img/foto-start-hero3-4096.webp"
HERO_SZEROKOSCI = (640, 960, 1280, 1920, 2560)
# Wynika z d/style.css (object-fit: cover): ≤599 px wysokość 135vw -> 240vw; 600–1023 px 70,2vw -> 125vw;
# od 1024 px hero ma ok. 90svh -> szerokość obrazu nie mniejsza niż 160vh.
HERO_SIZES = "(max-width: 599px) 240vw, (max-width: 1023px) 125vw, max(100vw, 160vh)"

CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self'; "
       "frame-src 'none'; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'")

# RequestHeader: Apache dopisuje „-gzip” do ETag skompresowanej odpowiedzi i sam go potem nie rozpoznaje (200 zamiast 304).
HTACCESS_NAGLOWKI = f"""
<IfModule mod_headers.c>
Header always set X-Content-Type-Options "nosniff"
Header always set Referrer-Policy "strict-origin-when-cross-origin"
Header always set X-Frame-Options "DENY"
RequestHeader edit "If-None-Match" '^"((.*)-gzip)"$' '"$1", "$2"'
<FilesMatch "\\.html$">
Header always set Content-Security-Policy "{CSP}"
</FilesMatch>
<FilesMatch "\\.(html|css|js|xml|txt)$">
Header set Cache-Control "no-cache"
</FilesMatch>
<FilesMatch "\\.(webp|jpg|jpeg|png|svg|ico)$">
Header set Cache-Control "public, max-age=604800"
</FilesMatch>
<FilesMatch "\\.[0-9a-f]{{8}}\\.(woff2|webp)$">
Header set Cache-Control "public, max-age=31536000, immutable"
</FilesMatch>
</IfModule>

AddType font/woff2 .woff2

<IfModule mod_deflate.c>
<IfModule mod_filter.c>
AddOutputFilterByType DEFLATE text/html text/css text/plain text/xml text/javascript application/javascript application/json application/xml image/svg+xml
</IfModule>
</IfModule>
"""


# LiteSpeed (Hostido) nie udostępnia regułom %{ENV:REDIRECT_STATUS}, a przy dokumencie błędu ponownie przetwarza reguły.
# Skutek reguł z generatora: zwykłe 404 bez strony witryny (domyślna strona serwera), /404.html -> 500 (pętla).
# Przebieg wewnętrzny rozpoznajemy dodatkowo po różnicy ścieżki bieżącej i żądanej (THE_REQUEST) – działa też w Apache.
# Wymuszone 404 tylko dla /404; /404.html przechodzi zwykłym 301 na /404 (D-228: kod 404, bez przekierowania na stronę główną).
# Sprawdzone na Hostido w katalogu próbnym 2026-12-07 (docs/archiwum/AUDYT_PRE_BEZPIECZENSTWO.md, pkt 9).
REGULY_404 = [
    ("RewriteCond %{ENV:REDIRECT_STATUS} !^$\nRewriteRule ^ - [L]\n",
     "RewriteCond %{ENV:REDIRECT_STATUS} !^$ [OR]\nRewriteCond %{REQUEST_URI}::%{THE_REQUEST} !^([^:]*)::\\S+\\s\\1[\\s?]\nRewriteRule ^ - [L]\n"),
    ("RewriteCond %{ENV:REDIRECT_STATUS} ^$\nRewriteRule ^404(\\.html)?$ - [R=404,L]\n",
     "RewriteRule ^404$ - [R=404,L]\n"),
]


class Blad(Exception):
    pass


def reguly_404(t):
    """Reguły przebiegu wewnętrznego i strony 404 zgodne z LiteSpeed i Apache (REGULY_404); każda dokładnie raz."""
    for stare, nowe in REGULY_404:
        if t.count(stare) != 1:
            raise Blad(".htaccess: nie znaleziono reguły do poprawki 404: " + stare.splitlines()[-1])
        t = t.replace(stare, nowe)
    return t


def skrot(dane):
    return hashlib.sha256(dane).hexdigest()[:8]


# --- komentarze -------------------------------------------------------------------------------------------------------

_CSS = re.compile(r"""("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|url\(\s*[^"'\s)][^)]*\))|(/\*.*?\*/)""", re.S)


def css_bez_komentarzy(t):
    def zamien(m):
        if m.group(1):
            return m.group(1)
        przed, po = t[m.start() - 1:m.start()], t[m.end():m.end() + 1]
        if przed and po and not (przed.isspace() or po.isspace() or przed in "{};," or po in "{};,"):
            raise Blad(f"CSS: komentarz sklejony z kodem: {t[max(0, m.start() - 20):m.end() + 20]!r}")
        return ""
    return puste_linie(_CSS.sub(zamien, t))


def puste_linie(t):
    t = re.sub(r"[ \t]+(\r?\n)", r"\1", t)
    t = re.sub(r"(\r?\n){3,}", r"\1\1", t)
    return t.lstrip("\r\n")


def html_bez_komentarzy(t):
    return re.sub(r"[ \t]*<!--.*?-->[ \t]*(\r?\n)?", "", t, flags=re.S)


def linie_bez_komentarzy(t):
    """robots.txt i .htaccess: tylko całe linie komentarza (w obu formatach '#' w środku linii nie jest tu używane)."""
    return puste_linie("".join(l for l in t.splitlines(True) if not l.lstrip().startswith("#")))


JS_NARZEDZIE = r"""
const fs = require("fs"), { pathToFileURL } = require("url");
(async () => {
  const { parseSync } = await import(pathToFileURL(process.argv[1]).href);
  const kod = fs.readFileSync(0, "utf8");
  const bezPozycji = o => JSON.stringify(o, (k, v) => (k === "start" || k === "end") ? undefined : typeof v === "bigint" ? String(v) : v);
  const a = parseSync("a.js", kod, { sourceType: "script" });
  if (a.errors.length) throw new Error("parser: " + a.errors[0].message);
  let wynik = kod;
  for (const c of [...a.comments].sort((x, y) => y.start - x.start)) {
    let s = c.start, e = c.end;
    const p = wynik.lastIndexOf("\n", s - 1) + 1, n = wynik.indexOf("\n", e);
    const calaLinia = /^[ \t]*$/.test(wynik.slice(p, s)) && /^[ \t\r]*$/.test(wynik.slice(e, n < 0 ? wynik.length : n));
    if (calaLinia) { s = p; e = n < 0 ? wynik.length : n + 1; wynik = wynik.slice(0, s) + wynik.slice(e); }
    else wynik = wynik.slice(0, s).replace(/[ \t]+$/, "") + (c.type === "Block" ? " " : "") + wynik.slice(e);
  }
  const b = parseSync("a.js", wynik, { sourceType: "script" });
  if (b.errors.length || b.comments.length || bezPozycji(a.program) !== bezPozycji(b.program)) throw new Error("kod po usunięciu komentarzy różni się od źródła");
  process.stdout.write(wynik);
})().catch(e => { console.error(e.message); process.exit(1); });
"""


def js_bez_komentarzy(t):
    parser = os.path.join(NARZ, "npm", "node_modules", "oxc-parser", "src-js", "index.js")
    if not os.path.isfile(parser):
        with open(os.path.join(NARZ, "npm", "node_modules", "oxc-parser", "package.json"), encoding="utf-8") as f:
            parser = os.path.join(NARZ, "npm", "node_modules", "oxc-parser", json.load(f)["main"])
    r = subprocess.run([NODE, "-e", JS_NARZEDZIE, parser], input=t.encode("utf-8"), capture_output=True)
    if r.returncode:
        raise Blad("JS: " + r.stderr.decode("utf-8", "replace").strip())
    return puste_linie(r.stdout.decode("utf-8"))


PHP_NARZEDZIE = r"""$k = stream_get_contents(STDIN); $w = '';
foreach (token_get_all($k, TOKEN_PARSE) as $t) {
    if (is_array($t)) { if ($t[0] === T_COMMENT || $t[0] === T_DOC_COMMENT) { if (substr($t[1], -1) === "\n") $w .= "\n"; continue; } $w .= $t[1]; }
    else $w .= $t;
}
echo $w;"""


def php_bez_komentarzy(t):
    r = subprocess.run([PHP, "-r", PHP_NARZEDZIE], input=t.encode("utf-8"), capture_output=True)
    if r.returncode or not r.stdout.startswith(b"<?php"):
        raise Blad("PHP: " + (r.stderr or r.stdout).decode("utf-8", "replace")[:200])
    return puste_linie(r.stdout.decode("utf-8"))


# --- czcionki ---------------------------------------------------------------------------------------------------------

def _brotli_przez_node():
    """fontTools wymaga modułu „brotli”; zamiast instalacji używany jest Brotli wbudowany w Node."""
    def uruchom(dane, kod):
        r = subprocess.run([NODE, "-e", "const z=require('zlib'),d=require('fs').readFileSync(0);" + kod], input=bytes(dane), capture_output=True, check=True)
        return r.stdout
    m = types.ModuleType("brotli")
    m.MODE_FONT = 2
    m.compress = lambda dane, mode=2, **_: uruchom(dane, "process.stdout.write(z.brotliCompressSync(d,{params:{[z.constants.BROTLI_PARAM_MODE]:2,"
                                                         "[z.constants.BROTLI_PARAM_QUALITY]:11,[z.constants.BROTLI_PARAM_SIZE_HINT]:d.length}}));")
    m.decompress = lambda dane: uruchom(dane, "process.stdout.write(z.brotliDecompressSync(d));")
    return m


def czcionka_woff2(dane, rodzina, ps):
    sys.modules.setdefault("brotli", _brotli_przez_node())
    sciezka = os.path.join(NARZ, "venv", "Lib", "site-packages")
    if sciezka not in sys.path:
        sys.path.append(sciezka)
    from fontTools.ttLib import TTFont
    from fontTools import subset

    font = TTFont(io.BytesIO(dane), recalcTimestamp=False)
    zrodlowe = set(font.getBestCmap())
    opcje = subset.Options()
    opcje.layout_features = ["*"]
    opcje.name_IDs = ["*"]
    opcje.name_languages = ["*"]
    opcje.name_legacy = True
    opcje.hinting = True
    opcje.notdef_outline = True
    opcje.recalc_timestamp = False
    wybrane = subset.parse_unicodes(UNICODE)
    s = subset.Subsetter(opcje)
    s.populate(unicodes=wybrane)
    s.subset(font)
    # OFL: wersja zmodyfikowana nie może nosić zastrzeżonej nazwy „Source” – zmiana nazwy wewnętrznej (prawa autorskie i licencja bez zmian).
    for rek in font["name"].names:
        if rek.nameID in (0, 7, 8, 9, 10, 11, 12, 13, 14):
            continue
        t = rek.toUnicode()
        n = re.sub(r"Source ?(Serif|Sans) ?(\d)", lambda m: (f"KD {m[1]} {m[2]}" if " " in m[0] else f"KD{m[1]}{m[2]}"), t)
        n = re.sub(r"Source(?=Serif|Sans)", "KD", n)
        if n != t:
            rek.string = n
    for rek in font["name"].names:
        if rek.nameID in (1, 3, 4, 6, 16, 25) and "Source" in rek.toUnicode():
            raise Blad(f"czcionka {rodzina}: nazwa zastrzeżona pozostała (nameID {rek.nameID}: {rek.toUnicode()})")
    font.flavor = "woff2"
    wy = io.BytesIO()
    font.save(wy)
    wynik = wy.getvalue()
    gotowa = TTFont(io.BytesIO(wynik))
    znaki = set(gotowa.getBestCmap())
    if znaki != zrodlowe & set(wybrane):
        raise Blad(f"czcionka {rodzina}: pokrycie znaków niezgodne z podzbiorem")
    brak = [c for c in POLSKIE if ord(c) not in znaki]
    if brak:
        raise Blad(f"czcionka {rodzina}: brak znaków {brak}")
    if "fvar" not in gotowa:
        raise Blad(f"czcionka {rodzina}: utracone osie zmienne")
    return wynik, znaki, zrodlowe


# --- HTML -------------------------------------------------------------------------------------------------------------

CTA = re.compile(r'<div class="cta-bar">(\s*<a class="btn btn-primary btn-block" href="[^"]*">(Umów wizytę|Book an appointment)</a>\s*)</div>')


def cta_landmark(h):
    """Pasek CTA jako landmark; etykieta = tekst przycisku (PL lub EN – wersja angielska, D-300)."""
    return CTA.subn(r'<nav class="cta-bar" aria-label="\2">\1</nav>', h)


# --- całość -----------------------------------------------------------------------------------------------------------

def pliki(kat):
    for d, _, fs in os.walk(kat):
        for f in fs:
            yield os.path.relpath(os.path.join(d, f), kat).replace("\\", "/")


def czytaj(p):
    with open(p, "rb") as f:
        return f.read()


def zapisz(p, dane):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as f:
        f.write(dane)


def optymalizuj(wejscie, wynik):
    from PIL import Image

    if os.path.exists(wynik):
        raise Blad(f"katalog wyniku już istnieje (nic nie nadpisuję): {wynik}")
    if not os.path.isfile(os.path.join(wejscie, "index.html")):
        raise Blad("wejście: brak index.html")
    pub = os.path.join(wynik, "public_html")
    shutil.copytree(wejscie, pub)
    raport = {"wejscie": os.path.abspath(wejscie), "czcionki": {}, "hero": {}, "cta_landmark": 0, "komentarze_usuniete_z": []}
    pomijane = []   # pliki TTF i ich zamienniki

    # 1. czcionki (z wejścia; TTF nie trafiają do wyniku)
    zamiany, pokrycie = {}, []
    for nazwa, (baza, rodzina, ps) in CZCIONKI.items():
        dane = czytaj(os.path.join(wejscie, "assets", "fonts", nazwa))
        woff2, znaki, zrodlowe = czcionka_woff2(dane, rodzina, ps)
        nowa = f"{baza}.{skrot(woff2)}.woff2"
        zapisz(os.path.join(pub, "assets", "fonts", nowa), woff2)
        zamiany[nazwa] = nowa
        pokrycie.append((znaki, zrodlowe))
        pomijane.append(os.path.join(pub, "assets", "fonts", nazwa))
        raport["czcionki"][nowa] = {"z": nazwa, "bajty_przed": len(dane), "bajty_po": len(woff2), "znaki": len(znaki)}
    for p in pomijane:
        os.replace(p, os.path.join(wynik, "usuniete-" + os.path.basename(p)))     # poza public_html, nic nie jest kasowane
    zapisz(os.path.join(pub, "assets", "fonts", "OFL-MODYFIKACJE.txt"),
           ("Pliki kd-sans.*.woff2 i kd-serif.*.woff2 to zmodyfikowane wersje (podzbiór znaków, WOFF2) czcionek Source Sans 3\n"
            "i Source Serif 4, na licencji SIL OFL 1.1 (OFL-SourceSans3.txt, OFL-SourceSerif4.txt). Zmieniono nazwy czcionek.\n").encode("utf-8"))

    # 2. HERO
    with Image.open(os.path.join(wejscie, HERO)) as im:
        w0, h0 = im.size
        zrodlo = im.convert("RGB")
    srcset = []
    for w in HERO_SZEROKOSCI:
        if w * h0 % w0:
            raise Blad(f"HERO: szerokość {w} zmieniłaby proporcje")
        buf = io.BytesIO()
        zrodlo.resize((w, w * h0 // w0), Image.LANCZOS).save(buf, "WEBP", quality=82, method=6)
        nazwa = f"assets/img/foto-start-hero3-{w}.{skrot(buf.getvalue())}.webp"
        zapisz(os.path.join(pub, nazwa), buf.getvalue())
        srcset.append(f"{nazwa} {w}w")
        raport["hero"][nazwa] = len(buf.getvalue())
    srcset.append(f"{HERO} {w0}w")

    # 3 i 4. teksty
    uzyte = set()
    for rel in sorted(pliki(pub)):
        p = os.path.join(pub, rel)
        if rel.startswith("assets/fonts/") or not (rel.endswith((".html", ".css", ".js", ".svg", ".php", ".txt")) or rel == ".htaccess"):
            continue
        przed = czytaj(p).decode("utf-8")
        t = przed
        if rel.endswith((".html", ".svg")):
            t = html_bez_komentarzy(t)
        elif rel.endswith(".css"):
            t = css_bez_komentarzy(t)
        elif rel.endswith(".js"):
            t = js_bez_komentarzy(t)
        elif rel.endswith(".php"):
            t = php_bez_komentarzy(t)
        elif rel in ("robots.txt", ".htaccess"):
            t = linie_bez_komentarzy(t)
        if t != przed:
            raport["komentarze_usuniete_z"].append(rel)
        for stara, nowa in zamiany.items():
            t = t.replace(f'{stara}") format("truetype")', f'{nowa}") format("woff2")')
        if rel.endswith(".html"):
            t, n = cta_landmark(t)
            if n == 0 and 'class="cta-bar"' in t:
                raise Blad(f"{rel}: pasek CTA o nieoczekiwanej budowie")
            raport["cta_landmark"] += n
        if rel in ("index.html", "en/index.html"):   # strona główna PL i EN (ta sama fotografia; ścieżki względne)
            pref = "../" * rel.count("/")
            stary = f'src="{pref}{HERO}"'
            if t.count(stary) != 1:
                raise Blad(f"{rel}: nie znaleziono zdjęcia HERO")
            t = t.replace(stary, f'src="{pref}{HERO}" srcset="{", ".join(pref + s for s in srcset)}" sizes="{HERO_SIZES}"')
            raport.setdefault("hero_strony", []).append(rel)
        if rel == ".htaccess":
            t = reguly_404(t).rstrip("\r\n") + "\n" + HTACCESS_NAGLOWKI
            z_mapa = [r for r in mapa.STRONY if os.path.isfile(os.path.join(pub, r))
                      and 'class="mapa-iframe"' in czytaj(os.path.join(pub, r)).decode("utf-8")]
            if z_mapa:
                t = mapa.htaccess(t)
        if rel.endswith((".html", ".css", ".js")):
            uzyte |= {ord(c) for c in t if ord(c) > 31}
        zapisz(p, t.encode("utf-8"))

    # kontrole wyniku
    for znaki, zrodlowe in pokrycie:
        brak = (uzyte & zrodlowe) - znaki
        if brak:
            raise Blad("znaki użyte w witrynie, a pominięte w podzbiorze: " + " ".join(f"U+{c:04X}" for c in sorted(brak)))
    istniejace = set(pliki(pub))
    bledy = []
    for rel in istniejace:
        if rel.endswith(".css"):
            for u in re.findall(r'url\(\s*["\']?([^"\')]+)', czytaj(os.path.join(pub, rel)).decode("utf-8")):
                if not u.startswith(("data:", "#", "http")) and os.path.normpath(os.path.join(os.path.dirname(rel), u)).replace("\\", "/") not in istniejace:
                    bledy.append(f"{rel}: brak zasobu {u}")
        if rel.endswith(".html"):
            t = czytaj(os.path.join(pub, rel)).decode("utf-8")
            if ".ttf" in t or "<!--" in t:
                bledy.append(f"{rel}: pozostałość .ttf lub komentarza")
    if bledy:
        raise Blad("\n".join(bledy))

    sumy = [f"{hashlib.sha256(czytaj(os.path.join(pub, r))).hexdigest()}  {r}" for r in sorted(istniejace)]
    zapisz(os.path.join(wynik, "manifest.sha256"), ("\n".join(sumy) + "\n").encode("utf-8"))
    zapisz(os.path.join(wynik, "raport.json"), json.dumps(raport, ensure_ascii=False, indent=2).encode("utf-8"))
    return raport


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("wejscie", help="katalog public_html kandydata z generatora")
    a.add_argument("wynik", help="NOWY katalog wyniku (public_html, manifest.sha256, raport.json)")
    o = a.parse_args()
    try:
        r = optymalizuj(o.wejscie, o.wynik)
    except Blad as e:
        print("BŁĄD:", e, file=sys.stderr)
        return 2
    for n, c in r["czcionki"].items():
        print(f"czcionka {c['z']}: {c['bajty_przed']} -> {n}: {c['bajty_po']} B, {c['znaki']} znaków")
    print("HERO:", ", ".join(f"{os.path.basename(n)} {b} B" for n, b in r["hero"].items()))
    print(f"OK: pasek CTA jako <nav> na {r['cta_landmark']} stronach; komentarze usunięte z {len(r['komentarze_usuniete_z'])} plików -> {o.wynik}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
