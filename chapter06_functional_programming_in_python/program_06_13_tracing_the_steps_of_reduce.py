from functools import reduce

def add_and_show(accumulated, value):
    result = accumulated + value
    print(f"  {accumulated:>3} + {value:>2} = {result}")
    return result

print("Total:", reduce(add_and_show, [5, 10, 15, 20]))
print("With initial value 100:")
print("Total:", reduce(add_and_show, [5, 10, 15, 20], 100))

print(reduce(lambda a, x: a * x, [], 1))     # empty: initial value
try:
    reduce(lambda a, x: a + x, [])
except TypeError as e:
    print("TypeError:", e)
