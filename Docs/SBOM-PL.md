# Licencje i wykaz komponentów 4.7.0 R7

[Strona główna](../README.md) · [English](SBOM-EN.md)

## Jak przeczytać licencję w aplikacji

1. W Windows rozpakuj cały ZIP, zachowując dokumenty i katalog **licenses**. Na Androidzie zainstaluj APK, który zawiera teksty licencji.
2. Otwórz **Readme**. Na dole wybierz **Licencje komponentów zewnętrznych**.
3. Rozwiń nazwę biblioteki. Zobaczysz jej zastosowanie i oryginalny tekst licencji. Nie musisz otwierać sejfu ani łączyć się z internetem.

Obie aplikacje korzystają z BouncyCastle.Cryptography, KeePassXC.Kdbx i ZXing.Net. W Windows znajdziesz również noty libsodium i Rust. Na Androidzie dodano dokumenty .NET Mono, .NET for Android i System.IO.Hashing oraz zaktualizowano notę BouncyCastle.

## Co pobrać do weryfikacji

- [Wykaz komponentów i licencji (PDF)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/Locktopus-SBOM.pdf) opisuje zakres kontroli, zależności i pochodzenie zasobów. Na pierwszej stronie są sumy SHA-256 paczek.
- [Windows (JSON)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/SBOM-Windows.json) i [Android (JSON)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/SBOM-Android.json) to wykazy w formacie CycloneDX 1.6. Pole **metadata.component** identyfikuje paczkę. Listy **components** i **dependencies** opisują elementy oraz ich powiązania.
- [Licencje i noty dostawców (TXT)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/THIRD-PARTY-NOTICES.txt) zawierają oryginalne teksty obu platform.
- [Sumy SHA-256](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/SHA256.txt) i [podpis manifestu](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.7.0-R7-download/SHA256.sig) obejmują obie aplikacje oraz cztery wymienione pliki dokumentacji i oba teksty licencji 1.1. [Jak sprawdzić pobrane pliki](Weryfikacja-pakietu-PL.md).

## Pochodzenie zasobów

Wszystkie elementy graficzne i słowniki zostały przygotowane przez sztuczną inteligencję w ramach projektu Locktopus Morph X. Szczegóły znajdują się na stronie 4 PDF.

Wykaz nie potwierdza braku podatności. Oddzielny pakiet dodatkowych słowników nie wchodzi w zakres wykazu.

[Warunki korzystania z Locktopusa](Licencja-PL.md)
