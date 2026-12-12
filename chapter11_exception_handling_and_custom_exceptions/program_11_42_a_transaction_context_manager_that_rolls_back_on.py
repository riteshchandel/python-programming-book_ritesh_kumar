from contextlib import contextmanager, suppress

ledger = {"Asha": 5000, "Ravi": 1000}

@contextmanager
def transaction(data):
    snapshot = dict(data)                    # remember the old state
    try:
        yield data
    except Exception:
        data.clear()
        data.update(snapshot)                # roll back on any error
        print("  rolled back")
        raise

def transfer(data, src, dst, amount):
    with transaction(data):
        data[src] -= amount
        if data[src] < 0:
            raise ValueError(f"{src} would be overdrawn")
        data[dst] += amount

transfer(ledger, "Asha", "Ravi", 1500)
print(ledger)
try:
    transfer(ledger, "Ravi", "Asha", 9000)
except ValueError as e:
    print("ValueError:", e)
print(ledger)                                # unchanged by the failure

with suppress(FileNotFoundError):            # ignore one known case
    open("optional_settings.ini")
print("continued without optional settings")
