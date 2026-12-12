from itertools import zip_longest

names = ["Asha", "Ravi", "Neha"]
marks = [86, 91, 88]
print(list(zip(names, marks)))

codes = ["C1", "C2", "C3"]
values = [100, 200]
print(list(zip(codes, values)))              # stops at the shortest
print(list(zip_longest(codes, values, fillvalue="N/A")))
try:
    list(zip(codes, values, strict=True))
except ValueError as error:
    print("ValueError:", error)
