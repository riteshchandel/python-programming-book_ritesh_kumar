def add(a, b):
    return a + b

result = map(add, [1, 2, 3])         # wrong arity: no error yet!
print("map object created:", type(result).__name__)
try:
    print(list(result))              # the error appears only now
except TypeError as e:
    print("TypeError:", e)

try:
    list(map(5, [1, 2]))
except TypeError as e:
    print("TypeError:", e)
