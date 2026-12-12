class TreeNode:
    def __init__(self, value):
        self.value = value
        self.children = []

    def add(self, *values):
        for v in values:
            self.children.append(TreeNode(v))
        return self

    def child(self, value):
        return next(c for c in self.children if c.value == value)

def display(node, depth=0):
    print("  " * depth + "- " + node.value)
    for c in node.children:
        display(c, depth + 1)

def height(node):                               # edges on longest path
    return 1 + max((height(c) for c in node.children), default=-1)

def degree(node):
    return max([len(node.children)] +
               [degree(c) for c in node.children])

uni = TreeNode("University").add("Engineering", "Management")
uni.child("Engineering").add("CSE", "ECE", "ME")
uni.child("Engineering").child("CSE").add("AI", "Cyber Security")
uni.child("Management").add("BBA")
display(uni)
print("height:", height(uni), "| degree of the tree:", degree(uni))
