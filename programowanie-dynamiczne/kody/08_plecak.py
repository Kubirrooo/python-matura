# Moduł 8: problem plecakowy 0/1. Każdy przedmiot bierzemy raz albo wcale.


def plecak(wagi, wartosci, pojemnosc):
    n = len(wagi)
    # dp[i][p] = największa wartość z PIERWSZYCH i przedmiotów,
    #            gdy plecak mieści p kilogramów
    dp = [[0] * (pojemnosc + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = wagi[i - 1], wartosci[i - 1]     # przedmiot nr i leży pod indeksem i - 1
        for p in range(pojemnosc + 1):
            dp[i][p] = dp[i - 1][p]              # nie bierzemy przedmiotu i
            if w <= p:                           # bierzemy, jeśli się zmieści
                dp[i][p] = max(dp[i][p], dp[i - 1][p - w] + v)

    # Odtwarzanie: jeśli wartość się zmieniła, przedmiot i jest w plecaku.
    wziete = []
    p = pojemnosc
    for i in range(n, 0, -1):
        if dp[i][p] != dp[i - 1][p]:
            wziete.append(i - 1)
            p -= wagi[i - 1]
    wziete.reverse()
    return dp[n][pojemnosc], wziete


def plecak_jedna_lista(wagi, wartosci, pojemnosc):
    dp = [0] * (pojemnosc + 1)
    for w, v in zip(wagi, wartosci):
        for p in range(pojemnosc, w - 1, -1):    # OD KOŃCA!
            dp[p] = max(dp[p], dp[p - w] + v)
    return dp[pojemnosc]


def plecak_zla_petla(wagi, wartosci, pojemnosc):
    dp = [0] * (pojemnosc + 1)
    for w, v in zip(wagi, wartosci):
        for p in range(w, pojemnosc + 1):        # od początku: ŹLE dla 0/1
            dp[p] = max(dp[p], dp[p - w] + v)
    return dp[pojemnosc]


wagi = [1, 3, 4, 5]
wartosci = [1, 4, 5, 7]
print(plecak(wagi, wartosci, 7))               # (9, [1, 2]): przedmioty o wagach 3 i 4
print(plecak_jedna_lista(wagi, wartosci, 7))   # 9
print(plecak_zla_petla([2], [3], 6))           # 9, a jest tylko 1 przedmiot wart 3!

# --- testy ---
from itertools import combinations
import random


def na_sile(wagi, wartosci, pojemnosc):
    n = len(wagi)
    najlepiej = 0
    for ile in range(n + 1):
        for wybor in combinations(range(n), ile):
            if sum(wagi[i] for i in wybor) <= pojemnosc:
                najlepiej = max(najlepiej, sum(wartosci[i] for i in wybor))
    return najlepiej


if __name__ == "__main__":
    assert plecak(wagi, wartosci, 7) == (9, [1, 2])
    assert plecak_jedna_lista([2], [3], 6) == 3
    random.seed(3)
    for _ in range(300):
        n = random.randint(0, 7)
        ws = [random.randint(1, 6) for _ in range(n)]
        vs = [random.randint(1, 10) for _ in range(n)]
        cap = random.randint(0, 15)
        wynik, wziete = plecak(ws, vs, cap)
        assert wynik == na_sile(ws, vs, cap) == plecak_jedna_lista(ws, vs, cap)
        assert sum(ws[i] for i in wziete) <= cap
        assert sum(vs[i] for i in wziete) == wynik
    print("OK")
