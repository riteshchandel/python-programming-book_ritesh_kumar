import copy

matrix = [[1, 2], [3, 4]]
copy_matrix = matrix.copy()
copy_matrix[0].append(99)
print(matrix)
print(copy_matrix)

independent = copy.deepcopy(matrix)
independent[0].append(100)
print(matrix)
print(independent)
