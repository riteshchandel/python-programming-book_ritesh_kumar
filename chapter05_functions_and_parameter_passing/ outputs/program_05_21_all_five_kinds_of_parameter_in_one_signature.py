import textwrap
from inspect import signature

def process(data, /, mode="safe", *items, limit=100, **options):
    return data, mode, items, limit, options

for p in signature(process).parameters.values():
    print(f"{p.name:8} {p.kind.name}")

print(process(1, "fast", 7, 8, limit=5, debug=True))

def connect(host, /, *, port=5432, timeout=30):
    return f"{host}:{port} (timeout {timeout}s)"

print(connect("localhost", port=3306, timeout=10))
for call in ('connect("localhost", 3306)',
             'connect(host="localhost")'):
    try:
        eval(call)
    except TypeError as e:
        print(textwrap.fill(f"TypeError: {e}", 66,
                            subsequent_indent="  "))
