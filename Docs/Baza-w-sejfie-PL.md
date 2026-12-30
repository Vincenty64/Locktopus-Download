# Jak działa baza w sejfie?

Możesz zacząć od samej bazy haseł. Jeśli chcesz mieć skany dokumentów i dane logowania w jednym pliku, umieść bazę w sejfie i zabezpiecz ją osobnym hasłem.

![Przykład dwóch warstw ochrony. Pierwsze hasło otwiera sejf Dom.dat z dokumentami, drugie otwiera umieszczoną w nim bazę haseł.](Vault-PL.svg)

Po otwarciu sejfu **Dom.dat** masz dostęp do dokumentów. Baza wewnętrzna pozostaje zablokowana do chwili, gdy odblokujesz ją osobno.

Jeśli dodasz do sejfu istniejącą bazę, powstanie jej kopia. Edycja tej kopii zmienia plik sejfu, a oryginał zachowuje wcześniejszą zawartość.

**Praca na dwóch urządzeniach.** Przenieś aktualny plik DAT na drugie urządzenie i zapewnij sobie dostęp do wymaganych kluczy. Sama instalacja aplikacji nie przenosi danych. Przed kolejną edycją sprawdź, czy otwierasz ostatnio zapisaną kopię.

[Wróć do strony głównej](../README.md)
