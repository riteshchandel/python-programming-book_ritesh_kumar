def record_bad(value, store=[]):
    store.append(value)
    return store

def record_good(value, store=None):
    if store is None:
        store = []
    store.append(value)
    return store

print(record_bad("Asha"))
print(record_bad("Kabir"))      # surprise: Asha is still there
print(record_good("Asha"))
print(record_good("Kabir"))
