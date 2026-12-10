# Plan lekcji: programowanie dynamiczne (Python, matura)

## Cel

Po lekcji umiesz:

- poznać, że zadanie da się rozwiązać programowaniem dynamicznym (DP),
- zapisać rozwiązanie na dwa sposoby: z zapamiętywaniem wyników (memoizacja)
  i z tabelą wypełnianą od dołu (tabulacja),
- rozwiązać typowe zadania: schody, monety, siatka, plecak, podciągi,
- ominąć pułapki, na które najczęściej się trafia.

## Jak to będzie wyglądać

- **Artefakt:** jedna strona HTML do nauki, moduł po module. Kopia strony leży
  w repo.
- **Kody:** każdy przykład to osobny plik `.py` w repo. W środku są testy
  (`assert`), które sprawdzają wynik. Każdy plik uruchamiam przed commitem.
- **Pułapki:** ramka „Pułapka” stoi w miejscu, w którym da się na nią trafić,
  a nie zbiorczo na końcu.
- **Ćwiczenia:** na końcu modułu 1–2 zadania do samodzielnego zrobienia.
  Rozwiązanie jest schowane pod przyciskiem.
- **Tabela krok po kroku:** przy 3 zadaniach (schody, siatka, plecak) tabelę
  `dp` da się wypełniać pole po polu przyciskiem „dalej”.

## Moduły

### 0. Rozgrzewka: co trzeba umieć wcześniej

- listy, listy 2D, pętle, funkcje
- rekurencja w skrócie: funkcja, która woła samą siebie
- **Pułapka:** `[[0] * m] * n` robi n razy ten sam wiersz. Zmiana jednego
  pola zmienia całą kolumnę. Poprawnie: `[[0] * m for _ in range(n)]`.
- **Pułapka:** rekurencja bez warunku stopu.

### 1. Po co w ogóle DP: ciąg Fibonacciego

- rekurencja wprost, bez żadnych sztuczek
- liczymy, ile razy funkcja się wywołuje (dla n = 30 to miliony wywołań)
- drzewo wywołań: te same wartości liczone w kółko
- **Pułapka:** `RecursionError` przy dużym n. Python domyślnie pozwala na
  ok. 1000 poziomów rekurencji.

### 2. Dwie cechy zadania na DP

- **nakładające się podproblemy:** te same mniejsze zadania wracają wiele razy
- **optymalna podstruktura:** najlepsze rozwiązanie składa się z najlepszych
  rozwiązań mniejszych części
- porównanie z „dziel i zwyciężaj” (podproblemy się nie powtarzają, np.
  sortowanie przez scalanie) i z algorytmem zachłannym (bierze to, co teraz
  wygląda najlepiej)
- **Pułapka:** algorytm zachłanny wygląda dobrze, a daje zły wynik. Monety
  1, 3, 4 i kwota 6: zachłanny bierze 4 + 1 + 1 (3 monety), a da się 3 + 3
  (2 monety).

### 3. Memoizacja (z góry na dół)

- słownik, w którym zapisujemy policzone wyniki
- gotowiec: `@lru_cache` albo `@cache` z modułu `functools`
- **Pułapka:** lista jako argument funkcji z `@cache` daje
  `TypeError: unhashable type: 'list'`. Rozwiązanie: krotka albo sam indeks.
- **Pułapka:** `def f(n, memo={})` – ten słownik zostaje między wywołaniami
  i miesza wyniki różnych danych.
- **Pułapka:** dalej działa limit rekurencji. `sys.setrecursionlimit`
  pomaga, ale za duży limit może wywalić cały program.

### 4. Tabulacja (z dołu do góry)

- tablica `dp` wypełniana od najmniejszych przypadków, zwykłą pętlą
- oszczędzanie pamięci: 2 zmienne zamiast całej tablicy
- **Pułapka:** tablica o rozmiarze `n` zamiast `n + 1`, więc `dp[n]` nie
  istnieje (`IndexError`).
- **Pułapka:** brak obsługi `n = 0` albo `n = 1`.
- **Pułapka:** zła kolejność wypełniania: używasz pola, którego jeszcze nie
  policzyłeś.

### 5. Przepis na każde zadanie DP: 5 pytań

1. Co znaczy `dp[i]` (albo `dp[i][j]`)? Jedno zdanie po polsku.
2. Jak policzyć `dp[i]` z mniejszych pól? To jest wzór.
3. Jakie są przypadki bazowe (najmniejsze, policzone ręcznie)?
4. W jakiej kolejności wypełniać tablicę?
5. Gdzie leży odpowiedź: `dp[n]`, ostatnie pole, a może maksimum z tablicy?

- jak sprawdzić swoje rozwiązanie: wolna wersja „na siłę” (sprawdza wszystkie
  możliwości) dla małych danych i porównanie wyników z DP
- **Pułapka:** pisanie kodu, zanim padnie odpowiedź na pytanie 1. To główne
  źródło błędów w DP.

### 6. Zadania jednowymiarowe (tablica 1D)

- **Schody:** na ile sposobów wejść na n-ty stopień, robiąc kroki o 1 lub 2.
- **Monety, najmniej sztuk:** ile najmniej monet potrzeba na daną kwotę.
- **Monety, liczba sposobów:** na ile sposobów da się wydać kwotę.
- **Suma bez sąsiadów:** największa suma liczb z listy, gdy nie wolno wziąć
  dwóch stojących obok siebie.
- **Pułapka:** kwoty nie da się wydać. Start od `float('inf')` i sprawdzenie
  na końcu, inaczej wychodzi bzdurny wynik.
- **Pułapka:** przy liczeniu sposobów kolejność pętli decyduje, czy 1 + 2
  i 2 + 1 to jeden sposób, czy dwa.

### 7. Zadania na siatce (tablica 2D)

- liczba ścieżek z lewego górnego rogu do prawego dolnego (ruchy w prawo
  i w dół)
- to samo z przeszkodami
- ścieżka o największej sumie liczb i odtworzenie samej ścieżki
- **Pułapka:** `[[0] * m] * n` (z modułu 0) – tu wychodzi najczęściej.
- **Pułapka:** pomylony wiersz i kolumna (`dp[y][x]`, nie `dp[x][y]`).
- **Pułapka:** pierwszy wiersz i pierwsza kolumna mają osobne zasady.
- **Pułapka:** przeszkoda na polu startowym.

### 8. Problem plecakowy 0/1

- każdy przedmiot ma wagę i wartość, plecak ma pojemność, każdy przedmiot
  bierzemy raz albo wcale
- tablica 2D: przedmioty × pojemność
- odtworzenie, które przedmioty trafiły do plecaka
- wersja z jedną listą zamiast tablicy 2D
- **Pułapka:** w wersji z jedną listą pętla po pojemności musi iść od końca.
  Od początku liczy ten sam przedmiot wiele razy, czyli rozwiązuje inne
  zadanie (plecak bez limitu sztuk).

### 9. Podciągi

- **LCS:** najdłuższy wspólny podciąg dwóch napisów i odtworzenie go
- **LIS:** najdłuższy rosnący podciąg listy liczb, wersja O(n²)
- **Pułapka:** podciąg (litery nie muszą stać obok siebie) to nie podsłowo
  (muszą).
- **Pułapka:** „rosnący” czy „niemalejący”, czyli `<` czy `<=`. Trzeba
  czytać treść zadania słowo po słowie.
- **Pułapka:** tabela LCS ma wymiary `(n + 1) × (m + 1)`, więc litera
  `a[i - 1]` odpowiada wierszowi `i`. Łatwo o przesunięcie o 1.

### 10. DP na danych z pliku (jak na maturze)

- wczytanie danych z pliku `.txt`, rozwiązanie, zapis wyniku do pliku
- **Pułapka:** `\n` na końcu linii – bez `strip()` napis jest o 1 znak
  dłuższy.
- **Pułapka:** liczby wczytują się jako tekst, potrzebne `int()`.
- **Pułapka:** pusta linia na końcu pliku.

### 11. Ściąga

- przepis z 5 pytań
- wszystkie pułapki w jednym miejscu
- tabela: zadanie → co znaczy `dp` → wzór

## Pliki w repo

```
programowanie-dynamiczne/
  PLAN.md       ten plan
  index.html    artefakt (strona do nauki)
  kody/         jeden plik .py na przykład, numerowane po modułach
```

## Do ustalenia

- Czy rekurencja jest już znana? Jeśli tak, moduł 0 będzie krótszy.
