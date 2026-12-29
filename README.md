![Locktopus Morph X — Personal Cryptographic Data Protection System](Docs/Locktopus.svg)

🇵🇱 **Polski** · 🇬🇧 [English](README.en.md)

[**Pobierz**](#pobieranie) · [Ochrona](#ochrona-danych) · [Funkcje](#najważniejsze-funkcje) · [Bezpieczeństwo PDF](#architektura-bezpieczeństwa) · [Opis techniczny](#opis-techniczny--technical-guide) · [Słowniki](#słowniki)

**Locktopus Morph X** łączy szyfrowany sejf na dokumenty z menedżerem haseł dla Windows i Androida. To Ty wybierasz, gdzie przechowujesz plik DAT, jak go odblokowujesz i gdzie trzymasz kopię zapasową.

**Locktopus nie wymaga połączenia z internetem.** [Praca offline](#prywatność-i-praca-offline)

## Pobieranie

[![Pobierz Locktopus (Windows x64 · ZIP)](Docs/Windows-PL.svg)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-R1-download/Locktopus-Morph-X-4.5.2-R1-Windows-x64.zip) [![Pobierz Locktopus (Android 11+ · APK)](Docs/Android-PL.svg)](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-R1-download/Locktopus-Morph-X-4.5.2-R1-Android.apk)

**Wersja 4.5.2** · [Wydanie R1 na GitHubie](https://github.com/Vincenty64/Locktopus-Download/releases/latest) · [Sumy kontrolne SHA-256](SHA256.txt)

- **Windows x64 (R1)** — jeśli brakuje środowiska .NET Desktop Runtime 10 x64, zainstaluj je. Rozpakuj całą zawartość archiwum ZIP do jednego folderu i uruchom z niego plik EXE. [Instrukcja Windows](Instrukcja-Windows.txt)
- **Android 11 lub nowszy (R1)** — otwórz plik APK na urządzeniu arm64-v8a lub x86_64. Instrukcję znajdziesz w aplikacji pod nazwą **README**.

[Nowość w Androidzie R1 – trzy tryby zrzutów ekranu](#zrzuty-ekranu-w-androidzie-r1)

**Przed aktualizacją wykonaj kopię pliku DAT.** Porównaj sumę kontrolną pakietu z wartością podaną dla jego nazwy.

<!-- download-counts -->
**Pobrania tego wydania** · Android APK **6** · Windows ZIP **2** · Słowniki ZIP **1**

GitHub zlicza pobrania załączników tego wydania. Aktualizacja jest zaplanowana co godzinę i może się opóźnić.
<!-- download-counts -->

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

### Zrzuty ekranu w Androidzie R1

Wybierz **Konfiguracja → Prywatność i schowek → Zrzuty ekranu**, ustaw tryb i zapisz zmiany.

- **Blokuj zawsze** — domyślnie aplikacja używa mechanizmu Androida `FLAG_SECURE`, aby ograniczyć zrzuty i nagrywanie ekranu.
- **Zezwalaj w tej sesji** — możesz zrobić zrzut, a blokada wróci po zablokowaniu aplikacji, przejściu do innej aplikacji lub wyłączeniu ekranu.
- **Zezwalaj na stałe** — zgoda pozostaje aktywna również po ponownym uruchomieniu aplikacji. Aby przywrócić ochronę, wybierz **Blokuj zawsze** i zapisz zmiany.

**Oba tryby zezwalające umożliwiają także nagrywanie widocznych haseł, kodów i dokumentów.** Do prezentacji programu używaj fikcyjnych danych.

### Jak działa schemat podziału sekretu Adiego Shamira?

> **Możesz utworzyć od 2 do 255 udziałów Shamira.** W konfiguracji wybierasz również próg, czyli minimalną liczbę różnych udziałów potrzebnych wraz z hasłem do otwarcia pliku. Możesz wymagać od dwóch udziałów aż po cały zestaw. Przy 10 udziałach możesz na przykład wybrać „3 z 10”, „7 z 10” lub „10 z 10”.

W przykładzie **„2 z 3”** Locktopus tworzy trzy pliki udziałów. Dowolne dwa pozwalają odtworzyć cały dodatkowy klucz. Jak to możliwe? Każdy udział zawiera wynik obliczeń dla **każdego bajtu klucza**. Dopiero zestawienie dwóch różnych wyników pozwala oddzielić wartość klucza od losowej wartości użytej przy tworzeniu udziałów.

**Przykład na wykresie.** Wyobraź sobie, że chcemy ukryć liczbę **7**. Rysujemy prostą, która przecina pionową oś na wysokości 7. Jej nachylenie wybieramy losowo. Załóżmy, że za każdy krok w prawo prosta wznosi się o 4. Trzy udziały odpowiadają wtedy punktom **A (1, 11)**, **B (2, 15)** i **C (3, 19)**.

![Prosta ciągła przechodzi przez A, B i C i przecina oś pionową na wysokości 7. Przerywana przechodzi przez A, ale przecina oś na wysokości 9.](Docs/Shamir.svg)

- **Masz tylko A.** Przez punkt (1, 11) przechodzi również prosta, która zaczyna się na wysokości 9 i wznosi się o 2. Sam punkt nie pozwala ustalić, czy ukrytą liczbą jest 7, 9 czy inna wartość.
- **Masz A i C.** Na dwóch krokach wysokość zmienia się o 8, czyli o 4 na krok. Cofasz się z A o jeden krok do osi pionowej i otrzymujesz **11 − 4 = 7**. Punkt B jest zbędny. Każda inna para wyznaczy tę samą prostą.

#### Kiedy pojawia się parabola?

**W przykładzie „3 z 5”** każdy z pięciu udziałów odpowiada punktowi na paraboli. Sekret odczytujemy tak samo jak przy prostej — na osi pionowej, przy *x = 0*.

![Dwie parabole przechodzą przez A i E. Ciągła przecina oś pionową na wysokości 20, a przerywana na wysokości 15. Tylko ciągła przechodzi przez C.](Docs/Shamir-3-of-5.svg)

- **Masz A i E.** Obie parabole przechodzą przez te punkty. Jedna wskazuje sekret **20**, druga **15**. To tylko dwie z wielu możliwości.
- **Dodajesz C.** Przy *x = 3* punkt C ma wartość **2**. Przerywana krzywa ma tam wartość **6**, więc odpada. Przez A, C i E przechodzi tylko jedna parabola. Odczytujesz sekret **20**. Dowolna inna trójka spośród pięciu udziałów daje ten sam wynik.

**O maksymalnym stopniu wielomianu decyduje próg.** Jeśli do otwarcia potrzeba *k* udziałów, stopień wynosi co najwyżej *k − 1*. W obu wariantach, „3 z 5” i „3 z 10”, wystarczą trzy udziały z jednego zestawu. Przy tworzeniu nowego zestawu program losuje współczynniki od nowa. Nie łącz udziałów z różnych zestawów.

| Wymagane udziały | Maksymalny stopień |
|---|---:|
| 2 z 3 | 1 (prosta) |
| 3 z 5 | 2 (parabola) |
| 4 z 7 | 3 |
| 5 z 10 | 4 |
| 100 z 255 | 99 |
| 255 z 255 | 254 |

Oba wykresy ilustrują zasadę na liczbach rzeczywistych. Locktopus wykonuje obliczenia na bajtach w ciele skończonym **GF(256)**.

<details>
<summary>Jak Locktopus wykonuje te obliczenia dla 64 bajtów klucza?</summary>

Każdy z 256 elementów ciała **GF(256)** można zapisać w jednym bajcie. Dodawanie odpowiada tu operacji XOR, a mnożenie ma reguły zdefiniowane dla tego ciała.

Przy progu 2 program dla każdego bajtu klucza *s* losuje niezależny współczynnik *a*. Dla udziału o numerze *x* oblicza wartość `f(x) = s + a·x`. W pliku `.share` zapisuje między innymi numer udziału, identyfikator zestawu, próg i 64 obliczone wartości. Dla pojedynczego udziału każdy z 256 możliwych bajtów *s* pasuje do wyniku przy odpowiednim, jednakowo prawdopodobnym współczynniku *a*.

Przy otwieraniu program stosuje **interpolację Lagrange’a**. Z podanych udziałów oblicza dla każdego bajtu wartość `f(0)`. Ponieważ przy zerze składnik `a·x` znika, pozostaje dokładnie *s*. W ten sposób program odtwarza 64 bajty dodatkowego klucza. Do otwarcia pliku nadal potrzebujesz hasła.

Przy progu „3 z 5” program losuje dwa współczynniki na bajt i używa wzoru `f(x) = s + a·x + b·x²`. Teraz do jednoznacznego wyznaczenia wartości w zerze potrzebne są trzy różne udziały. Liczba pięć określa, ile udziałów program utworzy.

</details>

**Hasło i udziały przy otwieraniu sejfu lub bazy haseł**

Wyobraź sobie, że ktoś skopiował Twój plik DAT i poznał hasło. Jeśli przy tworzeniu pliku wybierzesz **Hasło i udziały Shamira**, do zwykłego otwarcia będzie jeszcze potrzebna określona liczba plików `.share`. To Ty ustalasz, ile ich powstanie i ile z nich trzeba będzie przedstawić razem.

**Jak korzystać z ustawienia „2 z 3”?**

1. **Tworzenie.** Wybierz ochronę udziałami, ustaw liczbę udziałów na 3, a próg na 2. Program generuje losowy klucz dodatkowy, niezależny od hasła, i dzieli go na trzy udziały. Każdy udział zapisuje w osobnym pliku. Podział dotyczy wyłącznie dodatkowego klucza.
2. **Rozmieszczenie.** Pierwszy udział możesz przechowywać na laptopie, drugi na pendrivie noszonym osobno, a trzeci na zapasowym nośniku w bezpiecznym miejscu. Po kradzieży samego laptopa osoba mająca dostęp do jego plików dysponuje tylko jednym udziałem.
3. **Otwieranie.** Wskaż plik DAT, wpisz hasło i dodaj dwa różne pliki `.share` z tego samego zestawu. Na co dzień możesz używać pierwszego i drugiego. Jeśli zgubisz pendrive, użyj pierwszego i trzeciego. Program odtwarza dodatkowy klucz i używa go razem z hasłem do odblokowania danych.

**Wspólny dostęp do rodzinnego archiwum.** Możesz też przekazać po jednym udziale trzem osobom. Aby otworzyć archiwum, trzeba zebrać udziały dowolnych dwóch osób i podać hasło. Program sprawdza pliki, więc osoba, która zachowa kopie dwóch różnych udziałów i zna hasło, będzie mogła później otworzyć archiwum samodzielnie.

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

## Architektura bezpieczeństwa

**Locktopus Morph X 4.5.2 R1 · Windows x64 i Android · 25 stron**

Co może odczytać osoba, która skopiuje Twój plik DAT? Co zmienia się po otwarciu sejfu? Opracowanie pokazuje, jak program wykorzystuje hasło do odblokowania kluczy, porównuje profile Argon2id i wyjaśnia różnicę między udziałami Shamira a kartami MorphRecovery.

Znajdziesz w nim również opis ochrony pamięci i ekranu, wskazówki do sprawdzenia kopii na drugim urządzeniu oraz plan działania po utracie telefonu. Dokument opisuje mechanizmy i ich ograniczenia na podstawie kodu R1. Nie stanowi niezależnego audytu bezpieczeństwa.

[**Pobierz PDF po polsku**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Security-4.5.2-R1-PL.pdf) · [Download the English PDF](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Security-4.5.2-R1-EN.pdf)

## Opis techniczny / Technical guide

**Wydanie 4.5.2 R1 · Windows x64 i Android · 25 stron**

Anna tworzy bazę na laptopie i otwiera ją na telefonie. Jak program sprawdza hasło do DAT, skoro nie zapisuje jego treści? Na tym przykładzie krok po kroku poznasz rolę soli, Argon2id i klucza głównego. Dowiesz się też, czym różni się zmiana hasła od pełnej wymiany kluczy i jak przećwiczyć odzyskiwanie dostępu na fikcyjnych danych.

[**Pobierz PDF po polsku**](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.5.2-PL.pdf) · [Download the English PDF](https://github.com/Vincenty64/Locktopus-Download/raw/main/Docs/Locktopus-Morph-X-4.5.2-EN.pdf)

## Słowniki

[**Pobierz sześć słowników (ZIP)**](https://github.com/Vincenty64/Locktopus-Download/releases/download/v4.5.2-R1-download/Locktopus-Slowniki.zip) · [Sumy kontrolne słowników](Slowniki/SHA256.txt)

Po rozpakowaniu wybierz w aplikacji plik TXT odpowiedni dla generatora. Słowniki możesz też potraktować jako **wzory do tworzenia własnych**. Skopiuj przykład, dodaj słowa lub sylaby i zapisz plik w UTF-8. W MorphPhrase zachowaj nazwy kategorii i średniki, na przykład `kto;latarnik`.

- **MorphPhrase – historie** · [PL · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphPhrase-PL-500.txt) · [EN · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphPhrase-EN-500.txt)
- **MorphSyllable – sylaby** · [PL · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphSyllable-PL-500.txt) · [EN · 500](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/MorphSyllable-EN-500.txt)
- **Zwykłe frazy** · [Phrase_pl.txt](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/Phrase_pl.txt) · [Phrase_en.txt](https://github.com/Vincenty64/Locktopus-Download/raw/main/Slowniki/Phrase_en.txt)

## Autor i licencja

Autorem programu i właścicielem praw do niego jest **Witold Parafiniuk**. Program jest bezpłatny do prywatnego, niekomercyjnego użytku domowego. Użytek zarobkowy, firmowy lub zawodowy wymaga zgody autora. Składniki innych autorów podlegają własnym licencjom.
