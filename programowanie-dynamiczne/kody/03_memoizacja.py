# Moduł 3: memoizacja, czyli "zapamiętuję, co już policzyłem".
from functools import cache


# Sposób 1: własny słownik z wynikami.
def fib_slownik(n, memo):
    if n < 2:
        return n
    if n in memo:                 # już liczone? oddaj z pamięci
        return memo[n]
    memo[n] = fib_slownik(n - 1, memo) + fib_slownik(n - 2, memo)
    return memo[n]


# Sposób 2: gotowiec z functools. Python sam pamięta wyniki.
@cache
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


print(fib_slownik(30, {}))   # 832040, tylko 59 wywołań zamiast 2,7 mln
print(fib(100))              # 354224848179261915075

# --- testy ---
if __name__ == "__main__":
    assert [fib(n) for n in range(10)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    assert fib_slownik(30, {}) == fib(30) == 832040
    assert fib(100) == 354224848179261915075
    print("OK")
