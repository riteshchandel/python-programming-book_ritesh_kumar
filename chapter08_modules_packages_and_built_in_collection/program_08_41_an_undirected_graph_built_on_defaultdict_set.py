from collections import defaultdict, deque

class Graph:
    def __init__(self, directed=False):
        self._adj = defaultdict(set)
        self.directed = directed

    def add_edge(self, source, target):
        self._adj[source].add(target)
        self._adj[target]                 # make sure target exists
        if not self.directed:
            self._adj[target].add(source)

    def neighbours(self, vertex):
        return frozenset(self._adj[vertex])   # caller cannot modify

    def vertices(self):
        return tuple(self._adj)

    def edge_count(self):
        total = sum(len(n) for n in self._adj.values())
        return total if self.directed else total // 2

    def bfs(self, start):
        seen, order, queue = {start}, [], deque([start])
        while queue:
            v = queue.popleft()
            order.append(v)
            for w in sorted(self._adj[v]):
                if w not in seen:
                    seen.add(w); queue.append(w)
        return order

friends = Graph()
for a, b in [("Asha", "Ravi"), ("Asha", "Neha"), ("Ravi", "Kabir"),
             ("Neha", "Kabir"), ("Kabir", "Isha")]:
    friends.add_edge(a, b)
print(friends.vertices(), friends.edge_count())
print(sorted(friends.neighbours("Kabir")))
print(friends.bfs("Asha"))
