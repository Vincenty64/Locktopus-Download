# Poufne zgłaszanie podatności

[**Zgłoś podatność prywatnie na GitHubie**](https://github.com/Vincenty64/Locktopus-Download/security/advisories/new) · [English](#report-a-vulnerability-privately)

Jeśli podejrzewasz, że błąd w Locktopus Morph X może ujawnić dane, umożliwić nieuprawniony dostęp lub naruszyć integralność plików, użyj prywatnego formularza. Dotyczy to aplikacji Windows i Android, formatu DAT, mechanizmów odzyskiwania oraz plików udostępnianych do pobrania. Możesz zgłosić także samo podejrzenie.

**Nie publikuj szczegółów w Issues, komentarzach ani publicznych repozytoriach.** Zgłoszenie przez formularz trafia do opiekunów repozytorium i nie pojawia się na publicznej liście błędów.

## Jak przesłać zgłoszenie

1. Zaloguj się na GitHubie i otwórz [prywatny formularz](https://github.com/Vincenty64/Locktopus-Download/security/advisories/new). Możesz też wejść na [stronę Security](https://github.com/Vincenty64/Locktopus-Download/security) i wybrać **Report a vulnerability**.
2. Podaj wersję i rewizję Locktopusa, system operacyjny i jego wersję. W przypadku podejrzanej paczki podaj nazwę pliku, adres pobrania i, jeśli ją znasz, sumę SHA-256.
3. Opisz, czego oczekujesz, co faktycznie się stało i jakie dane mogą być zagrożone. Jeśli znasz kroki odtworzenia, opisz je na przykładzie fikcyjnych danych. Do zgłoszenia nie potrzebujesz działającego kodu demonstracyjnego.
4. Wyślij formularz. Dalsze informacje przekazuj w tym samym prywatnym wątku.

**Nie przesyłaj prawdziwych plików DAT ani KDBX, haseł, kluczy prywatnych, plików klucza, udziałów Shamira, kart MorphRecovery, sekretów TOTP ani zrzutów pamięci.** Przed dodaniem zrzutu ekranu lub fragmentu dziennika usuń dane osobowe, nazwy kont i ścieżki do plików.

Jeśli formularz jest niedostępny, w publicznym Issues możesz poprosić wyłącznie o kontakt w sprawie bezpieczeństwa. Pomiń opis problemu i załączniki. Poczekaj na ustalenie prywatnego kanału.

## Co dalej

Opiekun projektu może poprosić o dodatkowe informacje w prywatnym zgłoszeniu. Prosimy o uzgodnienie terminu ujawnienia szczegółów, aby użytkownicy mogli wcześniej zabezpieczyć dane lub zainstalować poprawkę.

Jeśli chcesz jedynie sprawdzić pobraną aplikację, skorzystaj z [instrukcji weryfikacji wydania](Docs/Weryfikacja-pakietu-PL.md). W razie niezgodności podpisu lub sumy wstrzymaj instalację.

---

# Report a vulnerability privately

[**Submit a private report on GitHub**](https://github.com/Vincenty64/Locktopus-Download/security/advisories/new) · [Polski](#poufne-zgłaszanie-podatności)

Use the private form if you suspect that an issue in Locktopus Morph X could expose data, allow unauthorized access or compromise file integrity. This includes Windows and Android, the DAT format, recovery mechanisms and release downloads. You can report a suspected issue even if you have not confirmed it.

**Do not post details in public issues, comments or repositories.** Reports sent through the form go to the repository maintainers and do not appear in the public issue tracker.

## How to submit a report

1. Sign in to GitHub and open the [private form](https://github.com/Vincenty64/Locktopus-Download/security/advisories/new). You can also go to [Security](https://github.com/Vincenty64/Locktopus-Download/security) and select **Report a vulnerability**.
2. Include the Locktopus version and revision, operating system and OS version. For a suspicious download, include the file name, download URL and SHA-256 hash if available.
3. Describe what you expected, what happened and which data may be at risk. If you know how to reproduce the issue, describe the steps using dummy data. A working proof of concept is optional.
4. Submit the form and use the same private thread for follow-up information.

**Do not send real DAT or KDBX files, passwords, private keys, key files, Shamir shares, MorphRecovery cards, TOTP secrets or memory dumps.** Remove personal details, account names and file paths from screenshots and log excerpts.

If the form is unavailable, you may open a public issue solely to request a security contact. Leave out all technical details and attachments until a private channel is available.

## What happens next

The maintainer may ask for more information in the private thread. Please coordinate disclosure so users have time to protect their data or install a fix before details are published.

To check a download, see [release verification](Docs/Verify-download-EN.md). If a signature or checksum does not match, pause installation.
