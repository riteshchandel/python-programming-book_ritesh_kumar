import random, math

class Node:
    __slots__ = ("key", "left", "right")
    def __init__(self, key):
        self.key, self.left, self.right = key, None, None

def build(keys):
    root = None
    for k in keys:
        if root is None:
            root = Node(k); continue
        node = root
        while True:
            side = "left" if k < node.key else "right"
            nxt = getattr(node, side)
            if nxt is None:
                setattr(node, side, Node(k)); break
            node = nxt
    return root

def height(root):
    level, h = [root], -1
    while level:                        # level by level, no recursion
        h += 1
        level = [c for n in level for c in (n.left, n.right) if c]
    return h

rng = random.Random(14)
print(f"{'n':>6}{'sorted':>8}{'random':>8}{'log2 n':>8}")
for n in [100, 500, 1000, 2000, 4000]:
    keys = list(range(n))
    shuffled = keys[:]
    rng.shuffle(shuffled)
    print(f"{n:>6}{height(build(keys)):>8}{height(build(shuffled)):>8}"
          f"{math.log2(n):>8.1f}")
