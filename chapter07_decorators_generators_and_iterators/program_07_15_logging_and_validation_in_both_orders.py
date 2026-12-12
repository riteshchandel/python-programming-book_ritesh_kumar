from functools import wraps

def log_call(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print(f"  log: calling {function.__name__}{args}")
        return function(*args, **kwargs)
    return wrapper

def require_positive(function):
    @wraps(function)
    def wrapper(value, *args, **kwargs):
        if value <= 0:
            raise ValueError(f"{value} is not positive")
        return function(value, *args, **kwargs)
    return wrapper

@log_call
@require_positive
def reciprocal_a(value):          # logging outside validation
    return 1 / value

@require_positive
@log_call
def reciprocal_b(value):          # validation outside logging
    return 1 / value

for f in (reciprocal_a, reciprocal_b):
    print(f.__name__, "with 4 :", f(4))
    try:
        print(f.__name__, "with -2:")
        f(-2)
    except ValueError as e:
        print("  ValueError:", e)
