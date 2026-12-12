def is_even(n):
    return n % 2 == 0

values = [3, 8, 11, 14, 17, 20]
print(list(filter(is_even, values)))

marks = [32, 78, 45, 91, 28, 67]
print(list(filter(lambda m: m >= 40, marks)))

items = [0, 5, "", "Python", None, [], [1, 2]]
print(list(filter(None, items)))             # keeps truthy items

# Pitfall: 0.0 rainfall is a valid reading, but filter(None)
# throws it away together with the missing readings
rain_mm = [12.5, 0.0, None, 3.2, 0.0, None, 7.8]
print(list(filter(None, rain_mm)))
print(list(filter(lambda r: r is not None, rain_mm)))
