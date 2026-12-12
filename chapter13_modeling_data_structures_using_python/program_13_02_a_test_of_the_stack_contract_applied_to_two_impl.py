from collections import deque

class DequeStack:
    def __init__(self):
        self._d = deque()
    def push(self, x):
        self._d.append(x)
    def pop(self):
        if not self._d:
            raise IndexError("pop from empty stack")
        return self._d.pop()
    def is_empty(self):
        return not self._d

class BrokenStack(DequeStack):
    def pop(self):                       # violates LIFO: oldest first
        if not self._d:
            raise IndexError("pop from empty stack")
        return self._d.popleft()

def check_stack_contract(make):
    """Checks the behaviour every Stack must have."""
    s = make()
    assert s.is_empty(), "new stack must be empty"
    for x in (1, 2, 3):
        s.push(x)
    assert not s.is_empty(), "stack with items is not empty"
    popped = [s.pop(), s.pop(), s.pop()]
    assert popped == [3, 2, 1], "LIFO order broken"
    try:
        s.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("empty pop must raise IndexError")
    return "satisfies the contract"

for cls in (DequeStack, BrokenStack):
    try:
        print(cls.__name__, check_stack_contract(cls))
    except AssertionError as e:
        print(cls.__name__, "FAILS:", e)
