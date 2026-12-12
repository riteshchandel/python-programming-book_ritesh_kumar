class Countdown:
    """An iterator that counts down from start to 1."""
    def __init__(self, start):
        if start < 0:
            raise ValueError("start must not be negative")
        self.current = start

    def __iter__(self):
        return self                # an iterator is its own iterable

    def __next__(self):
        if self.current < 1:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value

c = Countdown(3)
print(list(c))
print(list(c))                           # one pass only
