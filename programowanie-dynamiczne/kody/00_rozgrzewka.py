# Moduł 0: rozgrzewka. Listy 2D i rekurencja.

# Lista 2D (tabela) o 2 wierszach i 3 kolumnach.
# ŹLE: [[0] * 3] * 2 robi 2 razy TEN SAM wiersz.
zle = [[0] * 3] * 2
zle[0][0] = 5
print(zle)        # [[5, 0, 0], [5, 0, 0]]  <- zmienił się też drugi wiersz!

# DOBRZE: każdy wiersz to osobna lista.
dobrze = [[0] * 3 for _ in range(2)]
dobrze[0][0] = 5
print(dobrze)     # [[5, 0, 0], [0, 0, 0]]


# Rekurencja: funkcja, która woła samą siebie.
# Silnia: n! = n * (n - 1)!, a 0! = 1.
def silnia(n):
    if n == 0:             # warunek stopu (przypadek bazowy)
        return 1
    return n * silnia(n - 1)


print(silnia(5))  # 120

# --- testy ---
if __name__ == "__main__":
    assert zle == [[5, 0, 0], [5, 0, 0]]
    assert dobrze == [[5, 0, 0], [0, 0, 0]]
    assert silnia(0) == 1 and silnia(5) == 120
    print("OK")
