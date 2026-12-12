from functools import reduce

def compose_two(outer, inner):
    def composed(value):
        return outer(inner(value))
    return composed

def compose(*functions):
    """compose(f, g, h)(x) == f(g(h(x))): applied right to left."""
    return reduce(compose_two, functions, lambda x: x)

def pipe(value, *functions):
    """Pass value through the functions from left to right."""
    for function in functions:
        value = function(value)
    return value

add_two = lambda x: x + 2
double = lambda x: x * 2
subtract_one = lambda x: x - 1

print(compose_two(double, add_two)(3))               # (3+2)*2
print(compose(subtract_one, double, add_two)(3))     # ((3+2)*2)-1
print(pipe(3, add_two, double, subtract_one))        # same order
print(compose()(42))                                 # identity
