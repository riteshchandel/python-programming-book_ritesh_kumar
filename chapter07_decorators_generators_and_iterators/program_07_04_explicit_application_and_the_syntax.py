def announce(function):
    def wrapper(*args, **kwargs):
        print("Starting", function.__name__)
        return function(*args, **kwargs)
    return wrapper

def status_a():
    return "System ready"
status_a = announce(status_a)          # explicit form

@announce                              # decorator syntax
def status_b():
    return "System ready"

print(status_a())
print(status_b())
print(status_b.__name__)               # the name now refers to wrapper
