class ReadOnlySequence:
    def __init__(self, values):
        self._values = tuple(values)

    def __len__(self):
        return len(self._values)

    def __getitem__(self, index):          # indexing and slicing
        return self._values[index]

    def __repr__(self):
        return f"ReadOnlySequence({self._values!r})"

days = ReadOnlySequence(["Mon", "Tue", "Wed", "Thu", "Fri"])
print(days[0], days[-1], days[1:3], len(days))
print(list(days), "Wed" in days)       # iteration and 'in' work too
try:
    days[0] = "Sun"
except TypeError as e:
    print("TypeError:", e)
