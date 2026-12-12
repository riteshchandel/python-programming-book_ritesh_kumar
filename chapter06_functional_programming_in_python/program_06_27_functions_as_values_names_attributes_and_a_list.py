def greet(name):
    """Return a welcome message."""
    return f"Welcome, {name}!"

message_function = greet               # another name, same object
print(message_function("Asha"), greet is message_function)
print(greet.__name__, "|", greet.__doc__)

greet.version = "1.0"                  # functions can carry data
print(greet.version)

# Functions in a list: run every validation rule on a password
rules = [lambda p: len(p) >= 8,
         lambda p: any(c.isdigit() for c in p),
         lambda p: any(c.isupper() for c in p)]
for pw in ("python", "Python3x", "python123"):
    results = [rule(pw) for rule in rules]
    print(f"{pw:10} {results} ok={all(results)}")
