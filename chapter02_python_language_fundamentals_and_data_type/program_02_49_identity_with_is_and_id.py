items_a = [1, 2, 3]
items_b = items_a
items_c = [1, 2, 3]

print(items_a is items_b, id(items_a) == id(items_b))
print(items_a is items_c, items_a == items_c)
whole, real = 5, 5.0
print(whole == real, whole is real)
