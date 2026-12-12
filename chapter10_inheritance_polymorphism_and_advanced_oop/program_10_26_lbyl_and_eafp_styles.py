def total_len_lbyl(items):
    """Look before you leap: check first."""
    total = 0
    for x in items:
        if hasattr(x, "__len__"):
            total += len(x)
    return total

def total_len_eafp(items):
    """Easier to ask forgiveness than permission: try, then handle."""
    total = 0
    for x in items:
        try:
            total += len(x)
        except TypeError:
            pass                       # skip things without a length
    return total

data = ["abc", [1, 2], 42, {"k": 1}, None, range(5)]
print(total_len_lbyl(data), total_len_eafp(data))
