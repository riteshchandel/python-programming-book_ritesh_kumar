functions = []
for number in range(3):
    functions.append(lambda: number)
print([f() for f in functions])          # all see the final value

functions = []
for number in range(3):
    functions.append(lambda current=number: current)
print([f() for f in functions])          # fix 1: default argument

def make_constant(value):                # fix 2: a factory function
    return lambda: value
functions = [make_constant(n) for n in range(3)]
print([f() for f in functions])
