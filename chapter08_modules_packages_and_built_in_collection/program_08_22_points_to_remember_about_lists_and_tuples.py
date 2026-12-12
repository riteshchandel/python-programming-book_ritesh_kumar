numbers = [10, 20, 30]
numbers.append(40)
numbers.extend([50, 60])
numbers.insert(1, 15)
numbers.remove(30)
last = numbers.pop()
print(numbers, "popped", last)

a, b = [1, 2], [1, 2]
a.append([3, 4]); b.extend([3, 4])
print(a, b)

point = 4, 7                       # packing
x, y = point                       # unpacking
print(type(point).__name__, x, y)
print(type((5)).__name__, type((5,)).__name__)

data = ([10, 20], "record")        # a tuple holding a list
data[0].append(30)
print(data)
