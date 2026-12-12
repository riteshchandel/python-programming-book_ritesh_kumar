numbers = [1, 2]
reference = numbers
numbers += [3]                 # extends the same list in place
print(numbers, reference)

numbers = numbers + [4]        # builds a new list and rebinds
print(numbers, reference)

total = 100
total -= 15                    # numbers are immutable: rebinding
total *= 2
print(total)
