class HashTable:
    """A small dictionary built from lists: separate chaining."""
    def __init__(self, buckets=8):
        self._buckets = [[] for _ in range(buckets)]
        self._size = 0

    def _bucket(self, key):
        return self._buckets[hash(key) % len(self._buckets)]

    def __setitem__(self, key, value):
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:                       # existing key: replace
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size > 2 * len(self._buckets):  # keep chains short
            self._resize(4 * len(self._buckets))

    def __getitem__(self, key):
        for k, v in self._bucket(key):
            if k == key:
                return v
        raise KeyError(key)

    def _resize(self, n):
        items = [kv for b in self._buckets for kv in b]
        self._buckets = [[] for _ in range(n)]
        self._size = 0
        for k, v in items:
            self[k] = v

    def chain_lengths(self):
        return [len(b) for b in self._buckets]

t = HashTable(4)
for code, name in [("ICT-104", "Python"), ("ICT-106", "DBMS"),
                   ("BS-112", "Physics"), ("HS-114", "Communication")]:
    t[code] = name
print(t.chain_lengths(), t["BS-112"])
for i in range(6):
    t[f"EL-{i}"] = f"Elective {i}"
print(len(t.chain_lengths()), "buckets after resizing:")
print(t.chain_lengths())
t["ICT-104"] = "Python Programming"
print(t["ICT-104"])
try:
    t["XYZ-000"]
except KeyError as e:
    print("KeyError:", e)
