class Node:
    def __init__(self, value, left=None, right=None):
        self.value, self.left, self.right = value, left, right

def serialise(n):                       # preorder, "#" marks None
    if n is None:
        return ["#"]
    return [str(n.value)] + serialise(n.left) + serialise(n.right)

def deserialise(tokens):
    t = next(tokens)
    if t == "#":
        return None
    return Node(int(t), deserialise(tokens), deserialise(tokens))

def free_order(n):                       # postorder: children first
    return free_order(n.left) + free_order(n.right) + [n.value] \
        if n else []

t = Node(8, Node(3, Node(1), Node(6)), Node(10, None, Node(14)))
text = " ".join(serialise(t))
print("saved   :", text)
copy = deserialise(iter(text.split()))
print("restored:", " ".join(serialise(copy)) == text)
print("safe deletion order:", free_order(t))
