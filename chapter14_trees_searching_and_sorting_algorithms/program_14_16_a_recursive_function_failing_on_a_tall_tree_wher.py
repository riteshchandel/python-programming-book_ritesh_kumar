import sys

class Node:
    __slots__ = ("value", "left", "right")
    def __init__(self, value):
        self.value, self.left, self.right = value, None, None

def height_rec(n):
    return -1 if n is None else 1 + max(height_rec(n.left),
                                        height_rec(n.right))

def height_iter(root):
    best, stack = -1, [(root, 0)] if root else []
    while stack:                               # store depth with node
        node, d = stack.pop()
        best = max(best, d)
        stack.extend((c, d + 1) for c in (node.left, node.right) if c)
    return best

root = node = Node(0)
for i in range(1, 5000):            # a completely skewed tree: roll
    node.right = Node(i)            # numbers inserted in sorted order
    node = node.right               # into a BST
print("recursion limit:", sys.getrecursionlimit())
print("iterative height:", height_iter(root))
try:
    height_rec(root)
except RecursionError as e:
    print("RecursionError:", e)
