![Locktopus Morph X — Personal Cryptographic Data Protection System](Docs/Locktopus.svg)

<!-- download-counts -->
**Pobrania tego wydania** · Android APK **0** · Windows ZIP **0** · Słowniki ZIP **0**

GitHub zlicza pobrania załączników tego wydania. Licznik odświeża się mniej więcej co godzinę.
<!-- download-counts -->

🇵🇱 **Polski** · 🇬🇧 [English](README.en.md)

[**Pobierz**](#pobieranie) · [Film](#locktopus-w-4-minuty) · [Podpisy cyfrowe](#morphsignature--podpisy-cyfrowe) · [Ochrona](#ochrona-danych) · [Funkcje](#najważniejsze-funkcje) · [Bezpieczeństwo PDF](#model-bezpieczeństwa-zakres-ochrony-i-dobre-praktyki) · [Opis techniczny](#opis-techniczny--technical-guide) · [Słowniki](#słowniki)

[SBOM](Docs/SBOM-PL.md) · [Licencje](Docs/Licencja-PL.md) · [Weryfikacja autentyczności wydania](Docs/Weryfikacja-pakietu-PL.md) · [**Zgłaszanie podatności**](SECURITY.md) · [Historia zmian](CHANGELOG.md)

**Locktopus Morph X** łączy szyfrowany sejf na dokumenty z menedżerem haseł dla Windows i Androida. To Ty wybierasz, gdzie przechowujesz plik DAT, jak go odblokowujesz i gdzie trzymasz kopię zapasową.

**Locktopus nie wymaga połączenia z internetem.** [Praca offline](#prywatność-i-praca-offline)

## Nowości w 4.7.0 R7

**R7 wprowadza licencję 1.1.** Po aktualizacji z R6 aplikacja ponownie poprosi o zgodę, ponieważ zmieniły się warunki. Punkty 7 i 8 opisują ryzyko utraty danych, zasady tworzenia kopii oraz zakres i wyjątki od ograniczenia odpowiedzialności autora.

Przed aktualizacją zachowaj niezależną kopię pliku DAT i sprawdź, czy możesz ją otworzyć. Błąd programu lub uszkodzenie pliku mogą uniemożliwić odczyt danych nawet przy prawidłowym haśle i komplecie kluczy.

[Licencja 1.1](Docs/Licencja-PL.md) · [Licencja 1.0 dla R6](https://github.com/Vincenty64/Locktopus-Download/blob/v4.7.0-R6-download/Docs/Licencja-PL.md)

## Locktopus w 4 minuty

Zobacz, jak utworzyć sejf, dodać dokumenty i umieścić w nim bazę haseł. Film pokazuje też generator haseł, podział klucza metodą Shamira, odzyskiwanie dostępu i sprawdzanie podpisów cyfrowych.

[<img src="Docs/Locktopus-Morph-X-PL.jpg" alt="Locktopus w 4 minuty" width="480">](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/Locktopus-Morph-X-PL.mp4)

[**Pobierz film po polsku**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/Locktopus-Morph-X-PL.mp4) · MP4 · Full HD · 04:00 · 22 MB

## Pobieranie

[![Pobierz Locktopus (Windows x64 · ZIP)](Docs/Windows-PL.svg)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/Locktopus-Morph-X-4.7.0-R7-Windows-x64.zip) [![Pobierz Locktopus (Android 11+ · APK)](Docs/Android-PL.svg)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/Locktopus-Morph-X-4.7.0-R7-Android.apk)

**Wersja 4.7.0** · [Wydanie R7 na GitHubie](https://github.com/Vincenty64/Locktopus-Download/releases/latest)

Windows x64 wymaga środowiska .NET Desktop Runtime 10, a Android wersji 11 lub nowszej. Przed aktualizacją wykonaj kopię plików DAT.

> **Windows** — Aplikacja dla Windows nie ma obecnie podpisu Microsoft Authenticode. Przed jej uruchomieniem zalecamy [sprawdzenie sumy SHA-256 archiwum ZIP oraz podpisu cyfrowego manifestu wydania](Docs/Weryfikacja-pakietu-PL.md).

[Instalacja i aktualizacja krok po kroku](Docs/Instalacja-PL.md) · [Weryfikacja pakietu](Docs/Weryfikacja-pakietu-PL.md)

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

Dostosuj profil ochrony, maskowanie rozmiaru i ustawienia sesji. Zarządzaj kopiami zapasowymi, historią wpisów i wymianą danych z programami obsługującymi format KDBX.

[Przewodnik po ustawieniach zaawansowanych](Docs/Zaawansowane-PL.md)

## Model bezpieczeństwa, zakres ochrony i dobre praktyki

Poradnik na 18 stronach wyjaśnia, jak postąpić po utracie telefonu, ujawnieniu karty odzyskiwania lub wykryciu konfliktu kopii DAT.

[**Pobierz PDF po polsku**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Security-4.7.0-R7-PL.pdf) · [Download the English PDF](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Security-4.7.0-R7-EN.pdf)

## Opis techniczny / Technical guide

Na przykładzie bazy utworzonej na laptopie i otwieranej na telefonie poznasz działanie Argon2id, szyfrowania i podpisów cyfrowych. Przewodnik ma 28 stron.

[**Pobierz PDF po polsku**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.7.0-PL.pdf) · [Download the English PDF](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.7.0-EN.pdf)

## Słowniki

[**Pobierz sześć słowników (ZIP)**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/Locktopus-Slowniki.zip) · [Sumy kontrolne słowników](Slowniki/SHA256.txt)

Sześć polskich i angielskich słowników pozwala losować frazy, historie i sylaby. Możesz też wykorzystać je jako wzory własnych list.

[Formaty słowników i pojedyncze pliki](Docs/Slowniki-PL.md)

## Licencje i wykaz komponentów

Wykaz SBOM identyfikuje biblioteki użyte w konkretnym wydaniu i ich zależności. Do instalacji wystarczy ZIP lub APK.

[**SBOM · PDF (PL)**](Locktopus-SBOM.pdf) · [Opis i pliki do pobrania](Docs/SBOM-PL.md)

## Autor i licencja

Autorem programu jest **Witold Parafiniuk**. Prywatny, niekomercyjny użytek domowy jest bezpłatny. Użytek firmowy lub zawodowy wymaga zgody autora. Program nie był jeszcze poddany niezależnemu audytowi bezpieczeństwa.

[Warunki licencji i dostęp do kodu](Docs/Licencja-PL.md)
