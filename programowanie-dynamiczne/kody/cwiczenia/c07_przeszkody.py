# Ćwiczenie z modułu 7: ile ścieżek na planszy z jedną przeszkodą?
plansza = ["....",
           ".#..",
           "...."]

w, k = len(plansza), len(plansza[0])
dp = [[0] * k for _ in range(w)]
for y in range(w):
    for x in range(k):
        if plansza[y][x] == '#':
            dp[y][x] = 0
        elif y == 0 and x == 0:
            dp[y][x] = 1
        else:
            z_gory = dp[y - 1][x] if y > 0 else 0
            z_lewej = dp[y][x - 1] if x > 0 else 0
            dp[y][x] = z_gory + z_lewej

for wiersz in dp:
    print(wiersz)
# [1, 1, 1, 1]
# [1, 0, 1, 2]
# [1, 1, 2, 4]   -> odpowiedź: 4

# --- testy ---
if __name__ == "__main__":
    assert dp == [[1, 1, 1, 1], [1, 0, 1, 2], [1, 1, 2, 4]]
    print("OK")
