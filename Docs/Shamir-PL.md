[← Strona główna](../README.md) · [English](Shamir-EN.md)

# Jak działa schemat podziału sekretu Adiego Shamira?

> **Możesz utworzyć od 2 do 255 udziałów Shamira.** W konfiguracji wybierasz również próg, czyli minimalną liczbę różnych udziałów potrzebnych wraz z hasłem do otwarcia pliku. Możesz wymagać od dwóch udziałów aż po cały zestaw. Przy 10 udziałach możesz na przykład wybrać „3 z 10”, „7 z 10” lub „10 z 10”.

W przykładzie **„2 z 3”** Locktopus tworzy trzy pliki udziałów. Dowolne dwa pozwalają odtworzyć cały dodatkowy klucz. Jak to możliwe? Każdy udział zawiera wynik obliczeń dla **każdego bajtu klucza**. Dopiero zestawienie dwóch różnych wyników pozwala oddzielić wartość klucza od losowej wartości użytej przy tworzeniu udziałów.

**Przykład na wykresie.** Wyobraź sobie, że chcemy ukryć liczbę **7**. Rysujemy prostą, która przecina pionową oś na wysokości 7. Jej nachylenie wybieramy losowo. Załóżmy, że za każdy krok w prawo prosta wznosi się o 4. Trzy udziały odpowiadają wtedy punktom **A (1, 11)**, **B (2, 15)** i **C (3, 19)**.

![Prosta ciągła przechodzi przez A, B i C i przecina oś pionową na wysokości 7. Przerywana przechodzi przez A, ale przecina oś na wysokości 9.](Shamir.svg)

- **Masz tylko A.** Przez punkt (1, 11) przechodzi również prosta, która zaczyna się na wysokości 9 i wznosi się o 2. Sam punkt nie pozwala ustalić, czy ukrytą liczbą jest 7, 9 czy inna wartość.
- **Masz A i C.** Na dwóch krokach wysokość zmienia się o 8, czyli o 4 na krok. Cofasz się z A o jeden krok do osi pionowej i otrzymujesz **11 − 4 = 7**. Punkt B jest zbędny. Każda inna para wyznaczy tę samą prostą.

## Kiedy pojawia się parabola?

**W przykładzie „3 z 5”** każdy z pięciu udziałów odpowiada punktowi na paraboli. Sekret odczytujemy tak samo jak przy prostej — na osi pionowej, przy *x = 0*.

![Dwie parabole przechodzą przez A i E. Ciągła przecina oś pionową na wysokości 20, a przerywana na wysokości 15. Tylko ciągła przechodzi przez C.](Shamir-3-of-5.svg)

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
