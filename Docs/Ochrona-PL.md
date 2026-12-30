# Ochrona danych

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

[Jak działa podział sekretu? Przykłady, wykresy i konfiguracja](Shamir-PL.md)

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

[Wróć do strony głównej](../README.md)
