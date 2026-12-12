from collections import deque

tasks = deque(["task-2", "task-3"])
tasks.append("task-4")
tasks.appendleft("task-1")
print(tasks)
print(tasks.popleft(), tasks.pop(), tasks)

items = deque([3, 4])
items.extend([5, 6])
items.extendleft([1, 2])             # inserted one by one: reversed
print(items)

players = deque(["A", "B", "C", "D"])
players.rotate(1); print(players)
players.rotate(-2); print(players)
try:
    players[1:3]
except TypeError as e:
    print("TypeError:", e)
