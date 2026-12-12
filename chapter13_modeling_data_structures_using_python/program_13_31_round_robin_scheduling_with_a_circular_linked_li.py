class Node:
    def __init__(self, name, burst):
        self.name, self.left, self.next = name, burst, None

def round_robin(jobs, quantum):
    nodes = [Node(n, b) for n, b in jobs]
    for a, b in zip(nodes, nodes[1:] + nodes[:1]):
        a.next = b                        # last links back to first
    prev, cur = nodes[-1], nodes[0]
    clock, finished = 0, []
    while cur is not None:
        run = min(quantum, cur.left)
        clock += run
        cur.left -= run
        if cur.left == 0:                     # unlink the finished job
            finished.append((cur.name, clock))
            if cur.next is cur:               # it was the last one
                cur = None
                continue
            prev.next = cur.next
            cur = cur.next
        else:
            prev, cur = cur, cur.next
    return finished

jobs = [("P1", 5), ("P2", 3), ("P3", 8), ("P4", 2)]
for name, t in round_robin(jobs, quantum=2):
    print(f"{name} finished at t = {t}")
