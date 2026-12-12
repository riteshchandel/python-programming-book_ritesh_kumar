def simple_generator():
    print("  [body] first stage")
    yield 10
    print("  [body] second stage")
    yield 20
    print("  [body] final stage")
    yield 30
    print("  [body] reached the end")

gen = simple_generator()
print("Generator created; nothing has run yet")
print("next ->", next(gen))
print("next ->", next(gen))
print("next ->", next(gen))
try:
    next(gen)
except StopIteration:
    print("StopIteration: the generator is exhausted")
