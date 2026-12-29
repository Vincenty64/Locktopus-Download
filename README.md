![Locktopus Morph X — Personal Cryptographic Data Protection System](Docs/Locktopus.svg)

**Polski** · [English](README.en.md)　 |　 [Pobierz](#pobieranie) · [Generator](#generator-haseł-i-morphtrainer) · [Ochrona](#ochrona-danych) · [Dokumentacja](#opis-techniczny--technical-guide) · [Słowniki](#słowniki)

**Locktopus Morph X** łączy szyfrowany sejf na dokumenty z menedżerem haseł dla Windows i Androida. To Ty wybierasz, gdzie przechowujesz plik DAT, jak go odblokowujesz i gdzie trzymasz kopię zapasową.

Możesz zacząć od samej bazy haseł. Jeśli chcesz mieć skany dokumentów i dane logowania w jednym pliku, umieść bazę w sejfie i zabezpiecz ją osobnym hasłem.

## Pobieranie

**Wersja 4.5.2** · [Wydanie na GitHubie](https://github.com/Vincenty64/Locktopus-Download/releases/latest) · [Sumy kontrolne SHA-256](SHA256.txt)

| Platforma | Pakiet | Jak zacząć |
|---|---|---|
| Windows x64 | [**Pobierz ZIP**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-download/Locktopus-Morph-X-4.5.2-R1-Windows-x64.zip) | Zainstaluj .NET Desktop Runtime 10 x64. Rozpakuj cały folder i uruchom plik EXE. |
| Android 11 lub nowszy | [**Pobierz APK**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-download/Locktopus-Morph-X-4.5.2-Android.apk) | Otwórz APK na urządzeniu arm64-v8a lub x86_64. |

Przed aktualizacją wykonaj kopię pliku DAT. Porównaj sumę pobranego pakietu z wartością dla jego nazwy. [Instrukcja Windows](Instrukcja-Windows.txt) zawiera opis pierwszego uruchomienia. Na Androidzie wybierz **README** w aplikacji.

<!-- download-counts -->
**Pobrania tego wydania** · Android APK **0** · Windows ZIP **0** · Słowniki ZIP **0**

GitHub zlicza pobrania załączników. Wyniki odświeżamy co godzinę.
<!-- download-counts -->

## Co możesz przechowywać?

| Funkcja | Przykład zastosowania |
|---|---|
| 🔒 **Sejf** | Przechowuj skany umów, zdjęcia i inne dokumenty w zaszyfrowanym pliku. |
| 🔑 **Baza haseł** | Grupuj konta, dodawaj adresy stron, własne pola i załączniki. W historii wpisu sprawdzisz wcześniejsze wartości pól. |
| 🎲 **Generatory** | Twórz hasła i frazy ze słów, łącz sylaby w MorphSyllable lub układaj krótkie historie w MorphPhrase. |
| ⏱ **Kody TOTP** | Generuj czasowe kody logowania. Jeśli zapiszesz sekret TOTP i hasło do konta razem, otwarcie bazy daje dostęp do obu. |
| 📂 **Import KDBX** | Przenieś wpisy z bazy KeePassXC lub KeePassDX. Zachowaj oryginał do czasu sprawdzenia wpisów i załączników. |

## Generator haseł i MorphTrainer

Jeśli zwykle kopiujesz hasło do formularza logowania, możesz wylosować ciąg **od 16 do 64 znaków**. Gdy często wpisujesz hasło ręcznie, wybierz frazę złożoną z **4–50 słów**. W obu trybach program korzysta z kryptograficznego generatora liczb losowych.

**MorphSyllable** łączy sylaby w wymawialne słowa. **MorphPhrase** buduje krótkie historie. Możesz wybrać język i styl, ustawić liczbę zdań i słów, zmienić separator oraz dodać cyfry lub znak specjalny. Przy wyniku zobaczysz ocenę w bitach, która zależy od sposobu losowania. Pozwala ona porównać ustawienia generatora.

**MorphTrainer** pomaga zapamiętać wybrane hasło. Najpierw oglądasz je w całości, potem ćwiczysz odtwarzanie kolejnych fragmentów, a na końcu wpisujesz cały tekst z pamięci. Zachowaj wielkość liter i rzeczywiste spacje. Odstępy dodane przez trenera dla czytelności pomiń.

## Jak działa baza w sejfie?

![Przykład dwóch warstw ochrony. Pierwsze hasło otwiera sejf Dom.dat z dokumentami, drugie otwiera umieszczoną w nim bazę haseł.](Docs/Vault-PL.svg)

Po otwarciu sejfu **Dom.dat** masz dostęp do dokumentów. Baza wewnętrzna pozostaje zablokowana do chwili, gdy odblokujesz ją osobno. Jeśli dodasz do sejfu istniejącą bazę, powstanie jej kopia. Edycja tej kopii zmienia plik sejfu, a oryginał zachowuje wcześniejszą zawartość.

**Praca na dwóch urządzeniach.** Przenieś aktualny plik DAT na drugie urządzenie i zapewnij sobie dostęp do wymaganych kluczy. Sama instalacja aplikacji nie przenosi danych. Przed kolejną edycją sprawdź, czy otwierasz ostatnio zapisaną kopię.

## Ochrona danych

### Kalibracja Argon2id na urządzeniu

W **Konfiguracji** możesz zmierzyć czas obliczeń na danych próbnych. Na podstawie pomiaru i wybranego czasu docelowego program proponuje liczbę przebiegów Argon2id. Ty decydujesz, czy zastosować wynik. Jeśli korzystasz z komputera i telefonu, sprawdź ustawienia także na słabszym urządzeniu. Zmiana profilu w konfiguracji nie zmienia parametrów wcześniej zapisanych plików.

### Ochrona pliku i otwartej sesji

- **Dostęp do bazy.** Argon2id przetwarza hasło z losową solą. Zależnie od profilu możesz wymagać także pliku klucza lub określonej liczby udziałów. HKDF wyprowadza osobne klucze do różnych zadań.
- **Szyfrowanie i integralność.** XChaCha20-Poly1305 szyfruje treść i pozwala wykryć zmiany chronionych danych. Podczas pełnej weryfikacji program sprawdza również drzewo skrótów BLAKE2b.
- **Morph Memory Shield.** Podczas pracy program chroni klucze sesji i przechowuje w pamięci wybrane pola, m.in. loginy, hasła i notatki, w postaci zaszyfrowanej. Wyświetlanie, edycja i kopiowanie wymagają chwilowego odszyfrowania wartości. Hasło skopiowane do schowka lub dokument wyeksportowany z sejfu wymaga osobnej ochrony.
- **Ochrona przed przechwytywaniem ekranu.** Na Androidzie aplikacja korzysta z mechanizmu `FLAG_SECURE`. W systemie Windows możesz włączyć ochronę okien. Funkcje te ograniczają widoczność poufnych danych na zrzutach ekranu i nagraniach. Ich skuteczność zależy od systemu i narzędzia do przechwytywania obrazu.

### Dziennik zdarzeń

Po włączeniu rejestrowania możesz sprawdzić, kiedy dodano wpis, zmieniono jego pola lub przeniesiono go do kosza. Szyfrowany dziennik lokalny przechowuje do **250 ostatnich zdarzeń**. Może zawierać nazwy i lokalizacje plików, tytuły wpisów oraz nazwy zmienionych pól. Unikaj umieszczania haseł i innych sekretów w tych nazwach.

### MorphRecovery — odzyskiwanie dostępu

W zabezpieczeniach otwartego sejfu lub bazy wybierz **MorphRecovery**. Zapisz karty w PDF lub je wydrukuj, dokończ aktywację i przeprowadź próbę odzyskiwania bez zmiany hasła. Możesz użyć karty Standard lub zestawu kart w schemacie Shamira. Przy ustawieniu „2 z 3” wystarczą dwie różne karty z tego samego zestawu. Dla sejfu i bazy wewnętrznej przygotuj oddzielne zestawy.

> [!IMPORTANT]
> Po aktywacji kart wykonaj nową kopię DAT. Karty pozwalają odzyskać dostęp do zachowanego pliku. Nie odtworzą utraconych dokumentów. Program nie oferuje centralnego resetu hasła.

## Opis techniczny / Technical guide

**Wydanie 4.5.2 · Windows x64 R1 i Android · 12 stron**

Jak program zapisuje hasło do konta i czym różni się ono od hasła do bazy? Przewodnik pokazuje drogę wpisu od formularza do pliku DAT. Zawiera też ćwiczenie, które pozwala sprawdzić zapis i odzyskiwanie na fikcyjnych danych.

[**Pobierz PDF po polsku**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.5.2-PL.pdf) · [Download the English PDF](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.5.2-EN.pdf)

## Słowniki

[**Pobierz sześć słowników (ZIP)**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-download/Locktopus-Slowniki.zip) · [Sumy kontrolne słowników](Slowniki/SHA256.txt)

Po rozpakowaniu wybierz w aplikacji plik TXT odpowiedni dla generatora. Słowniki możesz też potraktować jako **wzory do tworzenia własnych**. Skopiuj przykład, dodaj słowa lub sylaby i zapisz plik w UTF-8. W MorphPhrase zachowaj nazwy kategorii i średniki, na przykład `kto;latarnik`.

| Generator | Polski | Angielski |
|---|---|---|
| MorphPhrase – historie | [PL · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphPhrase-PL-500.txt) | [EN · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphPhrase-EN-500.txt) |
| MorphSyllable – sylaby | [PL · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphSyllable-PL-500.txt) | [EN · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphSyllable-EN-500.txt) |
| Zwykłe frazy | [Phrase_pl.txt](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/Phrase_pl.txt) | [Phrase_en.txt](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/Phrase_en.txt) |

## Autor i licencja

Autorem programu i właścicielem praw do niego jest **Witold Parafiniuk**. Program jest bezpłatny do prywatnego, niekomercyjnego użytku domowego. Użytek zarobkowy, firmowy lub zawodowy wymaga zgody autora. Składniki innych autorów podlegają własnym licencjom.
