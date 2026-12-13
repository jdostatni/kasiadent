"""Mapa Google na Kontakcie PL i EN – wariant A (D-304, D-305, D-177): jedno źródło współrzędnych, ramki, trasy i wyjątku CSP.

Używają: generator produkcyjny (wstaw), optymalizuj.py (htaccess) i kontrola_wydania.py. Ramka ładuje się bez kliknięcia
(loading="lazy"); publiczne uruchomienie wymaga rozstrzygnięcia prawnego (docs/MAPA_GOOGLE.md).
"""
import html
import re

PUNKT = "54.595130,18.361061"   # D-304: dokładny punkt gabinetu i cel przycisku „Wyznacz trasę”
TRASA = "https://www.google.com/maps/dir/?api=1&destination=54.595130%2C18.361061"
# D-305: ramka pyta o kod plus, bo tylko miejsce (nie same współrzędne) ma natywną wizytówkę Google z przyciskami.
# Pinezka stoi w środku komórki kodu (54.5951375, 18.3610469), ok. 1,2 m od PUNKT – odstępstwo dotyczy wyłącznie ramki.
# Docelowo można tu wstawić zweryfikowany Profil Firmy Google z pinezką w PUNKT.
MIEJSCE = "H9W6%2B3C3+Reda"
RAMKA = "https://www.google.com/maps/embed?origin=mfe&pb=!1m3!2m1!1s" + MIEJSCE + "!6i16!3m1!1s{j}!5m1!1s{j}"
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
