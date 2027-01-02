# MorphSignature krok po kroku

[Strona główna](../README.md) · [English](MorphSignature-EN.md) · Locktopus Morph X 4.7.0 R7

**Czy potrzebujesz podpisu?** Jeśli chcesz po prostu przechowywać zaszyfrowane dane, możesz pozostawić ustawienie **Bez kontroli**. Podpis przydaje się szczególnie wtedy, gdy przenosisz sejf między urządzeniami, odbierasz kopie od innej osoby lub chcesz sprawdzić, czy plik w chmurze jest dokładnie tym, który został podpisany.

**Przykład.** Na komputerze edytujesz sejf `Dom.dat`. Na telefonie chcesz tylko czytać dokumenty i hasła. Na komputerze utworzysz klucz i podpiszesz sejf. Na telefon przeniesiesz trzy pliki — `Dom.dat`, `Dom.dat.sig` oraz `Dom.pub`. Prywatny klucz `Dom.msk` może zostać na komputerze. Do odblokowania danych na telefonie nadal potrzebujesz zwykłych poświadczeń.

## Wybierz zadanie

- [Chcę podpisać pierwszy sejf lub bazę](#start) · [Chcę sprawdzić otrzymany plik](#verify)
- [Chcę sprawdzać podpis przy każdym otwarciu](#policy) · [Chcę wiedzieć, co oznacza kolor](#status)
- [Pracuję na dwóch urządzeniach](#sync) · [Chcę podpisywać kopie](#backup)
- [Zmieniam klucz lub cofam zaufanie](#trust) · [Nie mogę otworzyć pliku](#help)
- [Chcę sprawdzić pobrane wydanie aplikacji](#release)

## 1. Który plik do czego służy?

| Plik w przykładzie | Zastosowanie | Jak go przechowywać |
|---|---|---|
| `Dom.dat` | Zaszyfrowany sejf lub samodzielna baza haseł. | Razem z odpowiadającym mu podpisem. Zachowuj też niezależne kopie. |
| `Dom.dat.sig` | Oddzielny podpis jednej dokładnej wersji DAT. Zawiera też publiczną część klucza. | Przenoś z właściwym DAT. Po zmianie zawartości potrzebny jest nowy podpis. |
| `Dom.msk` | Prywatny klucz podpisu chroniony własnym hasłem. Pozwala podpisywać pliki. | Zachowaj bezpieczną kopię. Nie przekazuj odbiorcy klucza ani jego hasła. |
| `Dom.pub` | Publiczna część klucza, którą odbiorca może dodać do zaufanych. | Możesz ją przekazać. Osobno potwierdź cały odcisk SHA-256. |

**Trzy różne czynności.** Hasło i ewentualny plik klucza dostępu lub udziały Shamira służą do otwarcia danych. Podpis pozwala sprawdzić, czy podpisana zawartość się zmieniła. Zaufanie oznacza, że rozpoznajesz klucz podpisującego. Hasło do pliku `.msk` nie zastępuje hasła do sejfu.

> Nawet poprawnie podpisana kopia może być starsza od tej, której szukasz. Sprawdź również wersję danych. Podpis nie dowodzi, że dokument w sejfie jest bezpieczny do uruchomienia.

## 2. Gdzie szukać poleceń?

- **Konfiguracja → Podpisy cyfrowe → MorphSignature**. Tutaj tworzysz i otwierasz klucz, eksportujesz część publiczną, zarządzasz zaufaniem, podpisujesz wskazany plik lub sprawdzasz parę DAT i SIG. Do samego sprawdzenia nie trzeba otwierać sejfu.
- **Otwarty sejf lub baza → Zabezpieczenia → MorphSignature**. Tutaj decydujesz, co ma się dziać przy kolejnych otwarciach i zapisach konkretnego pliku. Na Androidzie rozwiń najpierw opcje sejfu lub bazy. Przycisk MorphSignature otwiera ustawienia podpisu bez uruchamiania operacji wybranej na liście powyżej.

Jeżeli baza haseł jest wewnątrz sejfu, wróć do nadrzędnego sejfu i ustaw regułę tam. Podpis obejmuje cały zewnętrzny DAT, w tym zapisane w nim bazy. Po zmianie wpisu i zapisaniu sejfu zmienia się także podpisywana zawartość.

<a id="start"></a>

## 3. Pierwszy podpis na komputerze lub telefonie

### A. Utwórz własny klucz

1. Na początek użyj kopii próbnej. Zakończ zapis i zamknij plik, aby jego zawartość nie zmieniła się podczas podpisywania.
2. Otwórz MorphSignature w Konfiguracji i wybierz **Utwórz klucz**. Nadaj nazwę rozpoznawalną również za rok, np. „Dom – komputer Witolda”. Nazwa na liście może różnić się od nazwy pliku.
3. Wybierz algorytm. **ML-DSA-44** tworzy mniejsze podpisy niż **SLH-DSA-SHA2-128s**. Możesz również wybrać obie metody razem. Wtedy podpis zawiera dwie części i obie muszą być poprawne. Jeśli nie masz szczególnych wymagań, możesz pozostawić pierwszy wariant.
4. Podaj osobne hasło do klucza i powtórz je. W razie potrzeby użyj **Pokaż hasło**. Zapisz plik, np. `Dom.msk`. Wykonaj jego zabezpieczoną kopię i zadbaj o możliwość odtworzenia hasła.
5. Wybierz **Otwórz .msk**, wskaż zapisany plik i podaj jego hasło. Sprawdź nazwę i odcisk aktywnego klucza. Samo utworzenie pliku nie oznacza, że właśnie ten klucz jest otwarty do podpisywania.
6. Wyeksportuj klucz publiczny. W Windows wybierz **Eksportuj .pub**, na Androidzie **Eksportuj publiczny**. Zapisz np. `Dom.pub`. W **Szczegółach** sprawdź pełny odcisk klucza.

### B. Podpisz gotowy plik

1. W tym samym oknie wybierz **Podpisz DAT** i wskaż `Dom.dat`. Upewnij się, że wybrano odpowiednią lokalizację, szczególnie jeśli w chmurze masz kilka plików o tej samej nazwie.
2. Zapisz podpis w tym samym folderze jako `Dom.dat.sig`. Zachowaj końcówkę `.dat` przed `.sig`. Jeśli obok leży już podpis starszej kopii, zachowaj najpierw starą parę w osobnym folderze.
3. Sprawdź oba pliki według następnej sekcji. Potem wybierz **Zablokuj** w Windows lub **Zablokuj klucz** na Androidzie, jeśli nie zamierzasz dalej podpisywać.
4. Jeżeli chcesz, aby program sam sprawdzał plik przy otwieraniu, skonfiguruj [regułę dla DAT](#policy). Ręczne podpisanie pliku nie włącza kontroli przy otwieraniu.

<a id="verify"></a>

## 4. Sprawdzanie podpisu i tożsamości nadawcy

**Jeśli masz tylko DAT i SIG**, możesz od razu sprawdzić zgodność plików. Aby ustalić, czy podpisała je właściwa osoba, porównaj odcisk z wiarygodnym wzorcem. Sam fakt, że plik publiczny przyszedł razem z dokumentem, nie potwierdza jego pochodzenia.

1. W Konfiguracji otwórz MorphSignature. W Windows wybierz **Sprawdź podpis DAT**, na Androidzie **Sprawdź DAT**.
2. Najpierw wskaż `Dom.dat`, potem odpowiadający mu `Dom.dat.sig`. Nie wybieraj w drugim kroku pliku `.pub` ani `.msk`.
3. Jeśli podpis jest błędny, zatrzymaj się. Sprawdź zgodność wersji. Dodanie klucza do zaufanych nie naprawi niepasującego podpisu.
4. Jeśli podpis jest poprawny, ale klucz jest nieznany, poproś właściciela, aby otworzył **Szczegóły** swojego klucza. Porównajcie wszystkie 64 znaki odcisku SHA-256, np. w rozmowie telefonicznej pod wcześniej znanym numerem. Na własnych urządzeniach możesz porównać ekrany obok siebie.
5. Aby zapamiętać potwierdzony klucz, wybierz **Dodaj zaufany klucz .pub** w Windows lub **Zaufaj kluczowi .pub** na Androidzie. Wskaż `Dom.pub`, sprawdź odcisk i nadaj nazwę. Jeśli podczas otwierania DAT widzisz **Zaufaj kluczowi**, możesz użyć klucza z podpisu po takim samym porównaniu odcisku.
6. Powtórz weryfikację. Sprawdź zarówno zgodność podpisu, jak i nazwę zaufanego klucza. Przycisk **Kopiuj odcisk** ułatwia porównanie. Samo kopiowanie niczego nie zatwierdza.

<a id="policy"></a>

## 5. Jak przypisać podpis do konkretnego sejfu lub bazy?

Otwórz DAT do edycji. Wybierz **Zabezpieczenia → MorphSignature**. Jeśli widzisz tylko podsumowanie, sprawdzenie podpisu i przycisk zamknięcia, pracujesz w trybie odczytu. Zablokuj plik i otwórz go do edycji.

| Ustawienie | Co się stanie podczas otwierania? | Kiedy wybrać? |
|---|---|---|
| **Bez kontroli** | Aplikacja nie sprawdza automatycznie podpisu. Nadal możesz sprawdzić pliki ręcznie. | Nie korzystasz z podpisów albo sprawdzasz tylko wybrane kopie. |
| **Sprawdzaj, jeśli istnieje** | Brak podpisu nie blokuje otwarcia. Problem z dostępnym podpisem powoduje ostrzeżenie. | Testujesz konfigurację lub czasami otrzymujesz pliki bez podpisu. |
| **Wymagaj podpisu** | Zwykłe otwarcie wymaga poprawnego podpisu zaufanym kluczem zgodnym z regułą. Każdy zapis wymaga podpisania. | Masz już sprawdzoną parę DAT i SIG oraz ustalony sposób podpisywania zmian. |

### Przykład ustawienia trybu wymaganego

1. Zachowaj kopię pary DAT i SIG. Sprawdź, czy możesz ją zweryfikować oraz czy masz dostęp do właściwego klucza prywatnego na urządzeniu, na którym będziesz edytować.
2. Wybierz **Wymagaj podpisu**. W polu **Oczekiwany podpisujący** wskaż konkretny klucz, np. „Dom – komputer Witolda”. Opcja **Dowolny zaufany klucz** akceptuje także inne klucze z lokalnej listy. Wybierz ją tylko wtedy, gdy jest to zamierzone.
3. Kliknij **Sprawdź podpis**. Jeżeli przygotowujesz pierwszy podpis własnego, sprawdzonego pliku, możesz skorzystać z **Podpisz teraz** przy otwartym kluczu. To polecenie zapisuje podpis od razu i może zastąpić istniejący plik SIG. Nie używaj go do usuwania ostrzeżeń o nieznanej kopii.
4. W trybie wymaganym **Podpisuj po zapisie** jest obowiązkowe. W pozostałych trybach decydujesz o tym osobno. Jeśli zmienisz DAT bez nowego podpisu, stary SIG przestanie pasować. **Podpisuj kopie automatyczne** dotyczy oddzielnych kopii.
5. Wybierz **Zapisz ustawienia**. To zapamiętuje regułę. Aplikacja sprawdzi podpis przed przyjęciem trybu wymaganego. Jeżeli kontrola się nie powiedzie, sprawdź pliki i wybrany klucz.
6. Zablokuj sejf lub bazę i otwórz ponownie. Najpierw uwierzytelnij dostęp do danych. Po kontroli podpisu program może zapytać, czy chcesz odblokować klucz do edycji.

> Reguła dotyczy urządzenia, lokalizacji i tożsamości archiwum. Po podpięciu kopii w nowym miejscu ponownie sprawdź ustawienia. Samo skopiowanie DAT i SIG nie przenosi listy zaufanych kluczy.

## 6. Co wybrać przy otwieraniu?

- **Odblokuj klucz i edytuj** — wskaż właściwy plik `.msk` i wpisz hasło tego klucza. Ta opcja jest potrzebna, gdy program będzie podpisywał zmiany lub kopie, a odpowiedni klucz nie jest aktywny.
- **Otwórz tylko do odczytu** — możesz przeglądać, wyszukiwać, kopiować i weryfikować dane bez prywatnego klucza podpisu. Nadal obowiązują zwykłe poświadczenia i ustawiona kontrola podpisu. W tej sesji nie zmienisz wpisów, dokumentów, reguły podpisu, biometrii ani Windows Hello. Ograniczenie obejmuje także bazy w sejfie.
- **Otwórz jednorazowo mimo ostrzeżenia** — może pojawić się przy kontroli opcjonalnej. Decydujesz się wtedy pracować z plikiem mimo niepotwierdzonego pochodzenia. Ten wybór nie przyznaje zaufania i nie gwarantuje trybu odczytu. W razie wątpliwości anuluj.

<a id="status"></a>

## 7. Kontrolki po prawej stronie kafelka

| Kontrolka | Znaczenie i dalsze kroki |
|---|---|
| Brak | Kontrola jest wyłączona. Jeśli jej oczekujesz, sprawdź regułę w Zabezpieczeniach. |
| ⚪ Szara | Nie ma jeszcze wyniku albo brakuje opcjonalnego podpisu. Sprawdź, czy SIG jest w odpowiednim folderze. |
| 🟠 Pomarańczowa | Potrzebna jest ponowna kontrola, potwierdzenie klucza lub rozwiązanie problemu z dostępem. Odczytaj komunikat i ponów kontrolę. |
| 🔴 Czerwona | Błędny podpis, niewłaściwy klucz, inne archiwum albo brak wymaganego podpisu. Zachowaj pliki i sprawdź ich pochodzenie. |
| 🟢 Zielona | Ostatnia kontrola potwierdziła podpis zaufanym kluczem zgodnym z regułą. |

**Jak uzyskać zielony wynik?** Upewnij się, że obie części pary są dostępne, potwierdź odcisk i zaufanie, włącz kontrolę dla właściwej lokalizacji, zapisz ustawienia i ponownie otwórz plik. W razie potrzeby wybierz **Sprawdź podpis** w Zabezpieczeniach tego DAT. Kontrolka korzysta z ostatniego wyniku i dostępnych informacji o plikach. Nie oznacza, że klucz prywatny jest otwarty. Szczegóły sprawdzisz w **Stanie ochrony** i dzienniku lokalnym.

<a id="sync"></a>

## 8. Komputer do edycji, telefon do odczytu

1. **Windows.** Podpisz `Dom.dat`. Ustaw oczekiwany klucz i włącz podpisywanie po zapisie. Na kopii próbnej zmień wpis, zapisz i zweryfikuj nową parę.
2. **Synchronizacja.** Ustaw kopiowanie zarówno `Dom.dat`, jak i `Dom.dat.sig`. Filtr obejmujący wyłącznie `*.dat` pominie podpis. Poczekaj na zakończenie przesyłania obu plików. Nie edytuj równocześnie dwóch kopii.
3. **Android.** Dodaj zaufany klucz z `Dom.pub` po porównaniu odcisku z komputerem. Sprawdź ręcznie oba pliki. Jeśli dostawca udostępnia tylko pojedynczy dokument, aplikacja może nie widzieć sąsiedniego SIG. Użyj **Wskaż podpis** lub udostępnij odpowiedni folder, jeśli dostawca na to pozwala.
4. **Pierwsza konfiguracja na telefonie.** Ustaw regułę dla tej lokalizacji w sesji umożliwiającej edycję. Jeżeli podpięcie jest od początku wyłącznie do odczytu, możesz sprawdzać parę ręcznie w Konfiguracji. Nie zakładaj, że reguła z Windows już działa na telefonie.
5. **Kolejne otwarcia.** Jeśli pojawi się pytanie o klucz podpisu, wybierz odczyt. Do samego czytania nie kopiuj prywatnego klucza na telefon. Przy każdej aktualizacji synchronizuj nową parę. Klucz publiczny możesz zachować do czasu zmiany klucza podpisującego.

<a id="backup"></a>

## 9. Dwa ustawienia podpisywania kopii

- **Podpisuj kopie automatyczne** w Zabezpieczeniach konkretnego DAT zapamiętuje wybór dla tego archiwum. Program wymaga właściwego zaufanego klucza. Jeśli wskazano oczekiwanego podpisującego, aktywny klucz musi do niego pasować.
- **Podpisuj automatyczne kopie w tej sesji** w Konfiguracji pozwala użyć bieżącego klucza również dla kopii bez własnej reguły podpisywania. Reguła kopii dla konkretnego DAT ma pierwszeństwo. Przed włączeniem upewnij się, który klucz jest aktywny.

Po wykonaniu kopii odszukaj jej własny SIG i zweryfikuj go z kopią. Nie zakładaj, że podpis oryginału pasuje do innego pliku. Zwykłe kopiowanie przez menedżer plików nie uruchamia podpisywania w Locktopusie.

<a id="trust"></a>

## 10. Zmiana klucza i cofnięcie zaufania

**Zmiana nazwy** ułatwia znalezienie klucza. Odcisk pozostaje taki sam. Gdy nazwy są podobne, otwórz **Szczegóły** i sprawdź odcisk oraz powiązania z archiwami.

**Zablokowanie klucza** kończy jego używanie do podpisywania w bieżącej sesji. Zapisany plik `.msk` pozostaje na dysku. Możesz go ponownie otworzyć hasłem.

**Cofnij zaufanie** w szczegółach właściwego klucza usuwa lokalne zaufanie. Istniejące podpisy nadal można sprawdzać, ale klucz przestaje spełniać warunek zaufania. Reguła wskazująca ten klucz pozostaje aktywna. Ponowne otwarcie `.msk` nie przywraca zaufania. Na pozostałych urządzeniach decyzję trzeba podjąć osobno.

### Planowa wymiana klucza

1. Zachowaj poprzednią parę DAT i SIG wraz z publicznym kluczem do późniejszej weryfikacji. Sprawdź starą parę przed zmianą.
2. Utwórz i zabezpiecz nowy klucz. Przekaż nowy `.pub` odbiorcom i potwierdźcie nowy odcisk niezależnym kanałem.
3. Na urządzeniu edycyjnym otwórz sprawdzony oryginał zgodnie ze starą regułą. W Zabezpieczeniach otwórz zarządzanie kluczami i odblokuj nowy klucz. Wybierz go jako oczekiwanego podpisującego. Użyj **Podpisz teraz**, potem **Sprawdź podpis** i **Zapisz ustawienia**.
4. Sprawdź ponowne otwarcie. Na innych urządzeniach powiązanych ze starym kluczem przygotuj zmianę przed synchronizacją. Możesz też podpiąć nową parę w osobnej lokalizacji, sprawdzić ją i ustawić nową regułę. Dopiero po sprawdzeniu zależności zdecyduj o wycofaniu starego klucza.

Jeśli podejrzewasz przejęcie klucza, wstrzymaj podpisywanie i synchronizację, poinformuj odbiorców i cofnij zaufanie na swoich urządzeniach. Do ponownego podpisania użyj tylko kopii, której pochodzenie udało się potwierdzić niezależnie.

<a id="help"></a>

## 11. Gdy coś nie działa

| Objaw | Co zrobić |
|---|---|
| Brakuje podpisu po synchronizacji. | Sprawdź, czy obok DAT jest pełna nazwa z dopiskiem `.sig`. Wskaż podpis ręcznie. Po zakończeniu synchronizacji wybierz **Ponów**. |
| Podpis nie pasuje. | Nie zastępuj go nowym. Zachowaj oba pliki, sprawdź ich wersje i pobierz ponownie parę z zaufanego źródła. |
| Klucz jest zaufany, ale aplikacja odrzuca podpis. | Porównaj oczekiwany odcisk z faktycznym podpisującym. Sprawdź też, czy pod tą samą nazwą nie zapisano innego archiwum. |
| Program prosi o klucz mimo poprawnego podpisu. | Sprawdź ustawienia podpisywania zmian i kopii. Zielony wynik potwierdza weryfikację, a do podpisywania potrzebny jest jeszcze klucz prywatny. |
| Nie mam klucza prywatnego lub jego hasła. | Jeśli podpis jest poprawny, wybierz odczyt. Klucz publiczny nie umożliwi podpisania zmian. Gdy musisz edytować, odzyskaj własną kopię klucza albo przygotuj odzyskaną kopię danych i nowy klucz. |

### Odzyskanie danych do oddzielnego DAT

1. Zachowaj oryginalny plik i dostępny podpis. Jeżeli nie da się ustalić pochodzenia kopii, najpierw poszukaj sprawdzonej wersji.
2. Jeśli masz podstawowe poświadczenia, użyj ich do zalogowania. Przy problemie z podpisem poszukaj **Odzyskaj kopię** w Windows lub **Odzyskaj kopię po zalogowaniu** na Androidzie. Jeśli użyto szybkiego logowania, powtórz próbę z hasłem i wymaganymi dodatkowymi składnikami dostępu.
3. Jeśli wcześniej włączono **MorphRecovery**, możesz zamiast tego wybrać odzyskiwanie już na ekranie logowania i użyć DAT wraz z kartą lub wymaganym zestawem kart. Klucz podpisujący nie jest potrzebny. Bez wcześniejszego przygotowania kart ta ścieżka jest niedostępna.
4. Po weryfikacji ustaw nowe dane dostępu i zapisz odzyskany DAT pod nową nazwą. Sprawdź jego zawartość, zanim powiążesz go z nowym podpisem. Oryginał zachowaj do czasu zakończenia kontroli.

> Odzyskiwanie przywraca dostęp do danych. Nie odtwarza zgubionego klucza podpisującego, nie potwierdza autorstwa i nie ustala, czy jest to najnowsza kopia.

<a id="release"></a>

## 12. Podpis wydania programu

**Sprawdź wydanie** służy do sprawdzania listy sum kontrolnych opublikowanej przez wydawcę. Wybierz kolejno `SHA256.txt` i `SHA256.sig` z tego samego wydania. Następnie porównaj SHA-256 pobranego APK lub ZIP z wierszem zawierającym dokładnie tę samą nazwę pliku. Nie musisz tworzyć własnego klucza ani dodawać wydawcy do listy podpisujących sejfy.

[Sprawdzenie pakietu krok po kroku](Weryfikacja-pakietu-PL.md) · [Wróć do strony głównej](../README.md)
