"""Profile gabinetu na Facebooku i Instagramie oraz wizytówka Google: jedno źródło adresów, ikon w stopce i właściwości sameAs węzła Dentist (D-346, D-347).

Używają: generator produkcyjny (wstaw, SAME_AS) i kontrola_wydania.py (sprawdz). Styl: klasa f-profile w d/style.css (źródła witryny).
To zwykłe odnośniki z ikonami SVG w kodzie strony: bez skryptów, pikseli, osadzeń i zasobów z serwerów Meta i Google.
"""
import json
import re

PROFILE = (("Facebook", "https://www.facebook.com/drkasiadent"), ("Instagram", "https://www.instagram.com/drkasiadent/"),
           ("Google", "https://maps.app.goo.gl/Csd8QziQhVbjAZY76"))   # wizytówka „dr KASIA DENT”; hasMap (D-283) to osobny odnośnik
SAME_AS = [adres for _, adres in PROFILE]
IKONY = {
    "Facebook": '<path fill="currentColor" d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
    "Instagram": '<g fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/>'
                 '<circle cx="12" cy="12" r="4"/></g><circle cx="17" cy="7" r="1.25" fill="currentColor"/>',
    "Google": '<path fill="currentColor" transform="translate(2.4 2.4) scale(.8)" d="M12.48 10.92v3.28h7.84c-.24 1.84-.853 3.187-1.787 4.133-1.147 1.147-2.933 2.4-6.053 2.4'
              '-4.827 0-8.6-3.893-8.6-8.72s3.773-8.72 8.6-8.72c2.6 0 4.507 1.027 5.907 2.347l2.307-2.307C18.747 1.44 16.133 0 12.48 0 5.867 0 .307 5.387.307 12'
              's5.56 12 12.173 12c3.573 0 6.267-1.173 8.373-3.36 2.16-2.16 2.84-5.213 2.84-7.667 0-.76-.053-1.467-.173-2.053H12.48z"/>',
}
ETYKIETY = {"pl": {"Google": "Wizytówka Google"}, "en": {"Google": "Google Business Profile"}}   # pozostałe: nazwa serwisu
TEKSTY = {   # etykieta listy, dopisek dla czytników ekranu (jak przycisk trasy na Kontakcie)
    "pl": ("Profile gabinetu w internecie", "(otwiera się w&nbsp;nowej karcie)"),
    "en": ("Our profiles online", "(opens in a new tab)"),
}
_MARKA = re.compile(r'(<div class="f-col f-brand">(?:(?!</div>).)*</p>)', re.S)
_SLEDZENIE = re.compile(r"connect\.facebook\.net|fbevents|\bfbq\s*\(|fbcdn|cdninstagram|instagram\.com/embed|facebook\.com/(?:tr\b|plugins)|fb-root", re.I)


def blok(jezyk, nl="\n"):
    lista, dopisek = TEKSTY[jezyk]
    w = [f'        <ul class="f-profile" role="list" aria-label="{lista}">']
    for nazwa, adres in PROFILE:
        w.append(f'          <li><a href="{adres}" target="_blank" rel="noopener">'
                 f'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false">{IKONY[nazwa]}</svg>'
                 f'<span class="visually-hidden">{ETYKIETY[jezyk].get(nazwa, nazwa)} {dopisek}</span></a></li>')
    return nl.join(w + ["        </ul>"])


def jezyk(rel):
    return "en" if rel.startswith("en/") else "pl"


def wstaw(rel, t):
    """Dopisuje ikony pod opisem gabinetu w stopce. Błąd, gdy strona nie ma dokładnie jednej kolumny marki albo ma już ikony."""
    nl = "\r\n" if "\r\n" in t else "\n"
    t, n = _MARKA.subn(lambda m: m.group(1) + nl + blok(jezyk(rel), nl), t)
    if n != 1 or t.count('class="f-profile"') != 1:
        raise ValueError(f"{rel}: oczekiwano jednej kolumny marki w stopce bez ikon ({n})")
    return t


def sprawdz(rel, t):
    """Kontrola gotowej strony: komplet ikon, sameAs w każdym węźle Dentist, brak kodu śledzącego i osadzeń Meta."""
    bledy = []
    listy = re.findall(r'<ul class="f-profile".*?</ul>', t, re.S)
    odnosniki = re.findall(r'<a href="([^"]*)" target="_blank" rel="noopener">', listy[0]) if len(listy) == 1 else []
    if odnosniki != SAME_AS:
        bledy.append(f"{rel}: brak lub błędne ikony profili w stopce")
    for d in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try:
            graf = json.loads(d).get("@graph", [])
        except ValueError:
            continue   # zgłasza kontrola danych strukturalnych
        bledy += [f"{rel}: Dentist bez zatwierdzonych profili sameAs" for w in graf if w.get("@type") == "Dentist" and w.get("sameAs") != SAME_AS]
    if _SLEDZENIE.search(t):
        bledy.append(f"{rel}: kod śledzący lub osadzenie Meta")
    return bledy
