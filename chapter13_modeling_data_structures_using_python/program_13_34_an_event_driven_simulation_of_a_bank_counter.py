import heapq, random
from collections import deque

def bank(customers, mean_gap, mean_service, seed):
    rng = random.Random(seed)
    events, t = [], 0.0
    for i in range(customers):                     # schedule arrivals
        t += rng.expovariate(1 / mean_gap)
        heapq.heappush(events, (t, "arrive", i))
    busy_until, queue, waits, processed = 0.0, deque(), [], 0
    while events:
        now, kind, i = heapq.heappop(events)       # jump to next event
        processed += 1
        if kind == "arrive":
            queue.append((now, i))
        if queue and busy_until <= now:
            arrived, j = queue.popleft()
            waits.append(now - arrived)
            busy_until = now + rng.expovariate(1 / mean_service)
            heapq.heappush(events, (busy_until, "depart", j))
    return sum(waits) / len(waits), processed

w, n = bank(customers=1000, mean_gap=5.0, mean_service=4.0, seed=3)
print(f"mean wait {w:.1f} min over 1000 customers, {n} events handled")
