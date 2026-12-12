from functools import reduce

def keep(x):
    print(f"  filter checks {x}")
    return x > 0 and x % 2 == 0

def square(x):
    print(f"  map squares {x}")
    return x * x

def add(acc, x):
    print(f"  reduce adds {x} to {acc}")
    return acc + x

values = [-4, 3, 6, 8]
stage1 = filter(keep, values)        # nothing runs yet
stage2 = map(square, stage1)         # nothing runs yet
print("Pipeline built; now reduce pulls the values:")
print("Total:", reduce(add, stage2, 0))
