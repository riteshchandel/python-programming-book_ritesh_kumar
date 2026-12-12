class NumberRange:
    def __init__(self, start, stop):
        self.start, self.stop = start, stop

    def __iter__(self):                   # a fresh generator each time
        current = self.start
        while current < self.stop:
            yield current
            current += 1

    def __contains__(self, value):        # O(1) instead of a scan
        return self.start <= value < self.stop

r = NumberRange(3, 7)
print(list(r), list(r), sum(r))
print(5 in r, 10 in r, 10**9 in NumberRange(0, 10**12))
