data = {"CSE": [120, 118], "ECE": [60]}

for dept, year in [("CSE", 1), ("ECE", 1), ("ME", 0)]:
    try:
        print(dept, data[dept][year])
    except LookupError as e:         # parent of KeyError, IndexError
        print(dept, "->", type(e).__name__, e)

for expr in ["7 / 0", "7 // 0", "2.0 ** 10000"]:
    try:
        eval(expr)
    except ArithmeticError as e:         # parent of both
        print(f"{expr:14}{type(e).__name__}: {e}")
