class Resource:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print(f"  __enter__: acquire {self.name}")
        return self

    def __exit__(self, exc_type, exc, tb):
        kind = exc_type.__name__ if exc_type else None
        print(f"  __exit__: release {self.name} (exception: {kind})")
        return False                          # do not suppress

print("normal block:")
with Resource("printer") as r:
    print("  using", r.name)

print("failing block:")
try:
    with Resource("scanner") as r:
        print("  using", r.name)
        raise RuntimeError("paper jam")
        print("  never printed")
except RuntimeError as e:
    print("  caller sees:", e)
