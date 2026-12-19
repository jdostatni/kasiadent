# Zapytanie do Hostido – kopie zapasowe, logi i przekierowanie poczty (ARCHIWALNE – NIE WYSYŁAĆ)

> **D-308 (2026-12-14):** tego zapytania nie wysyłamy i nie jest ono warunkiem publikacji. Poniższy tekst zostaje wyłącznie jako historia.

Wersja rozszerzona 2026-12-12 na podstawie decyzji PP-2 i PP-3 właściciela (`docs/archiwum/POLITYKA_PRYWATNOSCI_PROPOZYCJA.md`, pkt 2). Zastępuje wersję z 2026-12-06.

**Przed wysłaniem:** dopisać podpis. Nazwy pakietu nie ma w dokumentacji, dlatego wiadomość prosi Hostido o jej podanie. Najlepiej wysłać ją przez Panel Klienta albo z adresu przypisanego do konta – wtedy Hostido od razu rozpozna usługę. Wysyła właściciel lub Claude po osobnym poleceniu.

**Zmiany względem poprzedniej wersji:** pięć nowych pytań (4–8); pytanie 1 nie zakłada już wyłączenia katalogu z kopii, bo właściciel woli kopie standardowe (PP-2); pytanie 3 obejmuje też zakres i zabezpieczenia kopii, bo od nich zależy warunek PP-2. Po przeglądzie dodano pytanie 9 o umowę powierzenia – wykracza poza pięć pytań z PP-3, można je usunąć przed wysłaniem.

---

Temat: Kopie zapasowe, logi, poczta i powierzenie danych – konto host126812

Dzień dobry,

przygotowujemy politykę prywatności strony gabinetu, która będzie działać na koncie host126812 (domena techniczna host126812.xce.pl). Chcemy podać w niej prawdziwe okresy przechowywania danych, dlatego prosimy o odpowiedzi dotyczące naszego konta oraz o podanie nazwy pakietu, z którego korzystamy.

Na koncie, poza katalogiem public_html, będzie plik bazy SQLite (zwykły plik, nie baza MySQL). Zawiera krótkotrwałe dane techniczne zabezpieczeń formularza kontaktowego, usuwane po 24 godzinach. Nie zawiera treści wiadomości ani adresów IP w jawnej postaci.

Kopie zapasowe:

1. Rozważamy pozostawienie tego pliku w standardowych kopiach JetBackup. Czy w razie potrzeby można wyłączyć z nich wybrany katalog – w panelu lub przez zgłoszenie?
2. Czy z kopii wykonanych wcześniej można usunąć wybrany plik lub katalog? Jeśli nie, kiedy takie kopie są usuwane?
3. Jak długo na naszym pakiecie przechowywane są kopie codzienne i tygodniowe, co dokładnie obejmują, gdzie się znajdują (kraj; czy na terenie EOG) i jak są zabezpieczone (szyfrowanie, dostęp)?

Serwer i logi:

4. Czy serwer, na którym działa nasze konto (strona i poczta), znajduje się w Polsce?
5. Baza wiedzy podaje okresy przechowywania logów: WWW 14 dni, WAF ModSecurity 4 tygodnie, SMTP 6 miesięcy. Czy dotyczą one naszego konta? Jakie dane zapisują logi poczty?
6. Czy logi zapory ModSecurity mogą zawierać treść pól wysyłanych przez formularz na stronie? Jeśli tak, czy można to wyłączyć dla naszego konta?

Poczta:

7. Jeżeli adres w naszej domenie będzie tylko przekierowany na adres zewnętrzny, bez skrzynki, czy na serwerze zostanie kopia wiadomości? Jak działa przekierowanie, gdy skrzynka o tym adresie istnieje?
8. Jak długo przechowywane są kopie zapasowe skrzynek e-mail?

Powierzenie danych:

9. Czy zawierają Państwo z klientami umowę powierzenia przetwarzania danych osobowych (art. 28 RODO)? Jeśli tak, jak ją zawrzeć lub gdzie jest jej treść, jaka jest pełna nazwa i adres podmiotu przetwarzającego i czy korzystają Państwo z dalszych podwykonawców, w tym spoza EOG?

Z góry dziękujemy za odpowiedź.

Z poważaniem
[podpis]
