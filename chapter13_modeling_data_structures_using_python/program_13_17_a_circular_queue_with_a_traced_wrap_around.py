class CircularQueue:
    """Fixed capacity ring. State: front index and size."""
    def __init__(self, capacity):
        self._data = [None] * capacity
        self._front = 0
        self._size = 0

    def is_empty(self):
        return self._size == 0

    def is_full(self):
        return self._size == len(self._data)

    def enqueue(self, x):
        if self.is_full():
            raise OverflowError("circular queue is full")
        rear = (self._front + self._size) % len(self._data)
        self._data[rear] = x
        self._size += 1
        return rear

    def dequeue(self):
        if self.is_empty():
            raise IndexError("circular queue is empty")
        x = self._data[self._front]
        self._data[self._front] = None
        self._front = (self._front + 1) % len(self._data)
        self._size -= 1
        return x

q = CircularQueue(4)
print(f"{'operation':12}{'slot':>5}  {'array':28}{'front':>6}"
      f"{'size':>5}")
def show(op, slot=""):
    print(f"{op:12}{slot!s:>5}  {str(q._data):28}{q._front:>6}"
          f"{q._size:>5}")
for x in "ABCD":
    show(f"enqueue {x}", q.enqueue(x))
for _ in range(3):
    show(f"dequeue {q.dequeue()}")
for x in "EF":
    show(f"enqueue {x}", q.enqueue(x))      # wraps round to 0 and 1
try:
    q.enqueue("G"); q.enqueue("H")
except OverflowError as e:
    print("OverflowError:", e)
