values = [2, 3, 2, 4, 3]
print([value * 10 for value in values])
print(sorted({value * 10 for value in values}))
print({value: value * 10 for value in values})
