numbers = range(1, 11)
evens = (n for n in numbers if n % 2 == 0)     # stage 1
cubes = (n ** 3 for n in evens)                # stage 2
print(list(cubes))                             # stage 3 consumes

data = [12, 5, 18, 7, 24, 9]
print([x * x for x in data if x >= 10])        # a list, kept
print(sum(x * x for x in data if x >= 10))     # a total, nothing kept
