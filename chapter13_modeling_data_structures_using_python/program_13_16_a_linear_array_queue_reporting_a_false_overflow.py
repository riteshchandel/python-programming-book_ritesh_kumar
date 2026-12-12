class LinearArrayQueue:
    """Fixed array; front and rear only ever move to the right."""
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.front = 0                     # index of the first item
        self.rear = 0                      # index for the next item

    def enqueue(self, x):
        if self.rear == len(self.data):
            raise OverflowError("rear reached the end of the array")
        self.data[self.rear] = x
        self.rear += 1

    def dequeue(self):
        if self.front == self.rear:
            raise IndexError("queue is empty")
        x, self.data[self.front] = self.data[self.front], None
        self.front += 1
        return x

q = LinearArrayQueue(4)
for x in "ABCD":
    q.enqueue(x)
q.dequeue(); q.dequeue(); q.dequeue()
print("array:", q.data, "| items in queue:", q.rear - q.front)
try:
    q.enqueue("E")
except OverflowError as e:
    print("OverflowError:", e, "- yet 3 slots are free")
