numbers = [2, 4, 6, 8, 10]
squares = (number ** 2 for number in numbers)
print(type(squares).__name__)
print(next(squares), next(squares))
print(list(squares))                      # the remaining values

total = sum(n * n for n in numbers)       # no extra parentheses
print(total)
print(max((len(w), w) for w in ["lambda", "yield", "decorator"]))
