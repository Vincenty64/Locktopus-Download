# Funkcje zaawansowane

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

</details>

<details>
<summary><strong>Zarządzanie hasłami</strong> · Wyszukiwanie, historia, kosz i eksport KDBX</summary>

**Organizacja wpisów.** Korzystaj z kategorii, tagów, ulubionych i terminów. W Windows naciśnij **Ctrl+F** i wpisz na przykład `#dom`, `login:anna` lub `url:example.org`, aby zawęzić wyniki.

**Historia i kosz.** Jeśli omyłkowo zmienisz wartość pola, sprawdź historię wpisu. Usunięte wpisy znajdziesz w koszu do czasu jego opróżnienia. Przywrócenie dawnych wartości pól nie przywraca poprzedniej treści załączników.

**Eksport KDBX.** Aby przenieść dane do innych programów obsługujących format KDBX, wyeksportuj bazę w tym formacie. Eksport obejmuje aktywne wpisy, grupy i pola własne. Historia, kosz, tagi Morph, ulubione i terminy pozostają w źródłowej bazie DAT. Przed przekazaniem pliku sprawdź również notatki i pola własne.

</details>

<a id="architektura-bezpieczeństwa"></a>

[Wróć do strony głównej](../README.md)
