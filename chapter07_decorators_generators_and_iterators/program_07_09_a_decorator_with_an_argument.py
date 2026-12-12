from functools import wraps

def repeat(times):                         # layer 1: configuration
    def decorator(function):               # layer 2: decoration
        @wraps(function)
        def wrapper(*args, **kwargs):      # layer 3: every call
            result = None
            for _ in range(times):
                result = function(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def ring(sound):
    print(sound)
    return sound.upper()

print(ring("beep"))

def chime(note):
    print(note)
chime = repeat(2)(chime)                   # the explicit two-step form
chime("ding")
