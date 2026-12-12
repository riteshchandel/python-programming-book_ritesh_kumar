class Node:
    __slots__ = ("value", "next")
    def __init__(self, value, next=None):
        self.value, self.next = value, next

class LinkedList:
    def __init__(self, items=()):
        self.head = self.tail = None
        self._size = 0
        for x in items:
            self.append(x)

    def append(self, value):                    # O(1) thanks to tail
        node = Node(value)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def prepend(self, value):                   # O(1)
        self.head = Node(value, self.head)
        if self.tail is None:
            self.tail = self.head
        self._size += 1

    def find(self, value):                      # O(n)
        node = self.head
        while node and node.value != value:
            node = node.next
        return node

    def insert_after(self, target, value):
        node = self.find(target)
        if node is None:
            raise ValueError(f"{target!r} not in list")
        node.next = Node(value, node.next)
        if node is self.tail:
            self.tail = node.next
        self._size += 1

    def remove(self, value):                 # O(n): find predecessor
        prev, node = None, self.head
        while node and node.value != value:
            prev, node = node, node.next
        if node is None:
            raise ValueError(f"{value!r} not in list")
        if prev is None:
            self.head = node.next               # removing the head
        else:
            prev.next = node.next
        if node is self.tail:
            self.tail = prev                    # removing the tail
        self._size -= 1

    def __iter__(self):
        node = self.head
        while node:
            yield node.value
            node = node.next

    def __len__(self):
        return self._size

    def __repr__(self):
        return " -> ".join(map(str, self)) or "(empty)"

route = LinkedList(["Delhi", "Agra", "Jaipur"])
route.prepend("Noida")
route.insert_after("Agra", "Gwalior")
print(route, "|", len(route))
for stop in ["Noida", "Jaipur", "Gwalior"]:     # head, tail, middle
    route.remove(stop)
    print(f"remove {stop:8}: {route}   tail={route.tail.value}")
route.remove("Delhi"); route.remove("Agra")
print(route, route.head, route.tail, len(route))
