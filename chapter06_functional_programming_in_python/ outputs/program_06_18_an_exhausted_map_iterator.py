values = [1, 2, 3, 4]
result = map(lambda x: x * 2, values)
print(next(result))
print(list(result))
print(list(result))                  # already exhausted

doubled = list(map(lambda x: x * 2, values))   # keep a list instead
print(doubled, sum(doubled), max(doubled))
