# Moduł 1: ciąg Fibonacciego rekurencyjnie, bez żadnych sztuczek.
# F(0) = 0, F(1) = 1, F(n) = F(n - 1) + F(n - 2)

wywolania = 0          # licznik: ile razy funkcja się wywołała


def fib(n):
    global wywolania
    wywolania += 1
    if n < 2:          # przypadki bazowe: F(0) = 0, F(1) = 1
        return n
    return fib(n - 1) + fib(n - 2)


for n in (10, 20, 30):
    wywolania = 0
    wynik = fib(n)
    print(f"fib({n}) = {wynik}, wywołań: {wywolania}")

# --- testy ---
if __name__ == "__main__":
    assert [fib(n) for n in range(10)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    wywolania = 0
    fib(5)
    assert wywolania == 15
    print("OK")
