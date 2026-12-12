from functools import wraps

def add_label(label):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            print(f"[{label}] starting")
            result = function(*args, **kwargs)
            print(f"[{label}] finished")
            return result
        return wrapper
    return decorator

def uppercase_result(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs).upper()
    return wrapper

@add_label("REPORT")
@uppercase_result
def create_report(name):
    return f"Report for {name}"

print(create_report("Anita"))

def create_note(name):
    return f"Note for {name}"
create_note = add_label("NOTE")(uppercase_result(create_note))
print(create_note("Rahul"))
