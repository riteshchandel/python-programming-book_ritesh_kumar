pairs = [(row, column) for row in range(2) for column in range(3)]
print(pairs)

matrix = [[2, 4, 6], [8, 10, 12], [14, 16, 18]]
print([value for row in matrix for value in row])   # flatten

table = [[row * column for column in range(1, 4)]
         for row in range(1, 4)]
print(table)                                       # a list of lists

print([(r, c) for r in range(3) for c in range(3) if (r + c) % 2 == 0])
