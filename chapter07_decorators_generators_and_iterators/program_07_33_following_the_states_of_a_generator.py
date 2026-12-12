from inspect import getgeneratorstate

def worker():
    yield "step 1"
    yield "step 2"

gen = worker()
print(getgeneratorstate(gen))         # created, not started
next(gen)
print(getgeneratorstate(gen))         # paused at a yield
next(gen)
print(getgeneratorstate(gen))
print(next(gen, "end"))
print(getgeneratorstate(gen))         # finished

g2 = worker()
next(g2)
g2.close()
print(getgeneratorstate(g2))
