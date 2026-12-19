# Zgłoszenie do Hostido – klucze DKIM (nie wysłane)

Wysyła właściciel z panelu Hostido. Nie jest pilne: poczta działa poprawnie.

**Temat:** Niezgodny klucz DKIM w DirectAdmin dla kasiadent.pl (konto host126812)

> Dzień dobry,
>
> poczta domeny kasiadent.pl działa obecnie poprawnie: wiadomość z 19.12.2026 wysłana przez 185.110.48.173 ma w Gmailu SPF, DKIM i DMARC = PASS. Zgłaszam niezgodność, która może spowodować błąd w przyszłości.
>
> - Exim na rheab.hostido.net.pl podpisuje pocztę (selektor x) kluczem, którego część publiczna jest w ns1–ns3.hostido.net.pl (końcówka MOQIDAQAB).
> - DirectAdmin pokazuje dla tej domeny inny klucz publiczny (końcówka cq1wIDAQAB). Po opublikowaniu go w DNS Gmail zwracał DKIM = FAIL (18.12.2026); weryfikacja kryptograficzna potwierdziła, że podpis pochodzi z klucza MOQIDAQAB.
> - DNS domeny obsługuje AfterMarket; publikuję tam klucz MOQIDAQAB.
>
> Proszę o:
> 1. wyrównanie klucza pokazywanego w DirectAdmin z kluczem, którym Exim faktycznie podpisuje;
> 2. potwierdzenie, że klucz używany do podpisywania nie zostanie zmieniony ani wygenerowany na nowo bez wcześniejszej informacji (zewnętrzny DNS trzeba wtedy zaktualizować);
> 3. informację, czy domena dodatkowa drkasiadent.pl (alias) korzysta z tego samego klucza.
>
> Proszę nie przesyłać klucza prywatnego. Dziękuję.
