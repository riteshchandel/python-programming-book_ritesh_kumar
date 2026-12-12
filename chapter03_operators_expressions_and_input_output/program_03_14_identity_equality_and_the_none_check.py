list_a = [2, 4, 6]
list_b = [2, 4, 6]
list_c = list_a

print(list_a == list_b, list_a is list_b, list_a is list_c)
list_c.append(8)
print(list_a)

result = None
if result is None:
    print("No result was produced")
