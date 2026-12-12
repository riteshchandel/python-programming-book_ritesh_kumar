class Node:
    __slots__ = ("value", "next")
    def __init__(self, value, next=None):
        self.value, self.next = value, next

class LinkedStack:
    def __init__(self):
        self._top = None
        self._size = 0

    def push(self, value):                   # O(1): new node on top
        self._top = Node(value, self._top)
        self._size += 1

    def pop(self):                           # O(1): unlink the top
        if self._top is None:
            raise IndexError("pop from empty stack")
        node = self._top
        self._top = node.next
        self._size -= 1
        return node.value

    def peek(self):
        if self._top is None:
            raise IndexError("peek at empty stack")
        return self._top.value

    def __len__(self):
        return self._size

    def __iter__(self):                      # top to bottom
        node = self._top
        while node:
            yield node.value
            node = node.next

s = LinkedStack()
for page in ["home", "results", "CSE", "sem-2"]:
    s.push(page)
print(list(s), len(s))
print(s.pop(), s.pop(), "| top now", s.peek(), "| size", len(s))
s.pop(); s.pop()
print("empty:", len(s) == 0, s._top is None)
