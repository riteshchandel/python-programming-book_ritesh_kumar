def add_and_print(a, b):
    print(a + b)

def add_and_return(a, b):
    return a + b

first = add_and_print(4, 6)          # displays 10
second = add_and_return(4, 6)
print("First result :", first)
print("Second result:", second)

print(add_and_return(3, 4) * 2)      # a returned value composes
try:
    print(add_and_print(3, 4) * 2)
except TypeError as e:
    print("TypeError:", e)
