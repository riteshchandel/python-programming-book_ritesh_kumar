add = lambda x, y: x + y

def add_values(x, y):
    return x + y

print(add(8, 5), add_values(8, 5))
print(type(add).__name__, type(add_values).__name__)
print(add.__name__, "|", add_values.__name__)
print((lambda n: n * n)(9))             # created and called at once
