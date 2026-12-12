def process_command(command):
    """Interpret a small command tuple and return the result."""
    match command:
        case ("add", int() | float() as x, int() | float() as y):
            return x + y
        case ("multiply", int() | float() as x, int() | float() as y):
            return x * y
        case ("greet", str() as name):
            return f"Hello, {name}!"
        case ("quit",):
            return "Application closed"
        case _:
            return "Invalid command"

for cmd in [("add", 12, 8), ("greet", "Ananya"), ("multiply", 4, 5.5),
            ("add", "4", 5), ("quit",), ("delete", 3)]:
    print(f"{str(cmd):24} -> {process_command(cmd)}")
