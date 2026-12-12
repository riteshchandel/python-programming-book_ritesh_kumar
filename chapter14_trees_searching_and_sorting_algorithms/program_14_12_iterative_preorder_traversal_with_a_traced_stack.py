class Node:
    def __init__(self, value, left=None, right=None):
        self.value, self.left, self.right = value, left, right

def preorder_trace(root):
    stack, order = [root], []
    print(f"{'visit':>6}  stack after pushing children")
    while stack:
        node = stack.pop()
        order.append(node.value)
        if node.right:                       # right first, so that
            stack.append(node.right)         # left is popped first
        if node.left:
            stack.append(node.left)
        print(f"{node.value:>6}  {[n.value for n in stack]}")
    return order

t = Node("A", Node("B", Node("D"), Node("E")),
         Node("C", None, Node("F")))
print(preorder_trace(t))
