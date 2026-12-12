marks = [35, 72, 48, 29, 90, 64]

# 1. Imperative
passed = []
for mark in marks:
    if mark >= 40:
        passed.append(mark)
average = sum(passed) / len(passed) if passed else 0
print("imperative   :", passed, round(average, 2))

# 2. Functional tools
passed = list(filter(lambda m: m >= 40, marks))
print("filter()     :", passed,
      round(sum(passed) / len(passed) if passed else 0, 2))

# 3. Comprehension
passed = [m for m in marks if m >= 40]
print("comprehension:", passed,
      round(sum(passed) / len(passed) if passed else 0, 2))
