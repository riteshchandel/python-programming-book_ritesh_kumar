class Node:
    def __init__(self, value, left=None, right=None):
        self.value, self.left, self.right = value, left, right

def inorder_iter(root):
    stack, node, out = [], root, []
    while stack or node:
        while node:                       # go as far left as possible
            stack.append(node)
            node = node.left
        node = stack.pop()                # visit
        out.append(node.value)
        node = node.right                 # then the right subtree
    return out

def postorder_iter(root):
    if root is None:
        return []
    stack, out = [root], []
    while stack:                          # root, right, left ...
        node = stack.pop()
        out.append(node.value)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return out[::-1]                  # ... reversed: left, right, root

t = Node(8, Node(3, Node(1), Node(6, Node(4), Node(7))),
         Node(10, None, Node(14, Node(13))))
print("inorder  :", inorder_iter(t))
print("postorder:", postorder_iter(t))
