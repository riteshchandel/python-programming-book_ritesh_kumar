from functools import reduce

def compose(*functions):
    return reduce(lambda f, g: lambda x: f(g(x)), functions,
                  lambda x: x)

f = lambda x: 3 * x
g = lambda x: x + 4
h = lambda x: x ** 2
identity = lambda x: x
data = range(-3, 4)

left = compose(compose(f, g), h)
right = compose(f, compose(g, h))
print("associative:", all(left(x) == right(x) for x in data))
print("identity   :", all(compose(identity, f)(x) == f(x)
                          for x in data))
print("commutative:", all(compose(f, g)(x) == compose(g, f)(x)
                          for x in data))

# map fusion: two passes over the data equal one composed pass
two_passes = list(map(f, map(g, data)))
one_pass = list(map(compose(f, g), data))
print("map fusion :", two_passes == one_pass, one_pass)
