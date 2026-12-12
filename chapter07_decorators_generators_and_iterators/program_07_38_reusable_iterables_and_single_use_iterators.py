values = [2, 4, 6]
print(list(values), list(values))         # list: reusable

gen = (x * 2 for x in values)
print(list(gen), list(gen))               # generator: empty 2nd time

it = iter([1, 2, 3, 4, 5, 6])
print(list(zip(it, it)))                  # one iterator, shared:
                                          # items are paired off
print(3 in (x for x in values), 3 in (x for x in values if x > 4))
