# Moduł 9: najdłuższy wspólny podciąg dwóch napisów (LCS).
# Podciąg: litery w tej samej kolejności, ale NIE muszą stać obok siebie.


def lcs(a, b):
    n, m = len(a), len(b)
    # dp[i][j] = długość LCS dla a[:i] i b[:j]
    #            (pierwsze i liter a, pierwsze j liter b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:            # wiersz i to litera a[i - 1]!
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Odtwarzanie od końca tabeli.
    litery = []
    i, j = n, m
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            litery.append(a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return dp[n][m], "".join(reversed(litery))


print(lcs("ABCBDAB", "BDCABA"))     # długość 4, jeden z kilku dobrych podciągów
print(lcs("KOT", "PIES"))           # (0, '')

# --- testy ---
from itertools import combinations
import random


def jest_podciagiem(s, t):
    it = iter(t)
    return all(litera in it for litera in s)


def na_sile(a, b):
    for dl in range(len(a), -1, -1):
        for idx in combinations(range(len(a)), dl):
            if jest_podciagiem("".join(a[i] for i in idx), b):
                return dl
    return 0


if __name__ == "__main__":
    dl, s = lcs("ABCBDAB", "BDCABA")
    assert dl == 4 and jest_podciagiem(s, "ABCBDAB") and jest_podciagiem(s, "BDCABA")
    random.seed(4)
    for _ in range(300):
        a = "".join(random.choice("ABC") for _ in range(random.randint(0, 7)))
        b = "".join(random.choice("ABC") for _ in range(random.randint(0, 7)))
        dl, s = lcs(a, b)
        assert dl == na_sile(a, b) == len(s)
        assert jest_podciagiem(s, a) and jest_podciagiem(s, b)
    print("OK")
