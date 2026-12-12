class PositiveValues:
    """A collection that accepts only positive numbers."""
    def __init__(self, values=()):
        self._values = []
        for value in values:
            self.add(value)

    def add(self, value):
        numeric = isinstance(value, (int, float))
        if isinstance(value, bool) or not numeric:
            raise TypeError(f"a number is required, not {value!r}")
        if value <= 0:
            raise ValueError(f"{value} is not positive")
        self._values.append(value)

    def total(self):
        return sum(self._values)

    def __len__(self):
        return len(self._values)

    def __iter__(self):
        return iter(self._values)

    def __repr__(self):
        return f"PositiveValues({self._values})"

m = PositiveValues([2.5, 4, 7.2])
m.add(3)
print(m, len(m), m.total(), max(m))
for bad in (-1, True, "5"):
    try:
        m.add(bad)
    except (TypeError, ValueError) as e:
        print(type(e).__name__ + ":", e)
