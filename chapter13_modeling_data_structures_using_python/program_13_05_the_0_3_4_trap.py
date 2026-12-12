grid = [[0] * 3] * 4                   # four references to ONE row
grid[0][1] = 7
print(grid)
print(len({id(row) for row in grid}), "distinct row object(s)")

grid = [[0] * 3 for _ in range(4)]       # four separate rows
grid[0][1] = 7
print(grid)
print(len({id(row) for row in grid}), "distinct row object(s)")
