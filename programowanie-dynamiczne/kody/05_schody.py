# Moduł 5: przepis z 5 pytań na przykładzie schodów.
# Na ile sposobów można wejść na n-ty stopień, robiąc kroki o 1 lub 2?
from itertools import product


# 1. dp[i] = na ile sposobów można stanąć na stopniu i
# 2. dp[i] = dp[i - 1] + dp[i - 2]   (ostatni krok był o 1 albo o 2)
# 3. dp[0] = 1 (stoimy na dole: 1 sposób, "nic nie robię"), dp[1] = 1
# 4. od i = 2 w górę, bo dp[i] potrzebuje mniejszych
# 5. odpowiedź: dp[n]
def schody(n):
    if n <= 1:
        return 1
    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]


# Sprawdzanie "na siłę": wypisuję WSZYSTKIE ciągi kroków i liczę te,
# które sumują się do n. Wolne, ale proste, więc trudno w nim o błąd.
def schody_na_sile(n):
    ile = 0
    for dlugosc in range(n + 1):
        for kroki in product((1, 2), repeat=dlugosc):
            if sum(kroki) == n:
                ile += 1
    return ile


for n in range(1, 16):
    assert schody(n) == schody_na_sile(n), n
print("Obie wersje zgodne dla n = 1..15")
print(schody(10))   # 89

# --- testy ---
if __name__ == "__main__":
    assert [schody(n) for n in range(8)] == [1, 1, 2, 3, 5, 8, 13, 21]
    print("OK")
