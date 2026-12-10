# Moduł 2: algorytm zachłanny. Wygląda dobrze, a potrafi dać zły wynik.
# Zadanie: ile najmniej monet potrzeba, żeby wydać kwotę?


def zachlanny(kwota, monety):
    """Zawsze bierze największą monetę, która się mieści."""
    ile = 0
    for m in sorted(monety, reverse=True):
        ile += kwota // m      # ile razy mieści się moneta m
        kwota %= m             # co zostało do wydania
    if kwota != 0:
        return None            # nie udało się wydać całej kwoty
    return ile


print(zachlanny(6, [1, 2, 5]))   # 2  (5 + 1)       -> dobrze
print(zachlanny(6, [1, 3, 4]))   # 3  (4 + 1 + 1)   -> ŹLE, da się 2: 3 + 3

# --- testy ---
if __name__ == "__main__":
    assert zachlanny(6, [1, 2, 5]) == 2
    assert zachlanny(6, [1, 3, 4]) == 3
    assert zachlanny(10, [1, 5, 6]) == 5      # 6 + 1 + 1 + 1 + 1, a da się 5 + 5
    assert zachlanny(7, [2, 4]) is None
    print("OK")
