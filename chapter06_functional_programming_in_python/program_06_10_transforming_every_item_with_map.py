def to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

temps_c = [0, 10, 20, 30, 40]
converted = map(to_fahrenheit, temps_c)
print(type(converted).__name__)          # a lazy map object
print(list(converted))

# Live example: one line of a CSV file -> numbers
line = "2026-11-13,45,67,89,72"
date, *scores = line.split(",")
scores = list(map(int, scores))
print(date, scores, sum(scores))

print(list(map(str.upper, ["delhi", "pune", "agra"])))
