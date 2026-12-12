import operator

OPS = {"+": operator.add, "-": operator.sub,
       "*": operator.mul, "/": operator.truediv}

class Node:
    def __init__(self, value, left=None, right=None):
        self.value, self.left, self.right = value, left, right

def evaluate(n):                         # postorder: children first
    if n.left is None:
        return float(n.value)
    return OPS[n.value](evaluate(n.left), evaluate(n.right))

def to_infix(n):                         # inorder with brackets
    if n.left is None:
        return n.value
    return f"({to_infix(n.left)} {n.value} {to_infix(n.right)})"

# total bill = (price * qty) + (delivery - discount)
bill = Node("+", Node("*", Node("499"), Node("3")),
                 Node("-", Node("40"), Node("25")))
print(to_infix(bill), "=", evaluate(bill))
