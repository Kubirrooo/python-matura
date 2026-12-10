# Ćwiczenie z modułu 5: schody, ale kroki o 1, 2 lub 3.
# dp[i] = dp[i - 1] + dp[i - 2] + dp[i - 3]  (o ile indeks nie jest ujemny)


def schody(n, kroki=(1, 2, 3)):
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        for k in kroki:
            if k <= i:
                dp[i] += dp[i - k]
    return dp[n]


print(schody(5))        # 13

# --- testy ---
if __name__ == "__main__":
    assert [schody(n) for n in range(6)] == [1, 1, 2, 4, 7, 13]
    assert [schody(n, (1, 2)) for n in range(6)] == [1, 1, 2, 3, 5, 8]
    print("OK")
