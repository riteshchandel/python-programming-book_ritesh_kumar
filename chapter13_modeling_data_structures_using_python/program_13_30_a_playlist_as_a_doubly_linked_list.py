class Track:
    __slots__ = ("title", "prev", "next")
    def __init__(self, title):
        self.title, self.prev, self.next = title, None, None

class Playlist:
    def __init__(self, titles):
        self.head = self.tail = None
        for t in titles:
            self.add(t)
        self.current = self.head

    def add(self, title):
        node = Track(title)
        if self.tail is None:
            self.head = self.tail = node
        else:
            node.prev, self.tail.next = self.tail, node
            self.tail = node
        return node

    def remove(self, node):                     # O(1) given the node
        if node.prev: node.prev.next = node.next
        else:         self.head = node.next
        if node.next: node.next.prev = node.prev
        else:         self.tail = node.prev
        if self.current is node:
            self.current = node.next or node.prev

    def forward(self):
        node = self.head
        while node:
            yield node.title
            node = node.next

    def backward(self):
        node = self.tail
        while node:
            yield node.title
            node = node.prev

p = Playlist(["Kun Faya Kun", "Tum Hi Ho", "Kesariya", "Ilahi"])
p.current = p.current.next.next              # play the third track
print("now playing:", p.current.title, "| previous:",
      p.current.prev.title)
p.remove(p.current)                           # skip and delete it
print("now playing:", p.current.title)
print(list(p.forward()))
print(list(p.backward()))
