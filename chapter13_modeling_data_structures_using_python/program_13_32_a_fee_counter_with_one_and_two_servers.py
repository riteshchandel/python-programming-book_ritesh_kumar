import random
from collections import deque

def simulate(minutes, arrival_prob, service_minutes, counters, seed):
    rng = random.Random(seed)
    queue = deque()
    free_at = [0] * counters            # minute each counter is free
    waits, max_len = [], 0
    for t in range(minutes):
        if rng.random() < arrival_prob:   # at most one arrival/minute
            queue.append(t)
        for c in range(counters):
            if free_at[c] <= t and queue:
                arrived = queue.popleft()
                waits.append(t - arrived)
                free_at[c] = t + rng.randint(*service_minutes)
        max_len = max(max_len, len(queue))
    return len(waits), sum(waits) / len(waits), max_len, len(queue)

print(f"{'counters':>8}{'served':>8}{'mean wait':>11}{'max queue':>11}"
      f"{'left':>6}")
for counters in (1, 2):
    served, mean_wait, max_len, left = simulate(
        minutes=480, arrival_prob=0.3, service_minutes=(2, 5),
        counters=counters, seed=2026)
    print(f"{counters:>8}{served:>8}{mean_wait:>11.1f}{max_len:>11}"
          f"{left:>6}")
