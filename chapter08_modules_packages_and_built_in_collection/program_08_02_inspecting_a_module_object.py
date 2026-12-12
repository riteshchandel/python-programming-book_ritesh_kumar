import math

print(type(math).__name__)          # a module is an object
print(math.__name__)
print(math.__doc__.splitlines()[0])
print([name for name in dir(math) if name.startswith("f")])
print(math.floor(7.8), math.factorial(5))
print(__name__)                     # the running script itself
