def g(x):
    return x + 4

def f(x):
    return 3 * x

for x in (0, 2, 5):
    print(f"x={x}:  f(g(x)) = {f(g(x)):>2}   g(f(x)) = {g(f(x)):>2}")
