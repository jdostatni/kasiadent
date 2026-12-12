"""Mapa Google na Kontakcie PL i EN – wariant A (D-304, D-177): jedno źródło współrzędnych, ramki, trasy i wyjątku CSP.

Używają: generator produkcyjny (wstaw), optymalizuj.py (htaccess) i kontrola_wydania.py. Ramka ładuje się bez kliknięcia
(loading="lazy"); publiczne uruchomienie wymaga rozstrzygnięcia prawnego (docs/MAPA_GOOGLE.md).
"""
import html
import re

PUNKT = "54.595130,18.361061"   # D-304: pinezka i cel trasy
TRASA = "https://www.google.com/maps/dir/?api=1&destination=54.595130%2C18.361061"
# Kod „Udostępnij → Umieszczanie mapy” z Map Google dla punktu 54.595130, 18.361061 (odczyt 2026-12-12); zmienny jest tylko język.
# Fragment !2z… to zakodowany zapis stopniowy punktu (54°35'42.5"N 18°21'39.8"E), który Google pokazuje na karcie.
RAMKA = ("https://www.google.com/maps/embed?pb=!1m17!1m12!1m3!1d2311.5030556795186!2d18.361061!3d54.59513!2m3!1f0!2f0!3f0"
         "!3m2!1i1024!2i768!4f13.1!3m2!1m1!2zNTTCsDM1JzQyLjUiTiAxOMKwMjEnMzkuOCJF!5e0!3m2!1s{j}!2s{j}!4v1797100244994!5m2!1s{j}!2s{j}")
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
