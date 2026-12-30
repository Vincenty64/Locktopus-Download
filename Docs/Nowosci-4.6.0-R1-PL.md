# Nowości w Locktopus Morph X 4.6.0 R1

[Wróć do strony głównej](../README.md) · [English](Whats-new-4.6.0-R1-EN.md)

## MorphSignature na Windows i Androidzie

Gdy przekazujesz komuś sejf, bazę haseł lub kopię zapasową, możesz dołączyć podpis cyfrowy. Odbiorca sprawdzi, czy od podpisania zmieniła się zawartość pliku DAT. Do sprawdzenia podpisu nie potrzebuje hasła do sejfu ani Twojego klucza prywatnego.

### Jak podpisać plik

1. Otwórz **Konfiguracja → Podpisy cyfrowe → MorphSignature**.
2. Przy pierwszym użyciu wybierz **Utwórz klucz**. Możesz wybrać ML-DSA-44, SLH-DSA-SHA2-128s lub oba algorytmy. W trybie podwójnym oba podpisy muszą być poprawne.
3. Nadaj kluczowi osobne hasło. Opcja **Pokaż hasło** odsłoni oba pola, aby można było sprawdzić wpisany tekst. Zapisz plik `.msk` i otwórz go przyciskiem **Otwórz .msk**. **Zachowaj ten plik i hasło wyłącznie dla siebie.**
4. Zapisz zmiany w sejfie lub bazie. Wybierz **Podpisz DAT** i wskaż zapisany plik. Zachowaj podpis obok niego, na przykład `budzet.dat` i `budzet.dat.sig`.
5. Przekaż odbiorcy oba pliki. Przy pierwszej wymianie wyeksportuj też klucz publiczny `.pub`, aby odbiorca mógł potwierdzić, kto podpisał plik.

Po zmianie DAT podpisz go ponownie. Jeśli chcesz podpisywać automatyczne kopie, włącz tę opcję po otwarciu klucza. Działa do najbliższej blokady.

### Jak sprawdzić podpis i zarządzać zaufaniem

- **Pierwszy kontakt z nadawcą.** Wybierz **Zaufaj kluczowi .pub**. Zanim potwierdzisz, porównaj cały odcisk SHA-256 z nadawcą przez inny znany kanał, na przykład telefonicznie.
- **Sprawdzenie pliku.** Wybierz **Sprawdź DAT**, wskaż plik DAT, a następnie jego podpis `.sig`. Możesz też włączyć sprawdzanie przy otwieraniu DAT. Jeśli Android udostępnia tylko pojedynczy plik, wskaż oba ręcznie.
- **Wynik.** Poprawny podpis nieznanym kluczem wymaga potwierdzenia tożsamości nadawcy. Jeśli podpis jest błędny, sprawdź, czy oba pliki pochodzą z tego samego zapisu. Nawet poprawnie podpisana kopia może być starsza od aktualnej.
- **Cofnięcie zaufania.** W Windows zaznacz odcisk na liście i kliknij **Cofnij zaufanie**. Na Androidzie przycisk znajdziesz pod odciskiem. Zmiana dotyczy tylko danego urządzenia.

Jeśli chcesz sprawdzić pobraną aplikację, skorzystaj z [instrukcji weryfikacji ZIP i APK](Weryfikacja-pakietu-PL.md). Do tego celu nie musisz tworzyć własnego klucza.

## Ostrzeżenia przy zapisie wpisu

Gdy dodajesz lub zmieniasz hasło albo sekret TOTP, Locktopus sprawdza, czy ta sama wartość występuje w innym aktywnym wpisie tej bazy. Sekret TOTP to stały klucz używany do generowania jednorazowych kodów. Po ostrzeżeniu możesz wrócić do edycji lub zapisać wpis mimo powtórzenia. Zmiana samej notatki nie uruchamia porównania.

## Aktualizacje bibliotek

Obie aplikacje korzystają z KeePassXC.Kdbx 0.5.3 do obsługi baz KDBX. W Windows zaktualizowano też libsodium do wersji 1.0.23. Podpisy są opcjonalne i nie zmieniają formatu DAT.
