class ListStack:
    """Stack ADT stored in a Python list (top = end of the list)."""
    def __init__(self):
        self._items = []
    def push(self, x):
        self._items.append(x)
    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()
    def is_empty(self):
        return not self._items

class DictStack:
    """The same ADT stored in a dictionary keyed by position."""
    def __init__(self):
        self._items, self._n = {}, 0
    def push(self, x):
        self._items[self._n] = x
        self._n += 1
    def pop(self):
        if self._n == 0:
            raise IndexError("pop from empty stack")
        self._n -= 1
        return self._items.pop(self._n)
    def is_empty(self):
        return self._n == 0

def reverse_word(word, stack):     # client code: uses only the ADT
    for ch in word:
        stack.push(ch)
    out = []
    while not stack.is_empty():
        out.append(stack.pop())
    return "".join(out)

for impl in (ListStack, DictStack):
    print(f"{impl.__name__:10}", reverse_word("PYTHON", impl()))
