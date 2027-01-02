# Jak sprawdzić pobrany pakiet (opcjonalnie)

**Do instalacji wystarczy ZIP dla Windows albo APK dla Androida.** Pozostałe pliki służą do weryfikacji. Możesz pominąć te kroki. Jeśli chcesz sprawdzić pakiet, zrób to przed rozpakowaniem ZIP lub instalacją APK.

## 1. Czy pobrany plik jest zgodny z opublikowaną sumą?

1. Otwórz [SHA256.txt](../SHA256.txt) dla tego samego wydania. Znajdź wiersz z dokładną nazwą pobranego pliku.
2. Skopiuj **64 znaki** z początku tego wiersza, bez nazwy pliku. To oczekiwana suma kontrolna SHA-256.
3. Wybierz jeden z poniższych sposobów.

**Windows · Sprawdź ZIP w Locktopusie**

1. W zaufanej instalacji otwórz **Konfiguracja → System → Sprawdź pakiet ZIP**.
2. Wklej 64 znaki z wiersza dotyczącego ZIP w pliku SHA256.txt.
3. Kliknij **Wybierz ZIP i sprawdź** i wskaż pobrane archiwum przed rozpakowaniem. Locktopus sam obliczy sumę i porówna ją z wklejoną wartością.

**Na telefonie z Androidem możesz sprawdzić APK**

Jeśli masz już zaufaną instalację Locktopusa, wybierz **Bezpieczeństwo → Sprawdź pakiet APK**. Wklej sumę, naciśnij **Wskaż APK** i wybierz pobrany plik. Program sam porówna wartości. Przy pierwszej instalacji możesz sprawdzić APK na komputerze z Windows lub użyć zaufanego narzędzia do obliczania SHA-256 na telefonie.

<details>
<summary>Pierwsza instalacja bez Locktopusa? Sprawdź ZIP lub APK w PowerShell</summary>

Otwórz PowerShell w folderze z pobranym plikiem. Wykonaj polecenie dla swojego pliku. Jeśli przeglądarka zmieniła jego nazwę, popraw ją w poleceniu.

```powershell
(Get-FileHash -LiteralPath '.\Locktopus-Morph-X-4.7.0-R7-Windows-x64.zip' -Algorithm SHA256).Hash
```

```powershell
(Get-FileHash -LiteralPath '.\Locktopus-Morph-X-4.7.0-R7-Android.apk' -Algorithm SHA256).Hash
```

Porównaj wszystkie 64 znaki wyniku z sumą z listy. Wielkość liter nie ma znaczenia.

</details>

- **Sumy są zgodne** — pobrany plik odpowiada pozycji na liście. Samo porównanie nie potwierdza, kto opublikował listę.
- **Sumy się różnią** — nie instaluj pakietu. Sprawdź wersję i nazwę pliku, a następnie pobierz go ponownie ze [strony wydania](https://github.com/Vincenty64/Locktopus-Download/releases/latest).

## 2. Czy wydawca podpisał listę sum?

Jeśli masz już zaufaną instalację Locktopusa z funkcją MorphSignature, możesz dodatkowo sprawdzić pochodzenie samej listy.

1. Z tego samego [wydania](https://github.com/Vincenty64/Locktopus-Download/releases/latest) pobierz **SHA256.txt** oraz **SHA256.sig**.
2. Wybierz **Konfiguracja → Podpisy cyfrowe → MorphSignature → Sprawdź wydanie**.
3. Wskaż najpierw **SHA256.txt**, a następnie **SHA256.sig**.
4. Prawidłowy wynik potwierdza podpis wydawcy pod listą. Sprawdź też sam ZIP lub APK zgodnie z punktem 1. Jeśli podpis jest błędny lub weryfikacja się nie udała, wstrzymaj instalację do czasu wyjaśnienia przyczyny.

**Do czego służy [Locktopus-PublicKey.txt](../Locktopus-PublicKey.txt)?** To klucz publiczny wydawcy dla osób, które chcą niezależnie sprawdzić podpis. Locktopus zna już odcisk tego klucza. Nie musisz go pobierać ani importować, tworzyć własnego klucza czy otwierać sejfu.

<details>
<summary>Odcisk klucza wydawcy do niezależnej weryfikacji</summary>

Potwierdź ten odcisk przez inny zaufany kanał. Jest to SHA-256 klucza publicznego po zdekodowaniu z Base64. Suma pliku tekstowego i sumy pakietów aplikacji mają inne wartości.

`1C62972B1A8C354469312A3BFD18F3AB33CC2E9F7369FFBAFE592074054CA05A`

</details>

[Wróć do pobierania](../README.md#pobieranie)
