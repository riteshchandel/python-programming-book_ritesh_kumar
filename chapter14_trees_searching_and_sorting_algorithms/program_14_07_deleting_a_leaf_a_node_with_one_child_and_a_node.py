class Node:
    def __init__(self, key, left=None, right=None):
        self.key, self.left, self.right = key, left, right

def insert(node, key):
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    return node

def delete(node, key):
    if node is None:
        raise KeyError(key)
    if key < node.key:
        node.left = delete(node.left, key)
    elif key > node.key:
        node.right = delete(node.right, key)
    else:
        if node.left is None:              # leaf, or right child only
            return node.right
        if node.right is None:                 # left child only
            return node.left
        succ = node.right                      # two children:
        while succ.left:                   # smallest key on the right
            succ = succ.left
        node.key = succ.key
        node.right = delete(node.right, succ.key)
    return node

def shape(n):
    if n is None:
        return "."
    if n.left is None and n.right is None:
        return str(n.key)
    return f"{n.key}({shape(n.left)} {shape(n.right)})"

root = None
for k in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, k)
print("start      :", shape(root))
for k in (20, 30, 50):                        # leaf, one child, two
    root = delete(root, k)
    print(f"delete {k:3} :", shape(root))
try:
    delete(root, 99)
except KeyError as e:
    print("KeyError:", e)
