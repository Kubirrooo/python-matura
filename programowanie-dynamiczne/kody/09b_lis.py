# Moduł 9: najdłuższy rosnący podciąg (LIS), wersja O(n²).


def lis(liczby):
    n = len(liczby)
    if n == 0:
        return 0                        # bez tego max([]) daje ValueError
    # dp[i] = długość najdłuższego rosnącego podciągu,
    #         który KOŃCZY SIĘ na liczby[i]
    dp = [1] * n                        # sama liczba to podciąg długości 1
    for i in range(n):
        for j in range(i):
            if liczby[j] < liczby[i]:   # ściśle rosnący. Niemalejący: <=
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)                      # odpowiedź: maksimum, NIE dp[-1]


print(lis([10, 9, 2, 5, 3, 7, 101, 18]))   # 4  (np. 2, 3, 7, 18)
print(lis([5, 5, 5]))                      # 1  (ściśle rosnący)
print(lis([3, 4, 1]))                      # 2  (dp = [1, 2, 1], a dp[-1] to 1!)

# --- testy ---
from itertools import combinations
import random


def na_sile(liczby):
    for dl in range(len(liczby), 0, -1):
        for idx in combinations(range(len(liczby)), dl):
            wybrane = [liczby[i] for i in idx]
            if all(a < b for a, b in zip(wybrane, wybrane[1:])):
                return dl
    return 0


if __name__ == "__main__":
    assert lis([]) == 0
    random.seed(5)
    for _ in range(300):
        liczby = [random.randint(0, 6) for _ in range(random.randint(0, 9))]
        assert lis(liczby) == na_sile(liczby), liczby
    print("OK")
