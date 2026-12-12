import math
import operator
from functools import reduce
from itertools import accumulate

values = [18, 42, 7, 31, 25]
print(reduce(lambda a, b: a if a > b else b, values), max(values))
print(reduce(operator.mul, [2, 3, 4], 1), math.prod([2, 3, 4]))

words = ["functional", "programming", "in", "Python"]
print(reduce(lambda a, b: a + " " + b, words))
print(" ".join(words))                       # clearer and faster

# Live example: running balance of a bank statement
opening = 5000
transactions = [-1200, 2500, -800, -3100, 1500]
print(list(accumulate(transactions, initial=opening)))
print("Closing balance:", reduce(operator.add, transactions, opening))
