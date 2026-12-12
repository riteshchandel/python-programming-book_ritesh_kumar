from collections import deque

friends = {
    "Asha":  ["Ravi", "Meera"],
    "Ravi":  ["Asha", "Kabir"],
    "Meera": ["Asha", "Kabir", "Nisha"],
    "Kabir": ["Ravi", "Meera", "Dev"],
    "Nisha": ["Meera"],
    "Dev":   ["Kabir", "Sara"],
    "Sara":  ["Dev"],
    "Omar":  [],                       # not connected to anyone
}

def degrees_from(start):
    dist = {start: 0}                  # also serves as the visited set
    queue = deque([start])
    while queue:
        person = queue.popleft()
        for f in friends[person]:
            if f not in dist:          # mark when ENQUEUED, not later
                dist[f] = dist[person] + 1
                queue.append(f)
    return dist

d = degrees_from("Asha")
print(d)
print("not reachable:", sorted(set(friends) - set(d)))
