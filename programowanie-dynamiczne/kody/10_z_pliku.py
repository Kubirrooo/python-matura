# Moduł 10: DP na danych z pliku, jak na maturze.
# W pliku dane_ciagi.txt każda linia to ciąg liczb oddzielonych spacjami.
# Dla każdej linii liczymy długość najdłuższego rosnącego podciągu
# i zapisujemy wyniki do pliku wyniki_ciagi.txt.
from pathlib import Path

FOLDER = Path(__file__).parent        # folder, w którym leży ten skrypt


def lis(liczby):
    if not liczby:
        return 0
    dp = [1] * len(liczby)
    for i in range(len(liczby)):
        for j in range(i):
            if liczby[j] < liczby[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


wyniki = []
with open(FOLDER / "dane_ciagi.txt", encoding="utf-8") as plik:
    for linia in plik:
        linia = linia.strip()             # usuwa '\n' i spacje z brzegów
        if not linia:                     # pusta linia (np. na końcu pliku)
            continue
        liczby = [int(x) for x in linia.split()]   # tekst -> liczby
        wyniki.append(lis(liczby))

with open(FOLDER / "wyniki_ciagi.txt", "w", encoding="utf-8") as plik:
    for nr, wynik in enumerate(wyniki, start=1):
        print(nr, wynik, file=plik)

print(wyniki)                             # [4, 4, 1, 10]

# --- testy ---
if __name__ == "__main__":
    assert wyniki == [4, 4, 1, 10]
    print("OK")
