# Locktopus Morph X 4.5.2

**Locktopus Morph X — Personal Cryptographic Data Protection System · Windows x64 and Android**

## Do czego służy Locktopus Morph X?

Locktopus Morph X pozwala szyfrować prywatne pliki i przechowywać dane logowania na komputerze lub telefonie.

- **Sejf** chroni dokumenty, zdjęcia i inne pliki. Możesz w nim przechowywać na przykład skany umów i dokumentów osobistych.
- **Baza haseł** przechowuje loginy, hasła i kody do kont. Wbudowany generator pomaga tworzyć hasła i frazy.

Możesz korzystać z obu funkcji osobno lub umieścić bazę haseł w sejfie i zabezpieczyć ją drugim hasłem.

Autor programu – Witold Parafiniuk

## Pobieranie i instalacja

<!-- download-counts -->
**Pobrania tego wydania** · Android APK **0** · Windows ZIP **0** · Słowniki ZIP **0**

GitHub zlicza pobrania załączników. Wyniki odświeżamy co godzinę.
<!-- download-counts -->

| System | Pobierz | Instalacja |
|---|---|---|
| Windows x64 | [Pobierz ZIP](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-download/Locktopus-Morph-X-4.5.2-R1-Windows-x64.zip) | Zainstaluj .NET Desktop Runtime 10 x64, rozpakuj cały folder i uruchom plik EXE. |
| Android 11 lub nowszy | [Pobierz APK](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-download/Locktopus-Morph-X-4.5.2-Android.apk) | Otwórz APK na urządzeniu arm64-v8a lub x86_64. |

## Opis techniczny / Technical guide

**Locktopus Morph X 4.5.2 · Windows x64 R1 i Android · 12 stron / pages**

[**Pobierz PDF po polsku**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.5.2-PL.pdf)

Co dzieje się z hasłem podczas tworzenia bazy? Na przykładzie konta pocztowego wyjaśniamy, jak program chroni wpisy w pliku DAT, jak współpracują Argon2id, HKDF i XChaCha20-Poly1305 oraz co można odzyskać za pomocą kart. Na końcu znajdziesz instrukcję sprawdzenia zapisu i odzyskiwania danych w próbnej bazie.

[**Download the English PDF**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.5.2-EN.pdf)

What happens to your password when you create a database? Follow an email account entry into a DAT file to see how Argon2id, HKDF and XChaCha20-Poly1305 work together and what recovery cards can restore. The guide ends with a practical exercise for testing saves and recovery in a sample database.

## Słowniki

Załączone słowniki możesz wykorzystać od razu lub potraktować jako **wzory do tworzenia własnych słowników**. Skopiuj plik TXT odpowiedni dla wybranego generatora, dodaj własne słowa lub sylaby i zapisz plik w kodowaniu UTF-8. Zachowaj układ wpisów z przykładu, w tym nazwy kategorii i średniki w plikach MorphPhrase.

[Pobierz wszystkie słowniki (ZIP)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-download/Locktopus-Slowniki.zip) · [Sumy SHA-256](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/SHA256.txt)

Rozpakuj ZIP i wybierz w aplikacji plik TXT odpowiedni dla generatora. Możesz też pobrać pojedynczy plik z tabeli.

| Generator | Polski | Angielski |
|---|---|---|
| MorphPhrase – historie | [PL · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphPhrase-PL-500.txt) | [EN · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphPhrase-EN-500.txt) |
| MorphSyllable – sylaby | [PL · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphSyllable-PL-500.txt) | [EN · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphSyllable-EN-500.txt) |
| Zwykłe frazy | [Phrase_pl.txt](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/Phrase_pl.txt) | [Phrase_en.txt](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/Phrase_en.txt) |

Przed aktualizacją wykonaj kopię zapasową danych i porównaj SHA-256 pobranego pliku z [sumami kontrolnymi](SHA256.txt).

[Instrukcja Windows](Instrukcja-Windows.txt) • Na Androidzie otwórz README w aplikacji.

Program jest bezpłatny do prywatnego, niekomercyjnego użytku domowego. Użytek zarobkowy, firmowy lub zawodowy wymaga zgody autora.
