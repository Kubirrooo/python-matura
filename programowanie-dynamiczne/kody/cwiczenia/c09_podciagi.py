# Ćwiczenie z modułu 9: LCS dwóch słów i LIS listy liczb.


def lcs_dlugosc(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[len(a)][len(b)]


def lis(liczby):
    if not liczby:
        return 0
    dp = [1] * len(liczby)
    for i in range(len(liczby)):
        for j in range(i):
            if liczby[j] < liczby[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


print(lcs_dlugosc("ALGORYTM", "LOGARYTM"))      # 6, np. LGRYTM albo LORYTM
print(lis([0, 8, 4, 12, 2, 10, 6, 14, 1, 9]))   # 4, np. 0, 4, 10, 14

# --- testy ---
if __name__ == "__main__":
    assert lcs_dlugosc("ALGORYTM", "LOGARYTM") == 6
    assert lis([0, 8, 4, 12, 2, 10, 6, 14, 1, 9]) == 4
    print("OK")
