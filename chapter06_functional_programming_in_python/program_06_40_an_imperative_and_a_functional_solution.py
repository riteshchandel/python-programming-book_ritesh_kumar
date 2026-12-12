numbers = [4, 7, 2, 9, 5]

# Imperative: commands that update an accumulator
total = 0
for number in numbers:
    if number % 2 == 0:
        total += number
print("imperative:", total)

# Functional: one expression describing the result
print("functional:", sum(filter(lambda n: n % 2 == 0, numbers)))
print("generator :", sum(n for n in numbers if n % 2 == 0))
print("input unchanged:", numbers)
