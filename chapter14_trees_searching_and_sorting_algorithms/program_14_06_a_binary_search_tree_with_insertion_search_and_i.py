class Node:
    __slots__ = ("key", "left", "right")
    def __init__(self, key):
        self.key, self.left, self.right = key, None, None

class BST:
    def __init__(self, keys=()):
        self.root = None
        for k in keys:
            self.insert(k)

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            return
        node = self.root
        while True:
            if key == node.key:
                return                          # no duplicates
            side = "left" if key < node.key else "right"
            nxt = getattr(node, side)
            if nxt is None:
                setattr(node, side, Node(key))
                return
            node = nxt

    def search(self, key):
        node, path = self.root, []
        while node:
            path.append(node.key)
            if key == node.key:
                return True, path
            node = node.left if key < node.key else node.right
        return False, path

    def inorder(self, node="start"):
        node = self.root if node == "start" else node
        if node is None:
            return []
        return self.inorder(node.left) + [node.key] + \
            self.inorder(node.right)

t = BST([45, 25, 65, 15, 35, 55, 75])
print("inorder:", t.inorder())
for k in (55, 40):
    found, path = t.search(k)
    print(f"search {k}: found={found}, compared with {path}")
