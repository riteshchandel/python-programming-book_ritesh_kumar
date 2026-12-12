def apply_twice(function, value):
    return function(function(value))

def transform_all(values, operation):
    return [operation(v) for v in values]

def select(values, condition):
    return [v for v in values if condition(v)]

def is_multiple_of_three(n):
    return n % 3 == 0

numbers = [-3, 0, 2, 3, 6, 8, 9]
print(apply_twice(lambda x: x * x, 3))
print(apply_twice(str.strip, "  data  "))
print(transform_all(numbers, abs))
print(select(numbers, is_multiple_of_three))
print(select(numbers, lambda n: n > 0))
