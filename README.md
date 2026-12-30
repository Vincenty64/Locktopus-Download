![Locktopus Morph X — Personal Cryptographic Data Protection System](Docs/Locktopus.svg)

🇵🇱 **Polski** · 🇬🇧 [English](README.en.md)

[**Pobierz**](#pobieranie) · [Ochrona](#ochrona-danych) · [Funkcje](#najważniejsze-funkcje) · [Bezpieczeństwo PDF](#model-bezpieczeństwa-zakres-ochrony-i-dobre-praktyki) · [Opis techniczny](#opis-techniczny--technical-guide) · [Słowniki](#słowniki)

**Locktopus Morph X** łączy szyfrowany sejf na dokumenty z menedżerem haseł dla Windows i Androida. To Ty wybierasz, gdzie przechowujesz plik DAT, jak go odblokowujesz i gdzie trzymasz kopię zapasową.

**Locktopus nie wymaga połączenia z internetem.** [Praca offline](#prywatność-i-praca-offline)

## Pobieranie

[![Pobierz Locktopus (Windows x64 · ZIP)](Docs/Windows-PL.svg)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.6.0-R1-download/Locktopus-Morph-X-4.6.0-R1-Windows-x64.zip) [![Pobierz Locktopus (Android 11+ · APK)](Docs/Android-PL.svg)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.6.0-R1-download/Locktopus-Morph-X-4.6.0-R1-Android.apk)

**Wersja 4.6.0** · [Wydanie R1 na GitHubie](https://github.com/Vincenty64/Locktopus-Download/releases/latest) · [Sumy kontrolne SHA-256](SHA256.txt)

- **Windows x64 (R1)** — jeśli brakuje środowiska .NET Desktop Runtime 10 x64, zainstaluj je. Rozpakuj całą zawartość archiwum ZIP do jednego folderu i uruchom z niego plik EXE. [Instrukcja Windows](Instrukcja-Windows.txt)
- **Android 11 lub nowszy (R1)** — otwórz plik APK na urządzeniu arm64-v8a lub x86_64. Instrukcję znajdziesz w aplikacji pod nazwą **README**.

**Przed aktualizacją wykonaj kopię pliku DAT.** Porównaj sumę kontrolną pakietu z wartością podaną dla jego nazwy.

## Nowości w 4.6.0 R1

**MorphSignature** pozwala podpisać zapisany sejf, bazę haseł lub kopię. Wybierz **Konfiguracja → Podpisy cyfrowe → MorphSignature**. Utwórz klucz, otwórz zapisany plik .msk i wybierz **Podpisz DAT**. Odbiorcy przekaż DAT razem z plikiem .sig. Zachowaj .msk wyłącznie dla siebie. Po zmianie DAT podpisz go ponownie. Podpisywanie automatycznych kopii możesz włączyć do najbliższej blokady.

Aby zweryfikować plik, wybierz **Sprawdź DAT** i wskaż oba pliki. Przed dodaniem klucza do zaufanych potwierdź jego odcisk z nadawcą przez inny kanał. Poprawny podpis może dotyczyć starszej kopii. Aby cofnąć zaufanie, w Windows zaznacz odcisk na liście, a w Androidzie wybierz **Cofnij zaufanie** pod odciskiem.

Przy zapisie wpisu program ostrzega o powtórzeniu hasła lub sekretu TOTP. Obie aplikacje korzystają z KeePassXC.Kdbx 0.5.3, a Windows także z libsodium 1.0.23.

### Jak sprawdzić pobrany pakiet

1. Pobierz [SHA256.txt](SHA256.txt) i [SHA256.sig](SHA256.sig) z tego samego wydania. W zaufanej instalacji wybierz **Sprawdź wydanie**, aby zweryfikować oba podpisy, ML-DSA-44 i SLH-DSA-SHA2-128s.
2. Oblicz SHA-256 pobranego APK lub ZIP. W Windows użyj polecenia `Get-FileHash .\plik.zip -Algorithm SHA256`, wpisując właściwą nazwę pliku. Porównaj cały wynik z odpowiednim wierszem zweryfikowanej listy. Jeśli się różnią, nie instaluj pakietu.

[Klucz publiczny wydawcy](Locktopus-PublicKey.txt) · Odcisk SHA-256 po zdekodowaniu klucza z Base64 potwierdź niezależnym kanałem

`1C62972B1A8C354469312A3BFD18F3AB33CC2E9F7369FFBAFE592074054CA05A`

## Najważniejsze funkcje

- 🔒 **Sejf** — przechowuj skany umów, zdjęcia i inne dokumenty w zaszyfrowanym pliku.
- 🔑 **Baza haseł** — grupuj konta, dodawaj adresy stron, własne pola i załączniki. Jeśli historia jest włączona, możesz sprawdzić wcześniejsze wartości pól.
- 🎲 [**Generatory**](#generator-haseł-i-morphtrainer) — twórz hasła i frazy ze słów, łącz sylaby w MorphSyllable lub układaj krótkie historie w MorphPhrase.
- ⏱ **Kody TOTP** — generuj czasowe kody logowania. Jeśli zapiszesz sekret TOTP i hasło do konta razem, otwarcie bazy daje dostęp do obu.
- 📂 **Import KDBX** — przenieś wpisy z bazy KeePassXC lub KeePassDX. Zachowaj oryginał do czasu sprawdzenia wpisów i załączników.

## Prywatność i praca offline

Szyfrowanie i odszyfrowywanie danych odbywa się na Twoim urządzeniu. Gdy plik DAT i potrzebne klucze masz pod ręką, możesz bez dostępu do internetu otwierać sejf, edytować bazę haseł, generować hasła i kody TOTP oraz tworzyć lokalne kopie zapasowe.

### Otwieranie strony z wpisu

Samo zapisanie adresu URL lub wyświetlenie wpisu w bazie haseł nie powoduje połączenia z witryną. Aby przejść na stronę, wybierz **Otwórz** obok adresu w Windows lub **Otwórz stronę** na Androidzie.

Locktopus przekazuje systemowi **pełny adres URL**. Windows otwiera go w domyślnej przeglądarce, a Android w przeglądarce lub aplikacji przypisanej do danego linku. To ona obsługuje połączenie z witryną.

Locktopus nie dołącza do adresu loginu, hasła, kodu TOTP ani notatek z pozostałych pól wpisu i nie wypełnia automatycznie formularza logowania. Jeśli sam adres zawiera poufne informacje, na przykład jednorazowy token logowania, trafią one wraz z nim do aplikacji otwierającej link.

Funkcja obsługuje adresy `https://` i `http://`. Przy nieszyfrowanym połączeniu HTTP Locktopus wyświetla ostrzeżenie i prosi o potwierdzenie. Przed wpisaniem hasła sprawdź nazwę domeny i upewnij się, że strona korzysta z HTTPS.

## Ochrona danych

### Ochrona pliku i otwartej sesji

- **Dostęp do bazy.** Argon2id przetwarza hasło z losową solą. Zależnie od profilu możesz wymagać także pliku klucza lub określonej liczby udziałów. HKDF wyprowadza osobne klucze do różnych zadań.
- **Szyfrowanie i integralność.** XChaCha20-Poly1305 szyfruje treść i pozwala wykryć zmiany chronionych danych. Podczas pełnej weryfikacji program sprawdza również drzewo skrótów BLAKE2b.
- **Morph Memory Shield.** Podczas pracy program chroni klucze sesji i przechowuje w pamięci wybrane pola, m.in. loginy, hasła i notatki, w postaci zaszyfrowanej. Wyświetlanie, edycja i kopiowanie wymagają chwilowego odszyfrowania wartości. Hasło skopiowane do schowka lub dokument wyeksportowany z sejfu wymaga osobnej ochrony.
- **Ochrona okien w Windows.** W konfiguracji możesz włączyć ochronę przed zrzutami i nagrywaniem ekranu. Jej skuteczność zależy od systemu i narzędzia do przechwytywania obrazu.

### Zrzuty ekranu w Androidzie

Wybierz **Konfiguracja → Prywatność i schowek → Zrzuty ekranu**, ustaw tryb i zapisz zmiany.

- **Blokuj zawsze** — domyślnie aplikacja używa mechanizmu Androida `FLAG_SECURE`, aby ograniczyć zrzuty i nagrywanie ekranu.
- **Zezwalaj w tej sesji** — możesz zrobić zrzut, a blokada wróci po zablokowaniu aplikacji, przejściu do innej aplikacji lub wyłączeniu ekranu.
- **Zezwalaj na stałe** — zgoda pozostaje aktywna również po ponownym uruchomieniu aplikacji. Aby przywrócić ochronę, wybierz **Blokuj zawsze** i zapisz zmiany.

**Oba tryby zezwalające umożliwiają także nagrywanie widocznych haseł, kodów i dokumentów.** Do prezentacji programu używaj fikcyjnych danych.

### Jak działa schemat podziału sekretu Adiego Shamira?

Możesz utworzyć **od 2 do 255 udziałów** dodatkowego klucza i ustalić, ile z nich potrzeba do otwarcia pliku. W wariancie **3 z 5** podajesz hasło i wybierasz dowolne trzy różne udziały z tego samego zestawu.

[Jak działa podział sekretu? Przykłady, wykresy i konfiguracja](Docs/Shamir-PL.md)

### Kalibracja Argon2id na urządzeniu

W **Konfiguracji** możesz zmierzyć czas obliczeń na danych próbnych. Na podstawie pomiaru i wybranego czasu docelowego program proponuje liczbę przebiegów Argon2id. Ty decydujesz, czy zastosować wynik.

Jeśli korzystasz z komputera i telefonu, sprawdź ustawienia także na słabszym urządzeniu. Zmiana profilu w konfiguracji nie zmienia parametrów wcześniej zapisanych plików.

### Dziennik zdarzeń

Po włączeniu rejestrowania możesz sprawdzić, kiedy dodano wpis, zmieniono jego pola lub przeniesiono go do kosza. Szyfrowany dziennik lokalny przechowuje do **250 ostatnich zdarzeń**.

Może zawierać nazwy i lokalizacje plików, tytuły wpisów oraz nazwy zmienionych pól. Unikaj umieszczania haseł i innych sekretów w tych nazwach.

### MorphRecovery — odzyskiwanie dostępu

W zabezpieczeniach otwartego sejfu lub bazy wybierz **MorphRecovery**. Zapisz karty w PDF lub je wydrukuj, dokończ aktywację i przeprowadź próbę odzyskiwania bez zmiany hasła.

MorphRecovery tworzy losowy sekret odzyskiwania, niezależny od hasła. Dla sejfu i umieszczonej w nim bazy przygotuj oddzielne zestawy kart.

- **Standard** — jedna karta zawiera cały sekret. Do odzyskania dostępu wystarczą ta karta i odpowiadający jej plik DAT, nawet jeśli przy zwykłym otwieraniu używasz hasła i kilku udziałów.
- **Shamir** — każda karta zawiera jeden udział w sekrecie odzyskiwania. Jeśli już otwierasz plik za pomocą udziałów, program przyjmuje tę samą liczbę kart i ten sam próg. W pozostałych przypadkach wybierasz je samodzielnie.

Jeśli chcesz zachować dostęp po utracie jednej karty, wybierz próg niższy od liczby kart. Przy ustawieniu „3 z 3” potrzebujesz wszystkich trzech.

**Przykład „2 z 3”.** Jedną kartę trzymasz w domowym sejfie, drugą w skrytce bankowej, a trzecią powierzasz zaufanej osobie. Jeśli zgubisz pierwszą kartę, dwie pozostałe nadal wystarczą. Zadziała każda para. Dwie kopie tej samej karty liczą się jako jeden udział.

**Jak przechowywać karty?** Każdy, kto ma plik DAT i wymaganą liczbę kart, może ustawić nowe hasło bez znajomości poprzedniego. Przechowuj karty oddzielnie. Jeśli jeden PDF zawiera cały zestaw, osoba z dostępem do niego ma już wszystkie udziały.

Przy zwykłym otwieraniu pliku udziały wymagane przez profil ochrony są dodatkowym zabezpieczeniem obok hasła. Karty MorphRecovery tworzą osobny zestaw przeznaczony do odzyskiwania dostępu.

> [!IMPORTANT]
> Po aktywacji kart wykonaj nową kopię DAT. Karty pozwalają odzyskać dostęp do zachowanego pliku. Nie odtworzą utraconych dokumentów. Program nie oferuje centralnego resetu hasła.

## Jak działa baza w sejfie?

Możesz zacząć od samej bazy haseł. Jeśli chcesz mieć skany dokumentów i dane logowania w jednym pliku, umieść bazę w sejfie i zabezpiecz ją osobnym hasłem.

![Przykład dwóch warstw ochrony. Pierwsze hasło otwiera sejf Dom.dat z dokumentami, drugie otwiera umieszczoną w nim bazę haseł.](Docs/Vault-PL.svg)

Po otwarciu sejfu **Dom.dat** masz dostęp do dokumentów. Baza wewnętrzna pozostaje zablokowana do chwili, gdy odblokujesz ją osobno.

Jeśli dodasz do sejfu istniejącą bazę, powstanie jej kopia. Edycja tej kopii zmienia plik sejfu, a oryginał zachowuje wcześniejszą zawartość.

**Praca na dwóch urządzeniach.** Przenieś aktualny plik DAT na drugie urządzenie i zapewnij sobie dostęp do wymaganych kluczy. Sama instalacja aplikacji nie przenosi danych. Przed kolejną edycją sprawdź, czy otwierasz ostatnio zapisaną kopię.

## Generator haseł i MorphTrainer

Jeśli zwykle kopiujesz hasło do formularza logowania, możesz wylosować ciąg **od 16 do 64 znaków**. Gdy często wpisujesz hasło ręcznie, wybierz frazę złożoną z **4–50 słów**. W obu trybach program korzysta z kryptograficznego generatora liczb losowych.

**MorphSyllable** łączy sylaby w wymawialne słowa. **MorphPhrase** buduje krótkie historie. Możesz wybrać język i styl, ustawić liczbę zdań i słów, zmienić separator oraz dodać cyfry lub znak specjalny.

Przy wyniku zobaczysz ocenę w bitach, która zależy od sposobu losowania. Pozwala ona porównać ustawienia generatora.

**MorphTrainer** pomaga zapamiętać wybrane hasło. Najpierw oglądasz je w całości, potem ćwiczysz odtwarzanie kolejnych fragmentów, a na końcu wpisujesz cały tekst z pamięci.

Zachowaj wielkość liter i rzeczywiste spacje. Odstępy dodane przez trenera dla czytelności pomiń.

## Funkcje zaawansowane

Rozwiń wybrany temat, aby sprawdzić, które ustawienia warto dobrać do swoich urządzeń i sposobu pracy.

<details>
<summary><strong>Zaawansowana ochrona danych</strong> · Profile, maskowanie rozmiaru DAT i wymiana kluczy</summary>

**Wybór profilu.** Zanim utworzysz sejf lub bazę, zdecyduj, czego będziesz potrzebować do otwierania pliku.

| Profil | Wymagania |
|---|---|
| Standard | Wystarczy hasło. |
| Zaawansowany | Oprócz hasła potrzebujesz pliku klucza lub udziałów. |
| Maksymalny, Ultra, Extreme | Potrzebujesz hasła i wymaganej liczby udziałów. Każdy kolejny profil zwiększa wymagania dotyczące pamięci i czasu otwierania. |
| Własny | Samodzielnie dobierasz parametry ochrony. |

**Maskowanie rozmiaru DAT.** Program może uzupełniać plik wolnym miejscem, aby utrudnić oszacowanie ilości danych. Plik może rosnąć skokowo, na przykład co 16 MiB, albo od początku zajmować ustaloną pojemność. System nadal pokazuje jego nazwę, rozmiar i czas modyfikacji.

**Pełna wymiana kluczy.** Jeśli podejrzewasz, że ktoś poznał hasło i skopiował plik lub klucz, możesz ponownie zaszyfrować dane z użyciem nowych kluczy. Przed operacją wykonaj kopię i zapewnij wolne miejsce. Starsze kopie nadal można otworzyć za pomocą pasujących do nich danych dostępu.

</details>

<details>
<summary><strong>Bezpieczeństwo aktywnej sesji</strong> · Windows Hello, biometria, blokada i schowek</summary>

**Odblokowywanie na urządzeniu.** Po otwarciu pliku zwykłą metodą możesz skonfigurować Windows Hello na komputerze lub biometrię na Androidzie, jeśli pozwalają na to urządzenie i profil ochrony. Dostęp do bazy wewnątrz sejfu ustaw osobno. Przed zmianą urządzenia sprawdź, czy umiesz otworzyć plik hasłem i wymaganymi kluczami.

**Automatyczna blokada.** Ustaw, jak szybko program ma się zablokować po przejściu do innej aplikacji. W Windows możesz dodatkowo włączyć blokadę po odłączeniu wybranego nośnika klucza.

**Schowek i widoczność hasła.** Dostosuj czas wyświetlania hasła i zasady kopiowania. Android może opóźnić czyszczenie schowka do powrotu do aplikacji. Jeśli system wcześniej zakończy jej działanie, skopiowana wartość może pozostać w schowku.

**Stan ochrony.** W Windows sprawdzisz między innymi, czy system pozwolił zablokować bufory kluczy w pamięci. Przy ostrzeżeniu otwórz zabezpieczenia konkretnego pliku i przeczytaj komunikat.

</details>

<details>
<summary><strong>Kopie zapasowe, integralność i przenoszenie danych</strong> · Kopia podróżna, rewizje i zapis przyrostowy</summary>

**Automatyczne kopie.** W Windows w sekcji „Kopie i kontrola zapisu” możesz włączyć kopię przed każdą zmianą i wskazać folder docelowy. Sprawdź, czy potrafisz otworzyć zapisaną kopię na drugim urządzeniu.

**Kopia podróżna.** Wybierz potrzebne konta i utwórz osobny plik DAT z własnymi danymi dostępu. Zawiera on nazwy, kategorie, loginy, hasła i adresy stron. Jeśli logowanie wymaga kodów jednorazowych, zapewnij sobie do nich osobny dostęp. Zachowaj pełną kopię bazy.

**Rewizje i integralność.** Numer rewizji pomaga ustalić kolejność zapisów, a kontrola integralności wykrywa uszkodzenia. Starsza kopia też może przejść kontrolę. Jeśli na telefonie i komputerze wprowadzono różne zmiany, zachowaj oba pliki pod osobnymi nazwami i porównaj wpisy przed nadpisaniem danych.

**Zapis przyrostowy.** Program może ponownie wykorzystać niezmienione zaszyfrowane fragmenty DAT. Pełna wymiana kluczy wymaga zapisania całości. Dostawca chmury może przesłać cały plik nawet po drobnej zmianie.

**Weryfikacja pakietu Windows.** Wybierz **Konfiguracja → System → Sprawdź pakiet ZIP**. Porównaj wynik z [sumą kontrolną](SHA256.txt) dla całego pobranego archiwum. Plik EXE ma inną sumę.

</details>

<details>
<summary><strong>Zarządzanie hasłami</strong> · Wyszukiwanie, historia, kosz i eksport KDBX</summary>

**Organizacja wpisów.** Korzystaj z kategorii, tagów, ulubionych i terminów. W Windows naciśnij **Ctrl+F** i wpisz na przykład `#dom`, `login:anna` lub `url:example.org`, aby zawęzić wyniki.

**Historia i kosz.** Jeśli omyłkowo zmienisz wartość pola, sprawdź historię wpisu. Usunięte wpisy znajdziesz w koszu do czasu jego opróżnienia. Przywrócenie dawnych wartości pól nie przywraca poprzedniej treści załączników.

**Eksport KDBX.** Aby przenieść dane do KeePassXC lub KeePassDX, wyeksportuj bazę do KDBX. Eksport obejmuje aktywne wpisy, grupy i pola własne. Historia, kosz, tagi Morph, ulubione i terminy pozostają w źródłowej bazie DAT. Przed przekazaniem pliku sprawdź również notatki i pola własne.

</details>

<a id="architektura-bezpieczeństwa"></a>

## Model bezpieczeństwa, zakres ochrony i dobre praktyki

**Locktopus Morph X 4.6.0 R1 · Windows x64 i Android · 17 stron**

Co zrobić po utracie telefonu, ujawnieniu karty MorphRecovery lub konflikcie kopii DAT? Poradnik pomaga ocenić, co ktoś mógł odczytać i które dane dostępu warto zmienić w pierwszej kolejności.

Znajdziesz w nim dwa przykłady rozmieszczenia udziałów Shamira, próbę odzyskania dostępu bez głównego urządzenia i listę kontrolną. Poradnik opisuje granice ochrony w wersji R1. Nie stanowi niezależnego audytu bezpieczeństwa.

[**Pobierz PDF po polsku**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Security-4.6.0-R1-PL.pdf) · [Download the English PDF](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Security-4.6.0-R1-EN.pdf)

## Opis techniczny / Technical guide

**Wydanie 4.6.0 R1 · Windows x64 i Android · 27 stron**

Anna tworzy bazę na laptopie i otwiera ją na telefonie. Jak program sprawdza hasło do DAT, skoro nie zapisuje jego treści? Na tym przykładzie krok po kroku poznasz rolę soli, Argon2id i klucza głównego. Dowiesz się też, czym różni się zmiana hasła od pełnej wymiany kluczy i jak przećwiczyć odzyskiwanie dostępu na fikcyjnych danych.

[**Pobierz PDF po polsku**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.6.0-PL.pdf) · [Download the English PDF](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.6.0-EN.pdf)

## Słowniki

[**Pobierz sześć słowników (ZIP)**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.6.0-R1-download/Locktopus-Slowniki.zip) · [Sumy kontrolne słowników](Slowniki/SHA256.txt)

Po rozpakowaniu wybierz w aplikacji plik TXT odpowiedni dla generatora. Słowniki możesz też potraktować jako **wzory do tworzenia własnych**. Skopiuj przykład, dodaj słowa lub sylaby i zapisz plik w UTF-8. W MorphPhrase zachowaj nazwy kategorii i średniki, na przykład `kto;latarnik`.

- **MorphPhrase – historie** · [PL · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphPhrase-PL-500.txt) · [EN · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphPhrase-EN-500.txt)
- **MorphSyllable – sylaby** · [PL · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphSyllable-PL-500.txt) · [EN · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphSyllable-EN-500.txt)
- **Zwykłe frazy** · [Phrase_pl.txt](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/Phrase_pl.txt) · [Phrase_en.txt](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/Phrase_en.txt)

## Autor i licencja

Autorem programu i właścicielem praw do niego jest **Witold Parafiniuk**. Program jest bezpłatny do prywatnego, niekomercyjnego użytku domowego. Użytek zarobkowy, firmowy lub zawodowy wymaga zgody autora. Składniki innych autorów podlegają własnym licencjom.

Kod źródłowy nie jest publiczny. Dostęp do wglądu można uzyskać od autora.

Locktopus Morph X nie był dotąd poddany niezależnemu audytowi bezpieczeństwa.
