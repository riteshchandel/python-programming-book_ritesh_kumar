class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next                 # reference to the next node

c = Node("Kashmere Gate")
b = Node("Rajiv Chowk", c)
a = Node("Hauz Khas", b)                 # a -> b -> c -> None

node = a
while node is not None:                  # traversal
    print(node.value, end=" -> ")
    node = node.next
print("None")
print(a.next.next.value, "| last node's next:", c.next)
