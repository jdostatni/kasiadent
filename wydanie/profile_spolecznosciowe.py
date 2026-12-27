"""Profile gabinetu na Facebooku i Instagramie: jedno źródło adresów, ikon w stopce i właściwości sameAs węzła Dentist (D-346).

Używają: generator produkcyjny (wstaw, SAME_AS) i kontrola_wydania.py (sprawdz). Styl: klasa f-profile w d/style.css (źródła witryny).
To zwykłe odnośniki z ikonami SVG w kodzie strony: bez skryptów, pikseli, osadzeń i zasobów z serwerów Meta.
"""
import json
import re

PROFILE = (("Facebook", "https://www.facebook.com/drkasiadent"), ("Instagram", "https://www.instagram.com/drkasiadent/"))
SAME_AS = [adres for _, adres in PROFILE]
IKONY = {
    "Facebook": '<path fill="currentColor" d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
    "Instagram": '<g fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/>'
                 '<circle cx="12" cy="12" r="4"/></g><circle cx="17" cy="7" r="1.25" fill="currentColor"/>',
}
TEKSTY = {   # etykieta listy, dopisek dla czytników ekranu (jak przycisk trasy na Kontakcie)
    "pl": ("Profile w mediach społecznościowych", "(otwiera się w&nbsp;nowej karcie)"),
    "en": ("Social media profiles", "(opens in a new tab)"),
}
_MARKA = re.compile(r'(<div class="f-col f-brand">(?:(?!</div>).)*</p>)', re.S)
_SLEDZENIE = re.compile(r"connect\.facebook\.net|fbevents|\bfbq\s*\(|fbcdn|cdninstagram|instagram\.com/embed|facebook\.com/(?:tr\b|plugins)|fb-root", re.I)


def blok(jezyk, nl="\n"):
    lista, dopisek = TEKSTY[jezyk]
    w = [f'        <ul class="f-profile" role="list" aria-label="{lista}">']
    for nazwa, adres in PROFILE:
        w.append(f'          <li><a href="{adres}" target="_blank" rel="noopener">'
                 f'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false">{IKONY[nazwa]}</svg>'
                 f'<span class="visually-hidden">{nazwa} {dopisek}</span></a></li>')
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
