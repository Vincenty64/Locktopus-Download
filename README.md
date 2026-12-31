![Locktopus Morph X — Personal Cryptographic Data Protection System](Docs/Locktopus.svg)

<!-- download-counts -->
**Pobrania tego wydania** · Android APK **0** · Windows ZIP **0** · Słowniki ZIP **0**

GitHub zlicza pobrania załączników tego wydania. Licznik odświeża się mniej więcej co godzinę.
<!-- download-counts -->

🇵🇱 **Polski** · 🇬🇧 [English](README.en.md)

[**Pobierz**](#pobieranie) · [Podpisy cyfrowe](#morphsignature--podpisy-cyfrowe) · [Ochrona](#ochrona-danych) · [Funkcje](#najważniejsze-funkcje) · [Bezpieczeństwo PDF](#model-bezpieczeństwa-zakres-ochrony-i-dobre-praktyki) · [Opis techniczny](#opis-techniczny--technical-guide) · [Słowniki](#słowniki)

**Locktopus Morph X** łączy szyfrowany sejf na dokumenty z menedżerem haseł dla Windows i Androida. To Ty wybierasz, gdzie przechowujesz plik DAT, jak go odblokowujesz i gdzie trzymasz kopię zapasową.

**Locktopus nie wymaga połączenia z internetem.** [Praca offline](#prywatność-i-praca-offline)

## Nowości w 4.7.0 R3

Po wybraniu **Otwórz tylko do odczytu** możesz przeglądać i kopiować dane. W tej sesji zablokowane są również zmiany ustawień podpisu, biometrii i Windows Hello. Kolor kontrolki na kafelku informuje o ostatnim wyniku sprawdzenia podpisu.

[Poznaj nowości i zobacz, jak korzystać z MorphSignature](Docs/Nowosci-4.7.0-R3-PL.md)

## Pobieranie

[![Pobierz Locktopus (Windows x64 · ZIP)](Docs/Windows-PL.svg)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R3-download/Locktopus-Morph-X-4.7.0-R3-Windows-x64.zip) [![Pobierz Locktopus (Android 11+ · APK)](Docs/Android-PL.svg)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R3-download/Locktopus-Morph-X-4.7.0-R3-Android.apk)

**Wersja 4.7.0** · [Wydanie R3 na GitHubie](https://github.com/Vincenty64/Locktopus-Download/releases/latest)

Windows x64 wymaga środowiska .NET Desktop Runtime 10, a Android wersji 11 lub nowszej. Przed aktualizacją wykonaj kopię plików DAT.

[Instalacja i aktualizacja krok po kroku](Docs/Instalacja-PL.md) · [Opcjonalna weryfikacja pakietu](Docs/Weryfikacja-pakietu-PL.md)

## Najważniejsze funkcje

W sejfie przechowasz dokumenty, a w bazie haseł uporządkujesz konta, załączniki oraz kody jednorazowe. Sam wybierasz miejsce zapisu plików.

[Poznaj możliwości sejfu i bazy haseł](Docs/Funkcje-PL.md)

## Prywatność i praca offline

Locktopus działa bez internetu. Zobacz, kiedy otwarcie strony lub dostęp do folderu w chmurze wymaga użycia innej aplikacji lub usługi.

[Jak działa praca offline](Docs/Prywatnosc-PL.md)

## Ochrona danych

Wybierz sposób odblokowywania danych i przygotuj plan odzyskania dostępu. Karty odzyskiwania przechowuj oddzielnie od pliku DAT.

[Konfiguracja dostępu, blokady i odzyskiwania](Docs/Ochrona-PL.md)

## MorphSignature – podpisy cyfrowe

Jak sprawdzić, czy sejf na telefonie jest dokładnie tym plikiem, który podpisano na komputerze? MorphSignature pozwala sprawdzić zgodność pliku DAT z podpisem i rozpoznać zaufany klucz. Możesz to robić ręcznie lub przy każdym otwarciu sejfu albo bazy.

[**Instrukcja krok po kroku — tworzenie kluczy, podpisywanie, kontrolki i odzyskiwanie dostępu**](Docs/MorphSignature-PL.md)

## Jak działa baza w sejfie?

Bazę haseł możesz przechowywać razem z powiązanymi dokumentami. Najpierw otwierasz sejf, a potem odblokowujesz bazę jej własnymi danymi dostępu.

[Jak korzystać z bazy wewnątrz sejfu](Docs/Baza-w-sejfie-PL.md)

## Generator haseł i MorphTrainer

Wylosuj hasło, krótką historię lub ciąg sylab. W MorphTrainer możesz ćwiczyć odtwarzanie hasła z pamięci.

[Jak wybrać generator i ćwiczyć zapamiętywanie](Docs/Generator-PL.md)

## Funkcje zaawansowane

Dostosuj profil ochrony, maskowanie rozmiaru i ustawienia sesji. Zarządzaj kopiami zapasowymi, historią wpisów i wymianą danych przez KDBX.

[Przewodnik po ustawieniach zaawansowanych](Docs/Zaawansowane-PL.md)

## Model bezpieczeństwa, zakres ochrony i dobre praktyki

Poradnik na 18 stronach wyjaśnia, jak postąpić po utracie telefonu, ujawnieniu karty odzyskiwania lub wykryciu konfliktu kopii DAT.

[**Pobierz PDF po polsku**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Security-4.7.0-R3-PL.pdf) · [Download the English PDF](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Security-4.7.0-R3-EN.pdf)

## Opis techniczny / Technical guide

Na przykładzie bazy utworzonej na laptopie i otwieranej na telefonie poznasz działanie Argon2id, szyfrowania i podpisów cyfrowych. Przewodnik ma 28 stron.

[**Pobierz PDF po polsku**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.7.0-PL.pdf) · [Download the English PDF](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.7.0-EN.pdf)

## Słowniki

[**Pobierz sześć słowników (ZIP)**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R3-download/Locktopus-Slowniki.zip) · [Sumy kontrolne słowników](Slowniki/SHA256.txt)

Sześć polskich i angielskich słowników pozwala losować frazy, historie i sylaby. Możesz też wykorzystać je jako wzory własnych list.

[Formaty słowników i pojedyncze pliki](Docs/Slowniki-PL.md)

## Autor i licencja

Autorem programu jest **Witold Parafiniuk**. Prywatny, niekomercyjny użytek domowy jest bezpłatny. Użytek firmowy lub zawodowy wymaga zgody autora. Program nie przeszedł niezależnego audytu bezpieczeństwa.

[Warunki licencji i dostęp do kodu](Docs/Licencja-PL.md)
