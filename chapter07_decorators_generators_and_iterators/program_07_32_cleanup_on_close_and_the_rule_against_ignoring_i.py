def resource_generator():
    print("  resource acquired")
    try:
        yield "resource is available"
        yield "continuing operation"
    finally:
        print("  resource released")

gen = resource_generator()
print(next(gen))
gen.close()                          # finally runs immediately
print(next(gen, "closed: no more values"))

def stubborn():
    try:
        yield 1
    except GeneratorExit:
        yield "I refuse to stop"     # not allowed
g = stubborn()
next(g)
try:
    g.close()
except RuntimeError as e:
    print("RuntimeError:", e)
