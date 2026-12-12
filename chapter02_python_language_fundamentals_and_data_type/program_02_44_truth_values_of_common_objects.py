values = [0, 0.0, None, "", [], {}, "0", [0], "False"]
for value in values:
    print(f"{value!r:8} -> {bool(value)}")
