class StackError(Exception): pass
class StackEmptyError(StackError): pass
class StackFullError(StackError): pass

class Stack:
    """LIFO stack. Invariant: 0 <= len(self) <= capacity."""
    def __init__(self, capacity=None):
        self._items = []
        self._capacity = capacity

    def push(self, item):
        if self._capacity is not None and len(self._items) == \
                self._capacity:
            raise StackFullError(f"capacity {self._capacity} reached")
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise StackEmptyError("pop from an empty stack")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise StackEmptyError("peek at an empty stack")
        return self._items[-1]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Stack(bottom->top {self._items})"

s = Stack(capacity=3)
for x in (4, 8, 12):
    s.push(x)
print(s, "peek:", s.peek())
for action in (lambda: s.push(16), s.pop, s.pop, s.pop, s.pop):
    try:
        r = action()
        print("ok", r, "| size", len(s))
    except StackError as e:
        print(type(e).__name__ + ":", e)
