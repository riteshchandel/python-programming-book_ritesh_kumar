def first_n_even(limit):
    count = 0
    for n in range(0, limit * 2, 2):
        yield n
        count += 1
    return f"{count} values produced"   # -> StopIteration.value

print(list(first_n_even(4)))               # the return value is not
                                           # one of the items
gen = first_n_even(2)
next(gen); next(gen)
try:
    next(gen)
except StopIteration as stop:
    print("StopIteration.value =", stop.value)

def broken():
    yield 1
    raise StopIteration                    # not allowed (PEP 479)
try:
    list(broken())
except RuntimeError as e:
    print("RuntimeError:", e)
