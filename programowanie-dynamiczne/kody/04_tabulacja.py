# Moduł 4: tabulacja, czyli tabela wypełniana od dołu zwykłą pętlą.


def fib_tabela(n):
    dp = [0] * (n + 1)          # n + 1 pól: od dp[0] do dp[n]
    if n >= 1:                  # bez tego if-a fib_tabela(0) daje IndexError
        dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]


# Z tabeli potrzebne są tylko 2 ostatnie pola, więc wystarczą 2 zmienne.
def fib_dwie_zmienne(n):
    a, b = 0, 1                 # a = F(i), b = F(i + 1), na start i = 0
    for _ in range(n):
        a, b = b, a + b         # przesuwamy się o 1 w prawo
    return a


print(fib_tabela(30))           # 832040
print(fib_dwie_zmienne(5000) == fib_tabela(5000))   # True, i żadnej rekurencji

# --- testy ---
if __name__ == "__main__":
    for n in range(50):
        assert fib_tabela(n) == fib_dwie_zmienne(n)
    assert fib_tabela(0) == 0 and fib_tabela(1) == 1
    assert fib_tabela(100) == 354224848179261915075
    print("OK")
