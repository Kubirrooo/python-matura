# Ćwiczenie z modułu 4: ciąg Tribonacciego tabelą.
# T(0) = 0, T(1) = 1, T(2) = 1, T(n) = T(n - 1) + T(n - 2) + T(n - 3)


def tribonacci(n):
    if n == 0:
        return 0
    if n <= 2:
        return 1
    dp = [0] * (n + 1)
    dp[1] = dp[2] = 1
    for i in range(3, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2] + dp[i - 3]
    return dp[n]


print(tribonacci(10))   # 149

# --- testy ---
if __name__ == "__main__":
    assert [tribonacci(n) for n in range(11)] == [0, 1, 1, 2, 4, 7, 13, 24, 44, 81, 149]
    print("OK")
