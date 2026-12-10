# Ćwiczenie z modułu 6: na ile sposobów wydać 10 zł monetami 2, 3, 5, 6?
# Kolejność się nie liczy, więc pętla zewnętrzna idzie po monetach.


def sposoby(kwota, monety):
    dp = [1] + [0] * kwota
    for m in monety:
        for k in range(m, kwota + 1):
            dp[k] += dp[k - m]
    return dp[kwota]


print(sposoby(10, [2, 3, 5, 6]))   # 5
# 2+2+2+2+2, 2+2+3+3, 2+3+5, 5+5, 2+2+6

# --- testy ---
if __name__ == "__main__":
    assert sposoby(10, [2, 3, 5, 6]) == 5
    print("OK")
