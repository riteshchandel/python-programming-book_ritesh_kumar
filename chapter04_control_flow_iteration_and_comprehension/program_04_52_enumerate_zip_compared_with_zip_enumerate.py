letters = ["a", "b", "c"]
numbers = [10, 20, 30]
print(list(enumerate(zip(letters, numbers))))
print(list(zip(enumerate(letters), numbers)))
