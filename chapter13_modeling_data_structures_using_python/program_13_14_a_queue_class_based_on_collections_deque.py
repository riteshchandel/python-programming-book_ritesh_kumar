from collections import deque

class QueueEmptyError(Exception):
    pass

class Queue:
    """FIFO queue: enqueue at the rear, dequeue from the front."""
    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)            # O(1)

    def dequeue(self):
        if not self._items:
            raise QueueEmptyError("dequeue from an empty queue")
        return self._items.popleft()         # O(1)

    def front(self):
        if not self._items:
            raise QueueEmptyError("front of an empty queue")
        return self._items[0]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)

q = Queue()
for token in ["T101", "T102", "T103"]:     # tokens at a fee counter
    q.enqueue(token)
print("served:", q.dequeue(), "| next:", q.front(),
      "| waiting:", len(q))
q.enqueue("T104")
print("order of service:", [q.dequeue() for _ in range(len(q))])
try:
    q.dequeue()
except QueueEmptyError as e:
    print("QueueEmptyError:", e)
