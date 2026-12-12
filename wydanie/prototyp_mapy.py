"""PROTOTYP mapy Google na Kontakcie PL i EN (D-105, D-177, D-220) – tylko do oceny lokalnej, NIE do wdrożenia.

Użycie:  python prototyp_mapy.py <public_html wydania> <nowy katalog> [--wariant bezposredni|zgoda]

Kopiuje wydanie i wstawia sekcję mapy na końcu <main> strony Kontakt (PL i EN); CSP z frame-src dla Google tylko na tych stronach.
  bezposredni – iframe ładowany od razu (loading="lazy"), jak w D-177; wymaga rozstrzygnięcia prawnego,
  zgoda       – lokalny element zastępczy, iframe dopiero po kliknięciu (D-220 pkt 3); bez zapisu w przeglądarce.
Źródeł, generatorów i wydania wejściowego nie zmienia.
"""
import argparse
import html
import re
import shutil
from pathlib import Path

ADRES = "ul.+Osadnicza+3/B33,+84-240+Reda"   # adres z content/kontakt_pl.md; bez współrzędnych i identyfikatorów
EMBED = "https://www.google.com/maps/embed?origin=mfe&pb=!1m3!2m1!1s{adres}!6i16!3m1!1s{j}!5m1!1s{j}"
ODNOSNIK = "https://maps.app.goo.gl/B5bpqWvXZUWoikfg8"   # zatwierdzony odnośnik (content/kontakt_*.md)
TEKSTY = {   # naglowek i tytul_pl: WZORZEC_KONTAKTU pkt 4; pozostałe to PROPOZYCJE do akceptacji
    "kontakt.html": dict(j="pl", naglowek="Mapa dojazdu", tytul="Mapa dojazdu do gabinetu dr KASIA DENT", baza="",
                         info="Po wyświetleniu mapy Twoja przeglądarka połączy się z serwerami Google.", przycisk="Pokaż mapę",
                         link="Otwórz w Google Maps", nowa="(otwiera się w&nbsp;nowej karcie)"),
    "en/contact.html": dict(j="en", naglowek="Location map", tytul="Map showing the dr KASIA DENT dental practice", baza="../",
                            info="Showing the map connects your browser to Google servers.", przycisk="Show map",
                            link="Open in Google Maps", nowa="(opens in a new tab)"),
}
CSS = """.mapa-zgoda { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 1rem; text-align: center;
  height: var(--kontakt-mapa-wys); padding: 1.5rem; background: #eef1f5; }
.mapa-zgoda p { margin: 0; max-width: 34rem; }
.mapa-zgoda[hidden], .mapa-zgoda button[hidden] { display: none; }
"""
JS = """document.querySelectorAll('.mapa-zgoda').forEach(function (z) {
  var p = z.querySelector('button');
  p.hidden = false;
  p.addEventListener('click', function () {
    var i = z.parentNode.querySelector('template').content.firstElementChild.cloneNode(true);
    z.parentNode.appendChild(i);
    z.hidden = true;
    i.focus();
  });
});
"""


def iframe(t, lazy=True):
    src = html.escape(EMBED.format(adres=ADRES, j=t["j"]))
    return (f'<iframe class="mapa-iframe" src="{src}" title="{t["tytul"]}"{" loading=\"lazy\"" if lazy else ""} '
            'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>')


def sekcja(t, wariant):
    srodek = iframe(t)
    if wariant == "zgoda":   # przycisk widoczny dopiero po uruchomieniu skryptu; bez JS zostaje odnośnik
        srodek = (f'<div class="mapa-zgoda"><p>{t["info"]}</p>\n      <button type="button" class="btn btn-primary" hidden>{t["przycisk"]}</button>\n'
                  f'      <a href="{ODNOSNIK}" target="_blank" rel="noopener">{t["link"]}<span class="visually-hidden"> {t["nowa"]}</span></a></div>\n'
                  f'    <template>{iframe(t, lazy=False)}</template>')
    return (f'  <section class="kontakt-mapa" aria-labelledby="mapa-tytul">\n    <h2 class="visually-hidden" id="mapa-tytul">{t["naglowek"]}</h2>\n'
            f'    {srodek}\n  </section>\n\n')


def main():
    a = argparse.ArgumentParser()
    a.add_argument("zrodlo")
    a.add_argument("cel")
    a.add_argument("--wariant", choices=("bezposredni", "zgoda"), default="bezposredni")
    x = a.parse_args()
    zr, cel = Path(x.zrodlo), Path(x.cel)
    if cel.exists():
        raise SystemExit(f"katalog docelowy istnieje: {cel}")
    shutil.copytree(zr, cel)
    for rel, t in TEKSTY.items():
        p = cel / rel
        s = p.read_bytes().decode("utf-8")
        nl = "\r\n" if "\r\n" in s else "\n"
        if "kontakt-mapa" in s or s.count("</main>") != 1:
            raise SystemExit(f"{rel}: nieoczekiwana struktura strony")
        s = s.replace("</main>", sekcja(t, x.wariant).replace("\n", nl) + "</main>")
        if x.wariant == "zgoda":
            s = s.replace("</head>", f'<link rel="stylesheet" href="{t["baza"]}assets/css/mapa-zgoda.css">{nl}'
                          f'<script src="{t["baza"]}assets/js/mapa-zgoda.js" defer></script>{nl}</head>', 1)
        p.write_bytes(s.encode("utf-8"))
    if x.wariant == "zgoda":
        (cel / "assets/css/mapa-zgoda.css").write_text(CSS, encoding="utf-8", newline="\n")
        (cel / "assets/js/mapa-zgoda.js").write_text(JS, encoding="utf-8", newline="\n")
    h = cel / ".htaccess"
    s = h.read_bytes().decode("utf-8")
    csp = re.findall(r'Header always set Content-Security-Policy "([^"]*)"', s)
    if len(csp) != 1 or "frame-src 'none'" not in csp[0]:
        raise SystemExit(".htaccess: nie znaleziono jednej polityki CSP z frame-src 'none'")
    nowa = csp[0].replace("frame-src 'none'", "frame-src https://www.google.com")
    nl = "\r\n" if "\r\n" in s else "\n"
    s += (f'{nl}# PROTOTYP mapy: ramka Google dozwolona wyłącznie na stronach Kontakt{nl}<IfModule mod_headers.c>{nl}'
          f'<FilesMatch "^(kontakt|contact)\\.html$">{nl}Header always set Content-Security-Policy "{nowa}"{nl}</FilesMatch>{nl}</IfModule>{nl}')
    h.write_bytes(s.encode("utf-8"))
    print(f"OK: prototyp „{x.wariant}” -> {cel}")


if __name__ == "__main__":
    main()
