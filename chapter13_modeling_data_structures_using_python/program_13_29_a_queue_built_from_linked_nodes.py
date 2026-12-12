class Node:
    __slots__ = ("value", "next")
    def __init__(self, value):
        self.value, self.next = value, None

class LinkedQueue:
    def __init__(self):
        self._front = self._rear = None
        self._size = 0

    def enqueue(self, value):                   # add at the rear
        node = Node(value)
        if self._rear is None:
            self._front = self._rear = node
        else:
            self._rear.next = node
            self._rear = node
        self._size += 1

    def dequeue(self):                          # remove at the front
        if self._front is None:
            raise IndexError("dequeue from empty queue")
        node = self._front
        self._front = node.next
        if self._front is None:                 # queue became empty
            self._rear = None
        self._size -= 1
        return node.value

    def __len__(self):
        return self._size

q = LinkedQueue()
for order in ["OD1", "OD2"]:
    q.enqueue(order)
print(q.dequeue(), q.dequeue(), len(q), q._front, q._rear)
q.enqueue("OD3")                                # works after emptying
print(q.dequeue(), len(q))
