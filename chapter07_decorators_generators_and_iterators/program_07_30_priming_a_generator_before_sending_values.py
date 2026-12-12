def simple_receiver():
    received = yield "Waiting for input"
    yield f"You sent: {received}"

gen = simple_receiver()
try:
    gen.send("Python")            # not started yet
except TypeError as e:
    print("TypeError:", e)

gen = simple_receiver()
print(gen.send(None))             # same as next(gen)
print(gen.send("Data processing"))

def resumed_with_next():
    value = yield "first"
    print("  value after next():", value)
    yield "second"
g = resumed_with_next()
next(g)
print(next(g))
