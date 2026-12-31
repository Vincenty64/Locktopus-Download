# Nowości w Locktopus Morph X 4.7.0 R4

[Locktopus](../README.md) · [English](Whats-new-4.7.0-R4-EN.md)

Wybierz **Narzędzia → Generator haseł → Wyklucz podobne znaki**. Domyślnie filtr jest wyłączony. Tryb podstawowy usuwa `0Oo1Il|`, rozszerzony dodaje `2Zz5Ss8B6G9gq`. Możesz też wybrać dowolne z 19 grup lub wpisać własną listę. Zatwierdź przyciskiem **Zastosuj**. Zaznaczenie wszystkich grup usuwa wszystkie cyfry.

## Jak odróżnić O od zera?

W odsłoniętym haśle litery są czarne, cyfry czerwone, a symbole niebieskie. Czcionka o stałej szerokości pomaga odróżnić wielkie I od małego l.

### Ustaw filtr w generatorze

Wybierz „Wyklucz podobne znaki”. Zacznij od ustawienia podstawowego. Aby wyłączyć tylko niektóre znaki, wybierz spośród 19 grup lub wpisz własną listę. Program pamięta wybór na tym urządzeniu.

### Sprawdź, co pozostało

W haśle losowym filtr ogranicza alfabet. We frazach pomija całe słowa, a w MorphSyllable całe sylaby. Działa również z własnymi słownikami. Wielkość liter ma znaczenie.

### Gdy nie można wygenerować hasła

Sprawdź separator i dodatki. Jeśli wykluczysz wszystkie cyfry, a wybierzesz dodawanie czterech cyfr, ustawienia będą sprzeczne. Dopuść część cyfr albo wyłącz dodatek.

**Kolory pomagają przy przepisywaniu. Do schowka trafia sam tekst. Zmiana filtra losuje nowy wynik i nie zmienia zapisanych haseł.**

## Jak filtr wpływa na losowanie?

Wykluczanie znaków ułatwia ręczne wpisywanie hasła, ale zawęża wybór. Po zmianie filtra sprawdź liczbę dostępnych znaków lub słów oraz wynik w bitach.

### Hasła losowe

Przy niezależnych losowaniach z równomiernego alfabetu wynik to długość razy log₂ liczby dostępnych znaków. Gdy zostaje 32 znaków, każda pozycja daje 5 bitów. Dla 24 pozycji otrzymujesz 120 bitów.

### Frazy słownikowe

Jeżeli po filtrowaniu zostało 256 różnych słów, losowanie jednego z nich daje 8 bitów. Dziesięć niezależnych losowań daje 80 bitów. Stały separator nie dokłada kolejnego losowania.

### Historie i sylaby

MorphPhrase uwzględnia dostępne układy i słowa. MorphSyllable uwzględnia możliwe podziały wyniku na sylaby. Gdy wynik jest za niski, zwiększ długość hasła lub liczbę losowanych elementów.

**Wartość w bitach opisuje model losowania. Entropia Shannona na znak opisuje rozkład znaków w tekście. To różne miary.**

