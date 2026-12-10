# Moduł 6: monety. Najmniej sztuk i liczba sposobów.
INF = float("inf")


def najmniej_monet(kwota, monety):
    # dp[k] = najmniej monet, żeby wydać kwotę k
    dp = [0] + [INF] * kwota          # dp[0] = 0, reszta: "jeszcze nie wiem"
    for k in range(1, kwota + 1):
        for m in monety:
            if m <= k:
                dp[k] = min(dp[k], dp[k - m] + 1)
    if dp[kwota] == INF:
        return -1                     # kwoty nie da się wydać
    return dp[kwota]


def sposoby_bez_kolejnosci(kwota, monety):
    # 1 + 2 i 2 + 1 to TEN SAM sposób.
    # dp[k] = na ile sposobów da się wydać kwotę k
    dp = [1] + [0] * kwota            # kwotę 0 wydajemy na 1 sposób: nic nie dajemy
    for m in monety:                  # pętla ZEWNĘTRZNA: monety
        for k in range(m, kwota + 1):
            dp[k] += dp[k - m]
    return dp[kwota]


def sposoby_z_kolejnoscia(kwota, monety):
    # 1 + 2 i 2 + 1 to DWA różne sposoby.
    dp = [1] + [0] * kwota
    for k in range(1, kwota + 1):     # pętla ZEWNĘTRZNA: kwoty
        for m in monety:
            if m <= k:
                dp[k] += dp[k - m]
    return dp[kwota]


print(najmniej_monet(6, [1, 3, 4]))          # 2  (3 + 3)
print(najmniej_monet(7, [2, 4]))             # -1 (nieparzystej kwoty nie da się)
print(sposoby_bez_kolejnosci(4, [1, 2]))     # 3  (1+1+1+1, 1+1+2, 2+2)
print(sposoby_z_kolejnoscia(4, [1, 2]))      # 5  (tyle samo, co schody(4)!)

# --- testy ---
if __name__ == "__main__":
    assert najmniej_monet(0, [1, 2]) == 0
    assert najmniej_monet(6, [1, 3, 4]) == 2
    assert najmniej_monet(10, [1, 5, 6]) == 2
    assert najmniej_monet(7, [2, 4]) == -1
    assert sposoby_bez_kolejnosci(5, [1, 2, 5]) == 4
    assert sposoby_bez_kolejnosci(4, [1, 2]) == 3
    assert sposoby_z_kolejnoscia(4, [1, 2]) == 5
    print("OK")
