import heapq
from itertools import count

class Complaint:                       # objects cannot be compared
    def __init__(self, text):
        self.text = text

queue, seq = [], count()
for level, text in [(2, "Wi-Fi slow in Block C"),
                    (1, "lift stuck with students"),
                    (3, "projector bulb dim"),
                    (1, "water leakage in lab"),
                    (2, "AC not working in 204")]:
    heapq.heappush(queue, (level, next(seq), Complaint(text)))

while queue:
    level, n, c = heapq.heappop(queue)
    print(f"priority {level}  (arrival {n})  {c.text}")

try:
    heapq.heappush(queue, (1, Complaint("a")))
    heapq.heappush(queue, (1, Complaint("b")))  # tie: objects compared
except TypeError as e:
    print("TypeError:", e)
