# Moduł 6: największa suma liczb, gdy nie wolno wziąć dwóch sąsiednich.
from itertools import combinations
import random


def bez_sasiadow(liczby):
    n = len(liczby)
    # dp[i] = największa suma z PIERWSZYCH i liczb (liczby[0] .. liczby[i - 1])
    dp = [0] * (n + 1)                # dp[0] = 0: z zera liczb suma 0
    for i in range(1, n + 1):
        nie_biore = dp[i - 1]
        biore = liczby[i - 1] + (dp[i - 2] if i >= 2 else 0)
        dp[i] = max(nie_biore, biore)
    return dp[n]


print(bez_sasiadow([2, 7, 9, 3, 1]))   # 12  (2 + 9 + 1)
print(bez_sasiadow([5, 1, 1, 5]))      # 10  (5 + 5)
print(bez_sasiadow([-3, -1]))          # 0   (nic nie bierzemy; czy wolno? patrz treść!)


# --- testy ---
def na_sile(liczby):
    najlepiej = 0                     # pusty wybór też się liczy
    n = len(liczby)
    for ile in range(1, n + 1):
        for wybor in combinations(range(n), ile):
            if all(b - a > 1 for a, b in zip(wybor, wybor[1:])):
                najlepiej = max(najlepiej, sum(liczby[i] for i in wybor))
    return najlepiej


if __name__ == "__main__":
    assert bez_sasiadow([]) == 0
    random.seed(1)
    for _ in range(300):
        liczby = [random.randint(-5, 20) for _ in range(random.randint(0, 9))]
        assert bez_sasiadow(liczby) == na_sile(liczby), liczby
    print("OK")
