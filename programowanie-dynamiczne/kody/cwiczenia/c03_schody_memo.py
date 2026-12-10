# Ćwiczenie z modułu 3: schody (kroki o 1 lub 2) z memoizacją.
from functools import cache


@cache
def schody(n):
    if n <= 1:          # na stopień 0 i 1 jest po 1 sposobie
        return 1
    return schody(n - 1) + schody(n - 2)


print(schody(10))       # 89

# --- testy ---
if __name__ == "__main__":
    assert [schody(n) for n in range(8)] == [1, 1, 2, 3, 5, 8, 13, 21]
    print("OK")
