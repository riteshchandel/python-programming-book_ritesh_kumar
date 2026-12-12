class Node:
    def __init__(self, value, left=None, right=None):
        self.value, self.left, self.right = value, left, right

def count(n):
    return 0 if n is None else 1 + count(n.left) + count(n.right)

def height(n):                         # empty tree: -1, one node: 0
    if n is None:
        return -1
    return 1 + max(height(n.left), height(n.right))

def total(n):
    return 0 if n is None else n.value + total(n.left) + total(n.right)

def contains(n, target):            # any binary tree, not only a BST
    return n is not None and (n.value == target or
                              contains(n.left, target) or
                              contains(n.right, target))

def mirror(n):
    if n is None:
        return None
    return Node(n.value, mirror(n.right), mirror(n.left))

# monthly sales (thousand rupees) of a regional office hierarchy
t = Node(120, Node(80, Node(30), Node(25)), Node(95, None, Node(40)))
print("offices:", count(t), "| height:", height(t),
      "| total:", total(t))
print("contains 25?", contains(t, 25),
      "| contains 99?", contains(t, 99))
m = mirror(t)
print("mirrored root children:", m.left.value, m.right.value)
