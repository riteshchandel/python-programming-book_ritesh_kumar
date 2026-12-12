def weighted(mark, weight):
    return mark * weight

marks = [80, 75, 92]
weights = [0.2, 0.3, 0.5]
parts = list(map(weighted, marks, weights))
print(parts, round(sum(parts), 1))

print(list(map(pow, [2, 3, 4], [5, 2])))     # stops at the shorter
print(list(map(max, [3, 8, 1], [5, 2, 9], [4, 4, 4])))
