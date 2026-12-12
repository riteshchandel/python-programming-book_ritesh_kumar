print(hash(42), hash((1, 2)) == hash((1, 2)))
lookup = {("Delhi", 2026): "venue and year"}
print(lookup[("Delhi", 2026)])

for candidate in ([1, 2], {"a": 1}, {1, 2}, ([1, 2], 3)):
    try:
        hash(candidate)
    except TypeError as e:
        print(f"{str(candidate):12} -> TypeError: {e}")

print(hash(frozenset({1, 2})) == hash(frozenset({2, 1})))
