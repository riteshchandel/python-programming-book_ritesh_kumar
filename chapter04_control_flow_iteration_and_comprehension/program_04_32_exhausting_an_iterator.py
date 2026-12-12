numbers = [1, 2, 3]
iterator = iter(numbers)
print(list(iterator))
print(list(iterator))      # already exhausted
print(list(numbers))       # the list can give a new iterator

data = iter(["A"])
print(next(data))
try:
    next(data)
except StopIteration:
    print("StopIteration: the iterator is exhausted")
