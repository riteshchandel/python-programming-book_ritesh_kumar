class NumberSequence:
    """Iterator over integers from start up to, but excluding, stop."""

    def __init__(self, start, stop):
        self.current = start
        self.stop = stop

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.stop:
            raise StopIteration
        value = self.current
        self.current += 1
        return value

sequence = NumberSequence(2, 7)
print(list(sequence))
print(list(sequence))      # single-pass: nothing left
