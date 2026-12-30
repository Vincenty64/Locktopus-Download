# Nowości w Locktopus Morph X 4.7.0 R1

[Strona główna](../README.md) · [English](Whats-new-4.7.0-R1-EN.md)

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
