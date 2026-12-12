from functools import wraps

def first(function):
    print("applying first")
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("First : before")
        result = function(*args, **kwargs)
        print("First : after")
        return result
    return wrapper

def second(function):
    print("applying second")
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("  Second : before")
        result = function(*args, **kwargs)
        print("  Second : after")
        return result
    return wrapper

@first
@second
def perform_task():
    print("    Original function")

print("--- calling ---")
perform_task()
