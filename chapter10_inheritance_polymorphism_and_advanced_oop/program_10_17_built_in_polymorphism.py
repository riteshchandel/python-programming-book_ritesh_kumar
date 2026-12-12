for value in ["Delhi", [3, 1, 2], {"a": 1}, range(10)]:
    print(f"{type(value).__name__:6} len = {len(value)}")
print(2 + 3, "2" + "3", [2] + [3], (2,) + (3,))
