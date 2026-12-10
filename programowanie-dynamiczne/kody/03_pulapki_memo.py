# Moduł 3: trzy pułapki memoizacji. Każda wypisuje, co poszło nie tak.
import sys
from functools import cache


# Pułapka 1: lista jako argument funkcji z @cache.
@cache
def suma(liczby):
    return sum(liczby)


try:
    suma([1, 2, 3])
except TypeError as blad:
    print("Pułapka 1:", blad)          # unhashable type: 'list'
print("Naprawa:", suma((1, 2, 3)))    # krotka działa: 6


# Pułapka 2: słownik jako domyślny argument (memo={}).
# Ten słownik powstaje RAZ i zostaje między wywołaniami.
def najmniej_monet(kwota, monety, memo={}):
    if kwota == 0:
        return 0
    if kwota in memo:
        return memo[kwota]
    najlepiej = float("inf")
    for m in monety:
        if m <= kwota:
            najlepiej = min(najlepiej, najmniej_monet(kwota - m, monety, memo) + 1)
    memo[kwota] = najlepiej
    return najlepiej


print("Pułapka 2:", najmniej_monet(6, [1, 3, 4]))   # 2, dobrze (3 + 3)
print("Pułapka 2:", najmniej_monet(6, [1]))         # 2, ŹLE! Z samych jedynek to 6.


# Pułapka 3: limit rekurencji działa też z @cache.
@cache
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


print("Limit rekurencji:", sys.getrecursionlimit())  # zwykle 1000
try:
    fib(5000)
except RecursionError as blad:
    print("Pułapka 3:", blad)

# Naprawa bez ruszania limitu: liczymy po kolei od małych n.
# Każde wywołanie schodzi wtedy tylko o 1-2 poziomy, bo reszta jest w pamięci.
for i in range(5001):
    fib(i)
print("Naprawa: fib(5000) ma", len(str(fib(5000))), "cyfr")

# --- testy ---
if __name__ == "__main__":
    assert najmniej_monet(6, [1]) == 2       # pokazuje błąd: powinno być 6
    assert len(str(fib(5000))) == 1045
    print("OK")
