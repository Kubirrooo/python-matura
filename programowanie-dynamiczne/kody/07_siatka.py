# Moduł 7: zadania na siatce. Ruchy tylko w prawo i w dół.
# Uwaga na kolejność indeksów: dp[y][x], czyli najpierw WIERSZ, potem KOLUMNA.


def liczba_sciezek(w, k):
    # dp[y][x] = na ile sposobów można dojść do pola (y, x)
    dp = [[0] * k for _ in range(w)]
    for y in range(w):
        for x in range(k):
            if y == 0 or x == 0:
                dp[y][x] = 1                        # brzeg: tylko 1 droga
            else:
                dp[y][x] = dp[y - 1][x] + dp[y][x - 1]   # z góry + z lewej
    return dp[w - 1][k - 1]


def sciezki_z_przeszkodami(plansza):
    # plansza: lista napisów, '#' to przeszkoda, '.' to wolne pole
    w, k = len(plansza), len(plansza[0])
    dp = [[0] * k for _ in range(w)]
    for y in range(w):
        for x in range(k):
            if plansza[y][x] == '#':
                dp[y][x] = 0                        # na przeszkodę nie wejdziesz
            elif y == 0 and x == 0:
                dp[y][x] = 1                        # start
            else:
                z_gory = dp[y - 1][x] if y > 0 else 0
                z_lewej = dp[y][x - 1] if x > 0 else 0
                dp[y][x] = z_gory + z_lewej
    return dp[w - 1][k - 1]


def najwieksza_suma(siatka):
    w, k = len(siatka), len(siatka[0])
    # dp[y][x] = największa suma na drodze od startu do pola (y, x)
    dp = [[0] * k for _ in range(w)]
    for y in range(w):
        for x in range(k):
            if y == 0 and x == 0:
                poprzednie = 0
            elif y == 0:
                poprzednie = dp[y][x - 1]           # pierwszy wiersz: tylko z lewej
            elif x == 0:
                poprzednie = dp[y - 1][x]           # pierwsza kolumna: tylko z góry
            else:
                poprzednie = max(dp[y - 1][x], dp[y][x - 1])
            dp[y][x] = siatka[y][x] + poprzednie

    # Odtwarzanie drogi: od mety cofamy się tam, skąd przyszła większa suma.
    droga = []
    y, x = w - 1, k - 1
    while True:
        droga.append((y, x))
        if y == 0 and x == 0:
            break
        if y == 0:
            x -= 1
        elif x == 0:
            y -= 1
        elif dp[y - 1][x] >= dp[y][x - 1]:
            y -= 1
        else:
            x -= 1
    droga.reverse()                                 # zbieraliśmy od końca
    return dp[w - 1][k - 1], droga


print(liczba_sciezek(3, 3))                         # 6
print(sciezki_z_przeszkodami(["...",
                              ".#.",
                              "..."]))              # 2
print(najwieksza_suma([[1, 3, 1],
                       [1, 5, 1],
                       [4, 2, 1]]))
# (12, [(0, 0), (0, 1), (1, 1), (2, 1), (2, 2)])

# --- testy ---
from math import comb
import random


def suma_na_sile(siatka, y=0, x=0):
    w, k = len(siatka), len(siatka[0])
    if y == w - 1 and x == k - 1:
        return siatka[y][x]
    opcje = []
    if y + 1 < w:
        opcje.append(suma_na_sile(siatka, y + 1, x))
    if x + 1 < k:
        opcje.append(suma_na_sile(siatka, y, x + 1))
    return siatka[y][x] + max(opcje)


if __name__ == "__main__":
    for w in range(1, 7):
        for k in range(1, 7):
            assert liczba_sciezek(w, k) == comb(w + k - 2, w - 1)
    assert sciezki_z_przeszkodami(["#.."]) == 0
    assert sciezki_z_przeszkodami(["..#.", "...."]) == 2   # za '#' w 1. wierszu są zera
    assert sciezki_z_przeszkodami(["....", "....", "...."]) == liczba_sciezek(3, 4)
    random.seed(2)
    for _ in range(200):
        w, k = random.randint(1, 5), random.randint(1, 5)
        siatka = [[random.randint(0, 9) for _ in range(k)] for _ in range(w)]
        wynik, droga = najwieksza_suma(siatka)
        assert wynik == suma_na_sile(siatka)
        assert sum(siatka[y][x] for y, x in droga) == wynik
        assert droga[0] == (0, 0) and droga[-1] == (w - 1, k - 1)
    print("OK")
