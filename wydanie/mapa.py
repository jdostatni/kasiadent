"""Mapa Google na Kontakcie PL i EN (D-304, D-350, D-356, D-177): jedno źródło wizytówki, współrzędnych, ramki, trasy i wyjątku CSP.

Używają: generator produkcyjny (wstaw), optymalizuj.py (htaccess) i kontrola_wydania.py. Ramka ładuje się bez kliknięcia
(loading="lazy"); publiczne uruchomienie wymaga rozstrzygnięcia prawnego (docs/MAPA_GOOGLE.md).
"""
import html
import re

# D-350: cel mapy, trasy, odnośników i hasMap to oficjalna wizytówka Google „dr KASIA DENT”.
WIZYTOWKA = "https://maps.app.goo.gl/8yiQ3aqN8kJ4ZjHu9"   # odnośniki w content/kontakt_*.md i pierwsza-wizyta_*.md
PUNKT = "54.595177,18.360979"   # pinezka wizytówki przy wejściu do B33 (potwierdzona przez właściciela 28.12.2026)
TRASA = ("https://www.google.com/maps/dir/?api=1&destination=dr%20KASIA%20DENT%2C%20Osadnicza%203%2FB33%2C%2084-240%20Reda"
         "&destination_place_id=ChIJ18oj5Jq7_UYRNTClejzzyik")
# Ramka wskazuje wizytówkę identyfikatorem (nie wyszukiwaną nazwą); współrzędne ustalają tylko widok i skalę.
# D-356: Google dobiera przybliżenie z !1d i wysokości ramki – 1650 daje 17 przy 420 i 500 px (od 640 px szerokości)
# oraz 16 przy 360 px (telefon pionowo). Zachowanie nieudokumentowane: po zmianie tej liczby lub wysokości ramki sprawdzić oba.
# !5m2 wymusza język strony; bez niego interfejs ramki ma język przeglądarki.
MIEJSCE = "0x46fdbb9ae423cad7%3A0x29caf33c7aa53035"
RAMKA = ("https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d1650!2d18.3609789!3d54.5951767!3m2!1i1024!2i768!4f13.1"
         "!3m3!1m2!1s" + MIEJSCE + "!2sdr%20KASIA%20DENT!5e0!3m2!1s{j}!2spl!5m2!1s{j}!2spl")
STRONY = {   # tytuł PL i nagłówki: WZORZEC_KONTAKTU pkt 4 i generator EN
    "kontakt.html": ("pl", "Mapa dojazdu", "Mapa dojazdu do gabinetu dr KASIA DENT"),
    "en/contact.html": ("en", "Location map", "Map showing the dr KASIA DENT dental practice"),
}
_SZKIC = re.compile(r'<section class="kontakt-mapa".*?</section>', re.S)
_TRASA_A = re.compile(r'(<a class="[^"]*\bkdj-trasa\b[^"]*" href=")[^"]*(")')


def adres_ramki(jezyk):
    return RAMKA.format(j=jezyk)


def wstaw(rel, t):
    """Zastępuje szkic mapy ramką i ustawia odnośnik przycisku trasy. Błąd, gdy strona nie ma dokładnie po jednym z nich."""
    jezyk, naglowek, tytul = STRONY[rel]
    nl = "\r\n" if "\r\n" in t else "\n"
    sekcja = nl.join(('<section class="kontakt-mapa" aria-labelledby="mapa-tytul">',
                      f'    <h2 class="visually-hidden" id="mapa-tytul">{naglowek}</h2>',
                      f'    <iframe class="mapa-iframe" src="{html.escape(adres_ramki(jezyk))}" title="{tytul}" loading="lazy" '
                      'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>',
                      "  </section>"))
    t, n = _SZKIC.subn(lambda m: sekcja, t)
    t, k = _TRASA_A.subn(lambda m: m.group(1) + html.escape(TRASA) + m.group(2), t)
    if n != 1 or k != 1:
        raise ValueError(f"{rel}: oczekiwano jednej sekcji mapy i jednego przycisku trasy ({n}, {k})")
    return t


def htaccess(t):
    """Dopisuje CSP z frame-src Google wyłącznie dla stron Kontakt; pozostałe strony zachowują frame-src 'none'."""
    csp = re.findall(r'Header always set Content-Security-Policy "([^"]*)"', t)
    if len(csp) != 1 or "frame-src 'none'" not in csp[0]:
        raise ValueError(".htaccess: oczekiwano jednej polityki CSP z frame-src 'none'")
    nl = "\r\n" if "\r\n" in t else "\n"
    nowa = csp[0].replace("frame-src 'none'", "frame-src https://www.google.com")
    return t + nl.join(("", "<IfModule mod_headers.c>", r'<FilesMatch "^(kontakt|contact)\.html$">',
                        f'Header always set Content-Security-Policy "{nowa}"', "</FilesMatch>", "</IfModule>", ""))
