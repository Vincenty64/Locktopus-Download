# Prywatność i praca offline

Szyfrowanie i odszyfrowywanie danych odbywa się na Twoim urządzeniu. Gdy plik DAT i potrzebne klucze masz pod ręką, możesz bez dostępu do internetu otwierać sejf, edytować bazę haseł, generować hasła i kody TOTP oraz tworzyć lokalne kopie zapasowe.

### Otwieranie strony z wpisu

Samo zapisanie adresu URL lub wyświetlenie wpisu w bazie haseł nie powoduje połączenia z witryną. Aby przejść na stronę, wybierz **Otwórz** obok adresu w Windows lub **Otwórz stronę** na Androidzie.

Locktopus przekazuje systemowi **pełny adres URL**. Windows otwiera go w domyślnej przeglądarce, a Android w przeglądarce lub aplikacji przypisanej do danego linku. To ona obsługuje połączenie z witryną.

Locktopus nie dołącza do adresu loginu, hasła, kodu TOTP ani notatek z pozostałych pól wpisu i nie wypełnia automatycznie formularza logowania. Jeśli sam adres zawiera poufne informacje, na przykład jednorazowy token logowania, trafią one wraz z nim do aplikacji otwierającej link.

Funkcja obsługuje adresy `https://` i `http://`. Przy nieszyfrowanym połączeniu HTTP Locktopus wyświetla ostrzeżenie i prosi o potwierdzenie. Przed wpisaniem hasła sprawdź nazwę domeny i upewnij się, że strona korzysta z HTTPS.

[Wróć do strony głównej](../README.md)
