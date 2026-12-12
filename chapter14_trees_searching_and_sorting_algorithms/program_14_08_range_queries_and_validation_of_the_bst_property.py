class Node:
    def __init__(self, key, left=None, right=None):
        self.key, self.left, self.right = key, left, right

def in_range(node, lo, hi, out):
    """Keys in [lo, hi] in sorted order, skipping subtrees outside."""
    if node is None:
        return out
    if lo < node.key:
        in_range(node.left, lo, hi, out)
    if lo <= node.key <= hi:
        out.append(node.key)
    if node.key < hi:
        in_range(node.right, lo, hi, out)
    return out

def is_bst(node, lo=float("-inf"), hi=float("inf")):
    if node is None:
        return True
    if not lo < node.key < hi:
        return False
    return is_bst(node.left, lo, node.key) and \
        is_bst(node.right, node.key, hi)

# roll numbers stored in a BST
t = Node(45, Node(25, Node(15), Node(35)),
         Node(65, Node(55), Node(75)))
print("rolls 30 to 60:", in_range(t, 30, 60, []))
print("valid BST?", is_bst(t))
bad = Node(45, Node(25, Node(15), Node(50)), Node(65))   # 50 is wrong
print("valid BST?", is_bst(bad),
      "(each parent-child pair alone looks fine)")
