# Nowości w Locktopus Morph X 4.7.0 R3

[Strona główna](../README.md) · [English](Whats-new-4.7.0-R3-EN.md)

Po wybraniu **Otwórz tylko do odczytu** możesz przeglądać i kopiować dane. W tej sesji zablokowane są również zmiany ustawień podpisu, biometrii i Windows Hello. Kolor kontrolki na kafelku informuje o ostatnim wyniku sprawdzenia podpisu.

## Otwieranie pliku w R3

Najpierw wybierz metodÄ™ dostÄ™pu do danych. Po zwykĹ‚ym logowaniu aplikacja sprawdza podpis zgodnie z reguĹ‚Ä… ustawionÄ… dla tego pliku.

### ChcÄ™ tylko przeczytaÄ‡ dane

JeĹ›li program prosi o prywatny klucz podpisu, wybierz â€žOtwĂłrz tylko do odczytuâ€ť. MoĹĽesz wyszukiwaÄ‡ wpisy, kopiowaÄ‡ dane i sprawdziÄ‡ podpis. Aby edytowaÄ‡, zablokuj plik, otwĂłrz go ponownie i odblokuj wĹ‚aĹ›ciwy klucz .msk.

### Co oznacza kolor na kafelku?

Zielona kontrolka oznacza zgodny podpis zaufanym kluczem. PomaraĹ„czowa wskazuje, ĹĽe trzeba powtĂłrzyÄ‡ kontrolÄ™ lub potwierdziÄ‡ klucz. Szara oznacza brak wyniku albo opcjonalnego podpisu. Przy wyĹ‚Ä…czonej kontroli wskaĹşnik znika.

### WidzÄ™ czerwonÄ… kontrolkÄ™

SprawdĹş, czy DAT i podpis pochodzÄ… z tego samego zapisu. CzerwieĹ„ moĹĽe teĹĽ oznaczaÄ‡ inny klucz, inne archiwum lub brak wymaganego podpisu. Poczekaj na zakoĹ„czenie synchronizacji i ponownie sprawdĹş podpis.

**Kontrolka pokazuje ostatni znany stan. Zielony kolor nie potwierdza, ĹĽe masz najnowszÄ… kopiÄ™ ani ĹĽe klucz do edycji jest odblokowany.**

## Granice trybu tylko do odczytu

HasĹ‚o lub biometria otwierajÄ… dane. Klucz publiczny sĹ‚uĹĽy do sprawdzania podpisu. Prywatny klucz .msk pozwala podpisywaÄ‡ zmiany.

### Co pozostaje dostÄ™pne?

Po otwarciu do odczytu moĹĽna czytaÄ‡ i kopiowaÄ‡ dane oraz sprawdzaÄ‡ integralnoĹ›Ä‡ i podpis. Taka sesja nie chroni przed skopiowaniem informacji przez osobÄ™, ktĂłra juĹĽ uzyskaĹ‚a dostÄ™p.

### Co blokuje aplikacja?

W tej sesji nie zmienisz wpisĂłw, dokumentĂłw, reguĹ‚y podpisu ani powiÄ…zania z biometriÄ… lub Windows Hello. Nie podpiszesz teĹĽ ponownie oryginaĹ‚u. Baza wewnÄ…trz sejfu dziedziczy ograniczenie sejfu.

### Gdy brakuje klucza podpisujÄ…cego

JeĹ›li podpis jest wymagany, odczyt nadal wymaga prawidĹ‚owej weryfikacji. JeĹ›li wczeĹ›niej wĹ‚Ä…czono MorphRecovery, na ekranie logowania wybierz odzyskiwanie i uĹĽyj kart z plikiem DAT. Zapisz odzyskane dane osobno.

**Zachowaj oryginalny DAT i jego podpis. Karty nie odtwarzajÄ… klucza .msk. Przed podpisaniem odzyskanej kopii sprawdĹş jej zawartoĹ›Ä‡.**

## Ustawienia podpisu

**MorphSignature** pozwala przypisać zaufany klucz do wybranego sejfu lub bazy i automatycznie podpisywać zmiany. Możesz też pozostawić kontrolę wyłączoną. Gdy nie da się potwierdzić podpisu, wcześniej aktywowane karty MorphRecovery pozwalają odzyskać dane do osobnego pliku.

Wybierz **Konfiguracja → Podpisy cyfrowe**, utwórz klucz i nadaj mu nazwę. Chroń prywatny plik .msk. Udostępniaj wyłącznie publiczny .pub. Przed zaufaniem porównaj pełny odcisk z właścicielem inną drogą. Na liście kluczy możesz zmienić nazwę, sprawdzić powiązania i cofnąć zaufanie. Ponowne otwarcie klucza prywatnego nie przywraca zaufania.

Podpisywanie automatycznych kopii włączasz osobno. Wyniki kontroli znajdziesz w Stanie ochrony i dzienniku lokalnym.

## Kontrola podpisu przy otwieraniu

Otwórz bazę lub sejf i wybierz Zabezpieczenia → MorphSignature. Każdy plik może mieć własną regułę. Dla bazy wewnątrz sejfu ustaw ją na sejfie.

###  Wybierz poziom kontroli

Domyślnie aplikacja pomija kontrolę. Tryb „Sprawdzaj, jeśli istnieje” pozwala otworzyć DAT bez podpisu i wyświetla ostrzeżenie przy niezgodności. Tryb „Wymagaj podpisu” blokuje zwykłe otwarcie bez prawidłowego podpisu zaufanym kluczem.

###  Wskaż oczekiwany klucz

Jeśli plik podpisuje jedna osoba, wskaż jej klucz. Inny zaufany podpisujący nie spełni tej reguły. Nadaj kluczom czytelne nazwy, a przy ustalaniu tożsamości porównuj pełne odciski SHA-256. Reguła obowiązuje lokalnie dla danej lokalizacji.

###  Zapisz zmiany razem z podpisem

Tryb wymagany podpisuje zmiany przy zapisie. W innych trybach możesz to włączyć osobno. Otwórz właściwy klucz .msk przed edycją. Na Androidzie przy pracy w chmurze udostępnij folder, aby aplikacja mogła zapisać plik .sig obok DAT.

Przy kopiowaniu przenoś razem pliki nazwa.dat i nazwa.dat.sig. Na drugim urządzeniu ustaw regułę osobno. Synchronizacja może dostarczyć oba pliki w różnym czasie.

## Gdy brakuje podpisu lub klucza

Brak pliku podpisu, utrata prywatnego klucza i utrata hasła do DAT to różne sytuacje. Zacznij od zachowania kopii dostępnych plików.

###  Brakuje pliku .sig

Sprawdź, czy synchronizacja dobiegła końca. Poszukaj podpisu dla dokładnie tej wersji DAT. Jeśli podpis jest w innym folderze, wskaż go ręcznie. Przy niezgodności potwierdź pochodzenie pliku przed dalszą pracą.

###  Brakuje prywatnego klucza .msk

Istniejący podpis można sprawdzić kluczem publicznym. Prywatny klucz jest potrzebny do podpisania kolejnej wersji. Gdy odzyskasz dostęp do danych, ustal nowy klucz i przekaż jego odcisk odbiorcom niezależną drogą.

###  Odzyskaj dane do nowego pliku

Jeśli wcześniej aktywowano MorphRecovery, wybierz odzyskiwanie i podaj kartę lub wymagany zestaw udziałów. Przy włączonej kontroli podpisu zapisz dane pod nową nazwą. Zachowaj oryginał. Sprawdź zawartość kopii przed przypisaniem jej nowego klucza.

Karty wymagają pliku DAT. Pozwalają odzyskać dostęp do danych, ale nie potwierdzają autora ani aktualności kopii i nie odtwarzają klucza podpisującego.
