import sys

def sum_natural(n):
    return 0 if n == 0 else n + sum_natural(n - 1)

def sum_iterative(n):
    total = 0
    for value in range(1, n + 1):
        total += value
    return total

print("Recursion limit:", sys.getrecursionlimit())
print(sum_natural(900))
try:
    print(sum_natural(5000))
except RecursionError as e:
    print("RecursionError:", e)
print(sum_iterative(5000))
