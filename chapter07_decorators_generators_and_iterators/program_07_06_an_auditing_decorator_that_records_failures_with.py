from functools import wraps
from datetime import datetime

AUDIT = []                                  # an in-memory audit trail

def audited(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        stamp = datetime(2026, 11, 13, 10, 30).isoformat(" ")
        try:
            result = function(*args, **kwargs)
            AUDIT.append((stamp, function.__name__, args, "ok"))
            return result
        except Exception as error:
            AUDIT.append((stamp, function.__name__, args,
                          f"failed: {error}"))
            raise                            # do not hide the error
    return wrapper

@audited
def transfer(from_acc, to_acc, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    return f"Rs. {amount} moved from {from_acc} to {to_acc}"

print(transfer("SB-1021", "SB-3307", 2500))
try:
    transfer("SB-1021", "SB-3307", -50)
except ValueError as e:
    print("ValueError:", e)
for stamp, name, args, status in AUDIT:
    print(f"{stamp[11:]}  {name}  {args[2]:>5}  -> {status}")
