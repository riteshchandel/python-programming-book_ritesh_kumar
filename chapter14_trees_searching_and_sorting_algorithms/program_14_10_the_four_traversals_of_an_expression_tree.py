from collections import deque

class Node:
    def __init__(self, value, left=None, right=None):
        self.value, self.left, self.right = value, left, right

def preorder(n):
    return [n.value] + preorder(n.left) + preorder(n.right) \
        if n else []

def inorder(n):
    return inorder(n.left) + [n.value] + inorder(n.right) if n else []

def postorder(n):
    return postorder(n.left) + postorder(n.right) + [n.value] \
        if n else []

def levels(root):
    out, queue = [], deque([root])
    while queue:
        level = [queue.popleft() for _ in range(len(queue))]
        out.append([n.value for n in level])
        queue.extend(c for n in level for c in (n.left, n.right) if c)
    return out

# expression tree for (a + b) * (c - d / e)
tree = Node("*", Node("+", Node("a"), Node("b")),
                 Node("-", Node("c"), Node("/", Node("d"), Node("e"))))
print("preorder  (prefix) :", " ".join(preorder(tree)))
print("inorder   (infix)  :", " ".join(inorder(tree)))
print("postorder (postfix):", " ".join(postorder(tree)))
print("level order        :", levels(tree))
