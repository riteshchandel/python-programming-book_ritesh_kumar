import math
import statistics

numbers = [4, 8, 12]
print(len(numbers))                 # built-in function
print(math.sqrt(81))                # function from a library module
print(statistics.mean(numbers))

def cube(number):                   # user-defined function
    return number ** 3

print(cube(4))
print(type(len))
print(type(math.sqrt))
print(type(cube))
