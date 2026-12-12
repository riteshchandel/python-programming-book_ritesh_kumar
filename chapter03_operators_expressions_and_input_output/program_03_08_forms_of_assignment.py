x = y = 0                          # chained assignment
first, second, third = 10, 20, 30  # unpacking
print(x, y, first, second, third)

head, *rest = [95, 88, 72, 64]     # starred unpacking
print(head, rest)

a = b = []                         # both names share ONE list
a.append("item")
print(a, b)

left, right = 10, 20
left, right = right, left          # swap without a temporary variable
print(left, right)
