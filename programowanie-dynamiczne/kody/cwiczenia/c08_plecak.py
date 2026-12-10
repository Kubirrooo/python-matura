# Ćwiczenie z modułu 8: plecak o pojemności 5,
# przedmioty: (waga 2, wartość 3), (waga 3, wartość 4), (waga 4, wartość 6).


def plecak(wagi, wartosci, pojemnosc):
    n = len(wagi)
    dp = [[0] * (pojemnosc + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = wagi[i - 1], wartosci[i - 1]
        for p in range(pojemnosc + 1):
            dp[i][p] = dp[i - 1][p]
            if w <= p:
                dp[i][p] = max(dp[i][p], dp[i - 1][p - w] + v)
    wziete = []
    p = pojemnosc
    for i in range(n, 0, -1):
        if dp[i][p] != dp[i - 1][p]:
            wziete.append(i - 1)
            p -= wagi[i - 1]
    return dp[n][pojemnosc], wziete[::-1]


print(plecak([2, 3, 4], [3, 4, 6], 5))   # (7, [0, 1]): wagi 2 + 3, wartość 3 + 4
# Pułapka: najcenniejszy przedmiot (waga 4, wartość 6) NIE wchodzi do wyniku.

# --- testy ---
if __name__ == "__main__":
    assert plecak([2, 3, 4], [3, 4, 6], 5) == (7, [0, 1])
    print("OK")
