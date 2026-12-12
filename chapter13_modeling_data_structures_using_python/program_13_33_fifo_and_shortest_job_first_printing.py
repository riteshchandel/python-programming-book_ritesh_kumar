import heapq

jobs = [("J1", 0, 12), ("J2", 1, 2), ("J3", 2, 3), ("J4", 3, 1),
        ("J5", 4, 6)]                     # (name, arrival, pages)
SECONDS_PER_PAGE = 5

def run(policy):
    pending, waiting, clock, done = list(jobs), [], 0, []
    while pending or waiting:
        while pending and pending[0][1] <= clock:   # arrivals so far
            name, arr, pages = pending.pop(0)
            key = arr if policy == "FIFO" else pages
            heapq.heappush(waiting, (key, arr, name, pages))
        if not waiting:
            clock = pending[0][1]
            continue
        _, arr, name, pages = heapq.heappop(waiting)
        clock += pages * SECONDS_PER_PAGE
        done.append(clock - arr)            # turnaround time
    return sum(done) / len(done), max(done)

for policy in ("FIFO", "SJF"):
    mean_t, worst = run(policy)
    print(f"{policy:5} mean turnaround {mean_t:5.1f} s,"
          f" worst {worst} s")
