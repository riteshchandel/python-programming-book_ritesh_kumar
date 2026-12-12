def make_token_dispenser(prefix, start=1):
    number = start - 1
    def next_token():
        nonlocal number               # update the enclosing name
        number += 1
        return f"{prefix}-{number:03d}"
    return next_token

opd = make_token_dispenser("OPD")      # outpatient counter
lab = make_token_dispenser("LAB", start=50)
print(opd(), opd(), opd())
print(lab(), lab())
print(opd())                    # each closure has its own state
print(opd.__code__.co_freevars, opd.__closure__[1].cell_contents)
